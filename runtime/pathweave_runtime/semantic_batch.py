"""Durable per-request semantic exchange journal. Private local SQLite only."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .annotation_review import digest, _write_private
from .discovery import connect
from .semantic_review import (_requests, _packet, _parse, _parse_prompt, _string,
                              _validate_proposal, _validate_critique)

SCHEMA="""
CREATE TABLE IF NOT EXISTS semantic_job(
  job_id TEXT PRIMARY KEY, packet_digest TEXT NOT NULL, packet_json TEXT NOT NULL,
  model_label TEXT NOT NULL, purpose TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS semantic_response(
  job_id TEXT NOT NULL REFERENCES semantic_job(job_id) ON DELETE CASCADE,
  request_id TEXT NOT NULL, prompt_digest TEXT NOT NULL, response TEXT NOT NULL,
  response_digest TEXT NOT NULL, PRIMARY KEY(job_id,request_id)
);
"""


def _purpose(packet):
    kinds={"extraction_requests":"extract_history","critic_requests":"critique_history"}
    if packet.get("kind") not in kinds:
        raise ValueError("expected semantic request packet")
    return kinds[packet["kind"]]


class BatchJournal:
    """Each validated response is committed before processing the next request.

    A crash after a provider responds but before the SQLite commit can
    still require a repeat call. No exactly-once billing claim is made.
    """
    def __init__(self,path,readonly=False):
        self.db=connect(Path(path),readonly=readonly)
        if not readonly:
            self.db.executescript(SCHEMA)

    def close(self):
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self,*exc):
        self.close()

    def register(self,packet,model_label):
        purpose=_purpose(packet)
        _requests(packet,packet["kind"],purpose)
        label=_string(model_label,"model label",200)
        ident="JOB-"+digest([packet["packet_digest"],label])
        serialized=json.dumps(packet,ensure_ascii=False,sort_keys=True,allow_nan=False)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO semantic_job VALUES(?,?,?,?,?)",
                            (ident,packet["packet_digest"],serialized,label,purpose))
        self._job(ident)
        return ident

    def _job(self,ident):
        row=self.db.execute("SELECT * FROM semantic_job WHERE job_id=?",(ident,)).fetchone()
        if not row:
            raise ValueError("unknown semantic job")
        packet=json.loads(row["packet_json"])
        purpose=_purpose(packet)
        if (purpose!=row["purpose"] or packet["packet_digest"]!=row["packet_digest"] or
            ident!="JOB-"+digest([packet["packet_digest"],row["model_label"]])):
            raise ValueError("stored job binding mismatch")
        return row,packet,_requests(packet,packet["kind"],purpose)

    def _existing(self,ident,requests):
        saved={}
        for row in self.db.execute("SELECT * FROM semantic_response WHERE job_id=?",(ident,)):
            req=requests.get(row["request_id"])
            if (not req or row["prompt_digest"]!=req["prompt_digest"] or
                digest(row["response"])!=row["response_digest"]):
                raise ValueError("stored response binding mismatch")
            saved[row["request_id"]]={"request_id":row["request_id"],
                 "prompt_digest":row["prompt_digest"],"response":row["response"]}
        return saved

    @staticmethod
    def _validate(req,response):
        result=_parse(response)
        prompt=_parse_prompt(req["prompt"])
        if req["purpose"]=="extract_history":
            _validate_proposal(prompt,result)
        else:
            _validate_critique(prompt,result)

    def status(self,ident):
        job,packet,requests=self._job(ident)
        saved=self._existing(ident,requests)
        return {"job_id":ident,"source_commit":packet["commit"],"queue_digest":packet["queue_digest"],
                "model_label":job["model_label"],"purpose":job["purpose"],"total":len(requests),
                "completed":len(saved),"remaining":len(requests)-len(saved),
                "complete":len(saved)==len(requests)}

    def missing(self,ident,limit=20):
        if not 1<=limit<=20:
            raise ValueError("limit must be 1 to 20")
        job,packet,requests=self._job(ident)
        saved=self._existing(ident,requests)
        # This is a transport listing, not a new semantic request packet.
        return {"job_id":ident,"request_packet_digest":packet["packet_digest"],
                "model_label":job["model_label"],"requests":[r for i,r in requests.items() if i not in saved][:limit]}

    def _save(self,ident,req,prompt_digest,response):
        if prompt_digest!=req["prompt_digest"]:
            raise ValueError("response prompt binding mismatch")
        self._validate(req,response)
        existing=self.db.execute("SELECT response,response_digest FROM semantic_response WHERE job_id=? AND request_id=?",
                                 (ident,req["request_id"])).fetchone()
        if existing:
            if existing["response"]!=response or existing["response_digest"]!=digest(response):
                raise ValueError("completed response differs; create a new explicit job/model label")
            return False
        self.db.execute("INSERT INTO semantic_response VALUES(?,?,?,?,?)",
                        (ident,req["request_id"],prompt_digest,response,digest(response)))
        return True

    def record(self,ident,request_id,prompt_digest,response):
        """Import a single offline response. Identical replay is idempotent."""
        _,_,requests=self._job(ident)
        if request_id not in requests:
            raise ValueError("request not in job")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            return self._save(ident,requests[request_id],prompt_digest,response)

    def run(self,ident,dispatcher,max_calls=20):
        """Explicit local host call; no implicit retries or background jobs."""
        if not 1<=max_calls<=20:
            raise ValueError("max_calls must be 1 to 20")
        job,_,requests=self._job(ident)
        attempted=0
        for req in requests.values():
            if attempted>=max_calls:
                break
            # Serialize writers while a request is in flight. A second
            # process may get SQLite busy and must retry explicitly.
            with self.db:
                self.db.execute("BEGIN IMMEDIATE")
                row=self.db.execute("SELECT 1 FROM semantic_response WHERE job_id=? AND request_id=?",
                                    (ident,req["request_id"])).fetchone()
                if row:
                    continue
                attempted+=1
                response=dispatcher(job["purpose"],req["prompt"])
                self._save(ident,req,req["prompt_digest"],response)
        return self.status(ident)

    def export(self,ident):
        job,packet,requests=self._job(ident)
        saved=self._existing(ident,requests)
        if len(saved)!=len(requests):
            raise ValueError("semantic job incomplete")
        for i,req in requests.items():
            self._validate(req,saved[i]["response"])
        return _packet("responses",{"request_packet_digest":packet["packet_digest"],
                        "model_label":job["model_label"],"responses":[saved[i] for i in requests]})


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--journal",type=Path,required=True)
    sub=p.add_subparsers(dest="command",required=True)
    init=sub.add_parser("register")
    init.add_argument("--requests",type=Path,required=True)
    init.add_argument("--model-label",required=True)
    for c in ("status","missing","record","export"):
        q=sub.add_parser(c)
        q.add_argument("--job",required=True)
        if c=="missing":
            q.add_argument("--limit",type=int,default=20)
            q.add_argument("--out",type=Path,required=True)
        elif c=="record":
            q.add_argument("--response",type=Path,required=True,
                           help="JSON object with request_id, prompt_digest, response")
        elif c=="export":
            q.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with BatchJournal(a.journal,readonly=a.command in ("status","missing","export")) as journal:
        if a.command=="register":
            ident=journal.register(json.loads(a.requests.read_text(encoding="utf-8")),a.model_label)
            result=journal.status(ident)
        elif a.command=="record":
            r=json.loads(a.response.read_text(encoding="utf-8"))
            if set(r)!={"request_id","prompt_digest","response"}:
                raise ValueError("invalid response record")
            journal.record(a.job,**r)
            result=journal.status(a.job)
        elif a.command=="status":
            result=journal.status(a.job)
        else:
            packet=journal.missing(a.job,a.limit) if a.command=="missing" else journal.export(a.job)
            _write_private(a.out,packet)
            result=journal.status(a.job)
        print(json.dumps(result))


if __name__=="__main__":
    main()
