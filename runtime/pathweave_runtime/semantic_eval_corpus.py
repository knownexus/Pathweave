"""Source-bound real-corpus development evaluation; never promotes annotations."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from .annotation_review import digest, _pin, _write_private, ELIGIBLE
from .canon import GitSnapshot
from .discovery import connect, git_files
from .semantic_review import (EXTRACT_RULES, CRITIC_RULES, FIELDS, MODES,
    _packet, _request, _validate_proposal, _validate_critique)
from .semantic_eval import score_suite

SUITE_PATH="runtime/discovery/evals/ascendant_reviewed_v1.json"


def load_suite(snapshot):
    suite=json.loads(snapshot.read_text(SUITE_PATH))
    if (suite.get("schema")!="pathweave-real-corpus-eval/v1"
        or not re.fullmatch(r"[0-9a-f]{40}",suite.get("source_review_commit",""))
        or not isinstance(suite.get("cases"),list) or not 1<=len(suite["cases"])<=100):
        raise ValueError("invalid corpus evaluation suite")
    return suite


def prepare_corpus(db,snapshot):
    _pin(db,snapshot.sha)
    suite=load_suite(snapshot)
    blobs=git_files(snapshot)
    extract,critic=[],[]
    seen=set()
    cache={}
    for c in suite["cases"]:
        ident=c["id"]
        if ident in seen or not re.fullmatch(r"[a-z0-9-]+",ident):
            raise ValueError("invalid or duplicate corpus evaluation case ID")
        seen.add(ident)
        path,canon=c["source_path"],c["canon"]
        src=db.execute("SELECT s.* FROM source s WHERE s.path=? AND s.canon=? AND "+ELIGIBLE,
                       (path,canon)).fetchone()
        if not src or src["blob"]!=c["source_blob"] or blobs.get(path)!=c["source_blob"]:
            raise ValueError(f"corpus evaluation source drift: {ident}; explicitly re-review at new revision")
        if path not in cache:
            cache[path]=snapshot.read_text(path)
        content=cache[path]
        quote=c["quote"]
        if not isinstance(quote,str) or not quote.strip() or content.count(quote)!=1:
            raise ValueError(f"corpus evaluation quote absent or ambiguous: {ident}")
        at=content.index(quote)
        people=[]
        for entity in c["entities"]:
            row=db.execute("SELECT entity_id,name,independent_personhood FROM discovery_entity WHERE canon=? AND entity_id=?",
                           (canon,entity)).fetchone()
            if not row:
                raise ValueError(f"corpus evaluation entity absent: {ident}")
            people.append(dict(row))
        events=[]
        for event in c["events"]:
            row=db.execute("SELECT kind,status FROM temporal_node WHERE canon=? AND node_id=?",(canon,event)).fetchone()
            if not row or row["kind"] not in ("milestone","fight","experiment") or (row["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
                raise ValueError(f"corpus evaluation event absent/inactive: {ident}")
            # Do not leak the pilot's value-bearing milestone title into the
            # benchmark. The controlled scope supplies the event anchor.
            events.append({"node_id":event,"title":"Supplied event reference","kind":row["kind"]})
        candidate={"candidate_id":"EVAL-"+ident,"canon":canon,"evidence":quote,
                   "source_path":path,"source_blob":src["blob"],
                   "line_start":content.count("\n",0,at)+1,
                   "line_end":content.count("\n",0,at+len(quote)-1)+1}
        base={"commit":snapshot.sha,"candidate":candidate,"context":{"before":"","after":""},
              "entities":people,"events":events}
        rules=["Controlled real-source benchmark. Use only the specified scope and supplied IDs. "
               "Do not create nodes or infer unsupported start/end boundaries; annotation IDs may vary.",
               c["scope"]]
        ep={**base,"task":"historical_annotation_extraction","rules":EXTRACT_RULES+rules,
            "annotation_fields":{k:{"required":sorted(v[0]),"optional":sorted(v[1])} for k,v in FIELDS.items()},
            "allowed_knowledge_modes":{k:sorted(v) for k,v in MODES.items()}}
        cp={**base,"task":"historical_annotation_critique","rules":CRITIC_RULES+rules,
            "annotations":c["critic"],"proposal_digest":digest(c["critic"])}
        # Check the reviewed expectations against the same model response
        # validators. This establishes schema validity, not label accuracy.
        _validate_proposal(ep,{"candidate_id":candidate["candidate_id"],"disposition":"propose" if c["gold"] else "abstain",
                               "confidence":"high","rationale":"Reviewed fixture","annotations":c["gold"]})
        _validate_critique(cp,{"candidate_id":candidate["candidate_id"],
                              "assessments":[{"index":i,"verdict":v,"rationale":"Reviewed fixture"}
                                             for i,v in enumerate(c["verdicts"])]})
        extract.append(_request("extract_history",ep))
        critic.append(_request("critique_history",cp))
    common={"commit":snapshot.sha,"queue_digest":digest(suite)}
    packets={"extract":_packet("extraction_requests",{**common,"requests":extract}),
             "critic":_packet("critic_requests",{**common,"requests":critic,
                       "proposal_packet_digest":digest(suite)})}
    return suite,packets


def score_corpus(db,snapshot,extract_responses,critic_responses):
    suite,packets=prepare_corpus(db,snapshot)
    result=score_suite(suite,packets,extract_responses,critic_responses)
    result.update(source_review_commit=suite["source_review_commit"],indexed_commit=snapshot.sha,
                  review_status=suite["review_status"],
                  interpretation="Source-reviewed, controlled-scope development benchmark. Not blind, independently labelled, or representative of all Pathweave history.")
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--repo",type=Path,default=Path("."))
    p.add_argument("--ref",required=True)
    sub=p.add_subparsers(dest="command",required=True)
    prep=sub.add_parser("prepare")
    prep.add_argument("--extract-out",type=Path,required=True)
    prep.add_argument("--critic-out",type=Path,required=True)
    s=sub.add_parser("score")
    s.add_argument("--extract-responses",type=Path,required=True)
    s.add_argument("--critic-responses",type=Path,required=True)
    s.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    snap=GitSnapshot.from_ref(a.repo,a.ref)
    db=connect(a.db,readonly=True)
    try:
        if a.command=="prepare":
            suite,packets=prepare_corpus(db,snap)
            _write_private(a.extract_out,packets["extract"])
            _write_private(a.critic_out,packets["critic"])
            print(json.dumps({"suite":suite["suite"],"cases":len(suite["cases"]),"commit":snap.sha}))
        else:
            result=score_corpus(db,snap,json.loads(a.extract_responses.read_text(encoding="utf-8")),
                                json.loads(a.critic_responses.read_text(encoding="utf-8")))
            _write_private(a.out,result)
            print(json.dumps({k:v for k,v in result.items() if k not in ("details","critic_confusion")}))
    finally:
        db.close()


if __name__=="__main__":
    main()
