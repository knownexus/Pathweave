"""Private, pinned discovery candidate extraction and explicit reviewed staging.

The scanner is a lexical triage tool, not a semantic extractor. Staging
never edits Git, the working tree, canon documents, or the live index.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import tempfile

from .canon import GitSnapshot, Registry
from .discovery import connect, git_files
from .temporal_discovery import rebuild_temporal
from .bitemporal_discovery import archive_revision, fact_at, _json
from .knowledge_history import archive_knowledge, knowledge_at
from .branch_history import archive_branches

ROOT = "runtime/discovery/"
COLLECTIONS = {
    "node": ("temporal_order.json", "nodes", ("canon","node_id")),
    "edge": ("temporal_order.json", "edges", ("canon","earlier_id","later_id")),
    "assertion": ("temporal_assertions.json", "assertions", ("canon","assertion_id")),
    "transition": ("knowledge_transitions.json", "transitions", ("canon","transition_id")),
}
SIGNALS = {
    "progression": r"\b(?:evolution complete|evolved|skill gained|title gained|reached level|rarity (?:audit|adjustment)|transcendence)\b",
    "relationship": r"\b(?:engaged|engagement|married|accepted (?:the |his |her )?proposal|fianc[ée]e?|relationship status)\b",
    "disclosure": r"\b(?:disclosed|disclosure|told (?:him|her|them|of|about)|now knows?|does not know|never told|learned of|believed|mistaken belief)\b",
    "correction": r"\b(?:retcon|supersedes|superseded|correction|owner ruling|not granted|functionality is unchanged)\b",
}
PATTERNS = {k:re.compile(v,re.I) for k,v in SIGNALS.items()}
ELIGIBLE = """(s.authority IN ('canon_document','save_state')
 OR (s.kind='transcript' AND s.hash_verified=1 AND s.classification='exact'))"""


def digest(value):
    return hashlib.sha256(_json(value).encode("utf-8")).hexdigest()


def _require(obj,key):
    v=obj.get(key)
    if not isinstance(v,str) or not v.strip():
        raise ValueError(f"missing or blank {key}")
    return v


def _candidate_id(row):
    return "CAND-"+digest({k:row[k] for k in (
        "canon","source_path","source_blob","byte_start","byte_end","evidence")})


def _pin(db,sha):
    meta=dict(db.execute("SELECT key,value FROM metadata"))
    if meta.get("commit")!=sha:
        raise ValueError("index commit does not match requested pinned revision")
    return meta


def scan(db,sha,canon=None,offset=0,limit=500):
    """Page by records examined, not by emitted candidates.

    At most one excerpt per signal per record, merged at identical spans.
    Long exports are clipped around a match. All excerpts are exact bytes,
    not generated summaries. A missed candidate is not evidence of absence.
    """
    meta=_pin(db,sha)
    canon=(canon or meta["primary"]).upper()
    if canon not in json.loads(meta["canons"]) or offset<0 or not 1<=limit<=2000:
        raise ValueError("invalid canon or scan pagination")
    rows=db.execute("""SELECT r.*,s.blob,s.canon,s.authority,s.classification
        FROM record r JOIN source s ON s.path=r.path
        WHERE s.canon=? AND """+ELIGIBLE+
        " ORDER BY r.path,r.byte_start LIMIT ? OFFSET ?",(canon,limit+1,offset)).fetchall()
    more=len(rows)>limit
    rows=rows[:limit]
    covered={}
    for table,field in (("temporal_assertion","assertion_id"),("knowledge_transition","transition_id")):
        for r in db.execute(f"""SELECT source_path,line_start,line_end,{field}
             FROM {table} WHERE commit_sha=? AND canon=?""",(sha,canon)):
            covered.setdefault(r["source_path"],[]).append((r["line_start"],r["line_end"],r[field]))
    for r in db.execute("SELECT source_path,line_start,line_end,node_id FROM temporal_node WHERE canon=? AND kind='milestone'",(canon,)):
        covered.setdefault(r["source_path"],[]).append((r["line_start"],r["line_end"],r["node_id"]))
    candidates=[]
    quote_groups={}
    for row in rows:
        body=row["body"]
        spans={}
        for category,m in ((k,p.search(body)) for k,p in PATTERNS.items()):
            if not m:
                continue
            # Whole line when small; bounded exact context for long lines.
            start=body.rfind("\n",0,m.start())+1
            stop=body.find("\n",m.end())
            if stop<0:
                stop=len(body)
            if stop-start>800:
                start=max(start,m.start()-240)
                stop=min(stop,m.end()+480)
            while start<stop and body[start].isspace():
                start+=1
            while stop>start and body[stop-1].isspace():
                stop-=1
            if stop>start:
                spans.setdefault((start,stop),[]).append(category)
        for (start,stop),categories in sorted(spans.items()):
            excerpt=body[start:stop]
            lo=row["line_start"]+body.count("\n",0,start)
            hi=row["line_start"]+body.count("\n",0,stop-1)
            c={"canon":canon,"source_path":row["path"],"source_blob":row["blob"],
               "locator":row["locator"],"line_start":lo,"line_end":hi,
               "byte_start":row["byte_start"]+len(body[:start].encode("utf-8")),
               "byte_end":row["byte_start"]+len(body[:stop].encode("utf-8")),
               "evidence":excerpt,"signals":sorted(categories),
               "existing_overlap":[i for a,b,i in covered.get(row["path"],[]) if lo<=b and a<=hi]}
            c["candidate_id"]=_candidate_id(c)
            group=digest(excerpt)
            c["quote_group"]=group
            quote_groups.setdefault(group,[]).append(c["candidate_id"])
            candidates.append(c)
    for c in candidates:
        c["duplicate_quote_candidates"]=[i for i in quote_groups[c["quote_group"]] if i!=c["candidate_id"]]
    packet={"schema":1,"commit":sha,"canon":canon,"offset":offset,
            "records_scanned":len(rows),"next_offset":offset+len(rows) if more else None,
            "candidates":candidates}
    return {**packet,"queue_digest":digest(packet)}


def make_review(queue):
    return {"schema":1,"commit":queue["commit"],"queue_digest":queue["queue_digest"],
            "decisions":[{"candidate_id":c["candidate_id"],"decision":"pending",
                          "reviewer":"","rationale":"","annotations":[]} for c in queue["candidates"]]}


def _queue_check(queue,review,sha):
    payload={k:v for k,v in queue.items() if k!="queue_digest"}
    if (queue.get("schema")!=1 or review.get("schema")!=1 or
        queue.get("commit")!=sha or review.get("commit")!=sha or
        queue.get("queue_digest")!=digest(payload) or
        review.get("queue_digest")!=queue.get("queue_digest")):
        raise ValueError("queue/review digest or commit mismatch")
    if not isinstance(queue.get("candidates"),list) or not isinstance(review.get("decisions"),list):
        raise ValueError("invalid review packet")
    candidates={}
    for c in queue["candidates"]:
        ident=c["candidate_id"]
        if ident!=_candidate_id(c) or ident in candidates or c["canon"]!=queue["canon"]:
            raise ValueError("invalid or duplicate queue candidate")
        candidates[ident]=c
    return candidates


def _verify_candidate(db,snapshot,blobs,c):
    path,quote=c["source_path"],c["evidence"]
    source=db.execute("SELECT s.* FROM source s WHERE s.path=? AND s.canon=? AND "+ELIGIBLE,
                      (path,c["canon"])).fetchone()
    if not source or source["blob"]!=c["source_blob"] or blobs.get(path)!=c["source_blob"]:
        raise ValueError("candidate source missing, changed or ineligible")
    content=snapshot.read_text(path)
    raw=content.encode("utf-8")
    start,end=c["byte_start"],c["byte_end"]
    if (not isinstance(start,int) or not isinstance(end,int) or not 0<=start<end<=len(raw)
        or raw[start:end]!=quote.encode("utf-8") or content.count(quote)!=1
        or raw.count(b"\n",0,start)+1!=c["line_start"]
        or raw.count(b"\n",0,end-1)+1!=c["line_end"]):
        raise ValueError("candidate quote absent, ambiguous, or locator mismatch")
    record=db.execute("""SELECT 1 FROM record WHERE path=? AND locator=?
       AND byte_start<=? AND byte_end>=?""",(path,c["locator"],start,end)).fetchone()
    if not record:
        raise ValueError("candidate outside indexed record")


def _load_existing(snapshot):
    files={}
    for filename,collection,_ in COLLECTIONS.values():
        path=ROOT+filename
        if path not in files:
            try:
                files[path]=json.loads(snapshot.read_text(path))
            except FileNotFoundError:
                files[path]={"schema":1}
        obj=files[path]
        if not isinstance(obj,dict) or obj.get("schema")!=1 or not isinstance(obj.setdefault(collection,[]),list):
            raise ValueError("invalid existing annotation collection")
    return files


def _semantic(row,keys):
    # A second ID is not a second state. Keep different semantic facts,
    # but flag repeats rather than multiplying identical interval records.
    ignored={"source_path","evidence"}|set(keys)-{"canon"}
    return _json({k:v for k,v in row.items() if k not in ignored})


class _ReviewSnapshot:
    """Only used in disposable validation. Never archived as a real commit."""
    def __init__(self,source,files):
        self.source,self.files=source,files
        self.sha,self.repo=source.sha,source.repo

    def read_text(self,path):
        if path in self.files:
            return _json(self.files[path])
        return self.source.read_text(path)


def _conflicts(db,touched_facts,touched_knowledge,sha):
    # Existing point-query logic handles partial order and interval ends.
    # Probe every active node in the affected canon, not just lexical order.
    warnings=[]
    for groups,fn in ((touched_facts,fact_at),(touched_knowledge,knowledge_at)):
        for canon,subject,predicate in sorted(groups):
            nodes=db.execute("""SELECT node_id FROM temporal_node WHERE canon=?
                AND kind IN ('fight','experiment','milestone')
                AND lower(coalesce(status,'')) NOT IN
                ('retired','proposed','abandoned','cancelled','canceled') ORDER BY node_id""",(canon,)).fetchall()
            unresolved=0
            for node in nodes:
                answer=fn(db,subject,predicate,node["node_id"],canon=canon,recorded_at=sha)
                if answer["state"]=="CONFLICT":
                    raise ValueError(f"review introduces or touches conflict: {canon}/{subject}/{predicate} at {node['node_id']}")
                if answer["state"]=="UNRESOLVED" and answer["uncertain"]:
                    unresolved+=1
            if unresolved:
                warnings.append({"canon":canon,"subject":subject,"predicate":predicate,
                                 "unresolved_event_queries":unresolved})
    return warnings


def stage(db,snapshot,queue,review):
    """Return reviewed merged annotation files only after isolated validation."""
    _pin(db,snapshot.sha)
    candidates=_queue_check(queue,review,snapshot.sha)
    files=_load_existing(snapshot)
    seen=set()
    touched=set()
    touched_facts=set()
    touched_knowledge=set()
    receipts=[]
    blobs=git_files(snapshot)
    for decision in review["decisions"]:
        ident=decision["candidate_id"]
        if ident not in candidates or ident in seen:
            raise ValueError("unknown or duplicate review decision")
        seen.add(ident)
        status=decision.get("decision")
        proposed=decision.get("annotations")
        if not isinstance(proposed,list):
            raise ValueError("review annotations must be a list")
        if status=="pending":
            if proposed:
                raise ValueError("pending decision cannot contain staged annotations")
            continue
        reviewer=_require(decision,"reviewer")
        reason=_require(decision,"rationale")
        if status=="rejected":
            if proposed:
                raise ValueError("rejected decision cannot contain annotations")
            receipts.append({"candidate_id":ident,"decision":status,"reviewer":reviewer,"rationale":reason})
            continue
        if status!="approved" or not proposed:
            raise ValueError("approval requires explicit annotations")
        c=candidates[ident]
        _verify_candidate(db,snapshot,blobs,c)
        for annotation in proposed:
            kind=annotation.get("kind")
            if kind not in COLLECTIONS or not isinstance(annotation.get("record"),dict):
                raise ValueError("unknown annotation kind or record")
            row=dict(annotation["record"])
            for key,value in (("canon",c["canon"]),("source_path",c["source_path"]),("evidence",c["evidence"])):
                if key in row and row[key]!=value:
                    raise ValueError("review annotation changes candidate provenance")
                row[key]=value
            filename,collection,keys=COLLECTIONS[kind]
            path=ROOT+filename
            rows=files[path][collection]
            key=tuple(_require(row,k) for k in keys)
            for prior in rows:
                if tuple(prior.get(k) for k in keys)==key:
                    raise ValueError("duplicate or existing annotation ID; explicit revision required")
                if kind in ("assertion","transition") and _semantic(prior,keys)==_semantic(row,keys):
                    raise ValueError("duplicate semantic annotation")
            rows.append(row)
            touched.add(path)
            if kind=="assertion":
                touched_facts.add((row["canon"],_require(row,"subject"),_require(row,"predicate")))
            if kind=="transition":
                touched_knowledge.add((row["canon"],_require(row,"holder_id"),_require(row,"fact_key")))
        receipts.append({"candidate_id":ident,"decision":status,"reviewer":reviewer,"rationale":reason,
                         "annotation_count":len(proposed)})
    if not touched:
        raise ValueError("no approved annotations to stage")
    overlay=_ReviewSnapshot(snapshot,files)
    registry=Registry.parse(snapshot.read_text("control/branch_registry.yaml"))
    # Copy into a private temporary database and re-run the same import
    # validators. Delete the selected archive only in the disposable copy.
    # Never label staged data as a real archived revision in returned results.
    with tempfile.TemporaryDirectory(prefix="pathweave-review-") as temp:
        scratch=connect(Path(temp)/"validation.sqlite")
        try:
            db.backup(scratch)
            scratch.execute("PRAGMA foreign_keys=ON")
            scratch.execute("DELETE FROM temporal_revision WHERE commit_sha=?",(snapshot.sha,))
            rebuild_temporal(scratch,overlay,registry)
            archive_revision(scratch,overlay,registry)
            archive_knowledge(scratch,overlay,registry)
            archive_branches(scratch,overlay,registry)
            warnings=_conflicts(scratch,touched_facts,touched_knowledge,snapshot.sha)
        finally:
            scratch.close()
    return {"schema":1,"source_commit":snapshot.sha,"queue_digest":queue["queue_digest"],
            "review_digest":digest(review),"validation":"structural_and_point_conflict_checks_passed",
            "semantic_status":"reviewer_attested_not_independently_proven",
            "warnings":warnings,"decisions":receipts,
            "files":{p:files[p] for p in sorted(touched)}}


def _write_private(path,payload):
    # Exclusive file creation: no overwriting reviewed output.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as f:
        json.dump(payload,f,ensure_ascii=False,indent=2,allow_nan=False)
        f.write("\n")


def write_stage(destination,packet):
    destination=Path(destination)
    # Stage outside the repository in an explicitly new private directory.
    # The caller later reviews the receipt and deliberately copies files.
    destination.mkdir(mode=0o700,parents=False,exist_ok=False)
    try:
        for path,payload in packet["files"].items():
            target=destination/path
            target.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
            _write_private(target,payload)
        _write_private(destination/"review_receipt.json",
                       {k:v for k,v in packet.items() if k!="files"} |
                       {"file_digests":{path:digest(v) for path,v in packet["files"].items()}})
    except Exception:
        shutil.rmtree(destination)
        raise


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    scan_p=sub.add_parser("scan")
    scan_p.add_argument("--db",type=Path,required=True)
    scan_p.add_argument("--ref",required=True,help="Full indexed commit SHA")
    scan_p.add_argument("--canon")
    scan_p.add_argument("--offset",type=int,default=0)
    scan_p.add_argument("--limit",type=int,default=500)
    scan_p.add_argument("--out",type=Path,required=True)
    template=sub.add_parser("review-template")
    template.add_argument("--queue",type=Path,required=True)
    template.add_argument("--out",type=Path,required=True)
    stage_p=sub.add_parser("stage")
    stage_p.add_argument("--db",type=Path,required=True)
    stage_p.add_argument("--repo",type=Path,default=Path("."))
    stage_p.add_argument("--ref",required=True)
    stage_p.add_argument("--queue",type=Path,required=True)
    stage_p.add_argument("--review",type=Path,required=True)
    stage_p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    if args.command=="review-template":
        _write_private(args.out,make_review(json.loads(args.queue.read_text(encoding="utf-8"))))
        return
    db=connect(args.db,readonly=True)
    try:
        if args.command=="scan":
            packet=scan(db,args.ref,args.canon,args.offset,args.limit)
            _write_private(args.out,packet)
            print(json.dumps({"candidates":len(packet["candidates"]),"next_offset":packet["next_offset"]}))
        else:
            snapshot=GitSnapshot.from_ref(args.repo,args.ref)
            # Staging must not write into the checkout, even via symlinks.
            if args.out.resolve().is_relative_to(snapshot.repo.resolve()):
                raise ValueError("stage output must be outside the repository")
            packet=stage(db,snapshot,json.loads(args.queue.read_text(encoding="utf-8")),
                         json.loads(args.review.read_text(encoding="utf-8")))
            write_stage(args.out,packet)
            print(json.dumps({"files":sorted(packet["files"]),"warnings":len(packet["warnings"])}))
    finally:
        db.close()


if __name__=="__main__":
    main()
