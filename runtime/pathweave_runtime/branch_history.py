"""Branch-aware archive discovery without automatic canon inheritance."""
from __future__ import annotations

import hashlib
import json
import re
from itertools import combinations

from .bitemporal_discovery import _json, _revision, fact_at
from .knowledge_history import knowledge_at

ANNOTATIONS="runtime/discovery/branch_history.json"
LEGACY="control/archive/pre_phase0_2026-10-12/00_CANON_BRANCHES.md"
SCHEMA="""
CREATE TABLE IF NOT EXISTS branch_revision(
  commit_sha TEXT PRIMARY KEY REFERENCES temporal_revision ON DELETE CASCADE,
  digest TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS branch_lineage(
  commit_sha TEXT NOT NULL REFERENCES branch_revision ON DELETE CASCADE,
  child TEXT NOT NULL, parent TEXT NOT NULL, evidence_json TEXT NOT NULL,
  PRIMARY KEY(commit_sha,child)
);
CREATE TABLE IF NOT EXISTS branch_event_match(
  commit_sha TEXT NOT NULL REFERENCES branch_revision ON DELETE CASCADE,
  left_canon TEXT NOT NULL, left_node TEXT NOT NULL,
  right_canon TEXT NOT NULL, right_node TEXT NOT NULL,
  basis TEXT NOT NULL, evidence_json TEXT NOT NULL,
  PRIMARY KEY(commit_sha,left_canon,left_node,right_canon,right_node)
);
CREATE INDEX IF NOT EXISTS branch_match_right ON branch_event_match(commit_sha,right_canon,right_node);
"""


def _text(value,name):
    if not isinstance(value,str) or not value.strip():
        raise ValueError(f"branch annotation requires {name}")
    return value


def _quote(snapshot,path,quote):
    content=snapshot.read_text(path)
    if content.count(quote)!=1:
        raise ValueError("branch evidence absent or ambiguous")
    pos=content.index(quote)
    # Compute the Git blob identifier from the actual pinned UTF-8 bytes.
    raw=content.encode("utf-8")
    blob=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
    return {"path":path,"blob":blob,"line_start":content.count("\n",0,pos)+1,
            "line_end":content.count("\n",0,pos+len(quote)-1)+1,"quote":quote}


def _legacy_lineage(snapshot,registry):
    """Historical metadata only; never use the deprecated router as PRIMARY."""
    if not {"ROOT","ASCENDANT"}<=set(registry.branches):
        return []
    raw_registry=snapshot.read_text("control/branch_registry.yaml")
    # Confirm the current names' explicit legacy identifiers.
    for canon,legacy in (("ROOT","MAIN"),("ASCENDANT","ALT")):
        section=re.search(r"^  "+canon+r":\s*\n(.*?)(?=^  [\w-]+:\s*$|^\S|\Z)",
                          raw_registry,re.M|re.S)
        if not section or not re.search(r"^    legacy_id:\s*"+legacy+r"\s*$",section.group(1),re.M):
            return []
    try:
        source=snapshot.read_text(LEGACY)
    except FileNotFoundError:
        return []
    # Strip export Markdown escaping only to recognize the recorded fields;
    # retain and verify the original byte-for-byte source lines.
    matches={}
    for line in source.splitlines():
        plain=line.replace("\\","")
        for key in ("Fork point","Fork date"):
            if f"**{key}:**" in plain:
                if key in matches:
                    raise ValueError("ambiguous historical fork metadata")
                matches[key]=line
    if not all(k in matches for k in ("Fork point","Fork date")):
        return []
    point=matches["Fork point"].replace("\\","")
    date=matches["Fork date"].replace("\\","")
    if "MAIN" not in point:
        return []
    cp=re.search(r"\bCP-\d{8}-\d+\b",point)
    sync=re.search(r"\bSYNC-\d{8}-\d+\b",point)
    day=re.search(r"\b\d{4}-\d{2}-\d{2}\b",date)
    if not (cp and sync and day):
        return []
    return [{"child":"ASCENDANT","parent":"ROOT","checkpoint":cp[0],
             "sync":sync[0],"recorded_fork_date":day[0],
             "boundary":point.split("**Fork point:**",1)[1].strip(),
             "basis":"legacy_fork_record",
             "evidence":[_quote(snapshot,LEGACY,matches[k]) for k in ("Fork point","Fork date")]}]


def _local_evidence(db,snapshot,canon,path,quote):
    row=db.execute("""SELECT blob FROM source WHERE canon=? AND path=? AND
      (authority IN ('canon_document','save_state') OR
      (kind='transcript' AND hash_verified=1 AND classification='exact'))""",(canon,path)).fetchone()
    if not row:
        raise ValueError("branch match requires canon-local authority or exact evidence")
    evidence=_quote(snapshot,path,quote)
    if evidence["blob"]!=row[0]:
        raise ValueError("branch match evidence blob mismatch")
    return evidence


def archive_branches(db,snapshot,registry):
    nodes={(r["canon"],r["node_id"]):dict(r) for r in db.execute("SELECT * FROM temporal_node")}
    lineage=_legacy_lineage(snapshot,registry)
    matches=[]
    # Same ID and text are only a common-source candidate, not event/fact
    # equivalence. Match whole declared chapter sections, never current state.
    chapters={}
    for key,node in nodes.items():
        if node["kind"]!="chapter":
            continue
        path=node["source_path"]
        if path not in chapters:
            chapters[path]=snapshot.read_text(path).splitlines()
    for c1,c2 in combinations(sorted(registry.branches),2):
        for canon,ident in sorted(nodes):
            if canon!=c1:
                continue
            a,b=nodes[(canon,ident)],nodes.get((c2,ident))
            if not b or a["kind"]!="chapter" or b["kind"]!="chapter":
                continue
            def section(n):
                return "\n".join(chapters[n["source_path"]][n["line_start"]-1:n["line_end"]]).strip()
            left,right=section(a),section(b)
            if left and left==right:
                matches.append((c1,ident,c2,ident,"identical_chapter_candidate",
                    {"left":a,"right":b,"section_sha256":hashlib.sha256(left.encode()).hexdigest()}))
    try:
        data=json.loads(snapshot.read_text(ANNOTATIONS))
    except FileNotFoundError:
        data={"schema":1,"matches":[]}
    if not isinstance(data,dict) or data.get("schema")!=1 or not isinstance(data.get("matches"),list):
        raise ValueError("invalid branch history annotation schema")
    seen=set()
    # Require a one-to-one explicit pair within each pair of canons.
    for item in data["matches"]:
        sides=[]
        for label in ("left","right"):
            side=item[label]
            canon=_text(side.get("canon"),"canon")
            node_id=_text(side.get("node_id"),"node_id")
            node=nodes.get((canon,node_id))
            if not node or node["kind"] not in ("milestone","fight","experiment") or (node["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
                raise ValueError("branch match requires active local story event")
            evidence=_local_evidence(db,snapshot,canon,_text(side.get("source_path"),"source_path"),
                                     _text(side.get("evidence"),"evidence"))
            sides.append((canon,node_id,{"node":node,"evidence":evidence}))
        a,b=sorted(sides,key=lambda x:x[0])
        if a[0]==b[0]:
            raise ValueError("branch match requires distinct canons")
        for key in ((a[0],a[1],b[0]),(b[0],b[1],a[0])):
            if key in seen:
                raise ValueError("ambiguous branch event match")
            seen.add(key)
        matches.append((a[0],a[1],b[0],b[1],"reviewed_common_event",
                        {"left":a[2],"right":b[2]}))
    lineage.sort(key=lambda x:x["child"])
    matches.sort(key=lambda x:x[:5])
    digest=hashlib.sha256(_json([lineage,matches]).encode()).hexdigest()
    existing=db.execute("SELECT digest FROM branch_revision WHERE commit_sha=?",(snapshot.sha,)).fetchone()
    if existing and existing[0]!=digest:
        raise ValueError("archived branch revision differs")
    if not existing:
        db.execute("INSERT INTO branch_revision VALUES(?,?)",(snapshot.sha,digest))
        db.executemany("INSERT INTO branch_lineage VALUES(?,?,?,?)",
                      [(snapshot.sha,x["child"],x["parent"],_json(x)) for x in lineage])
        db.executemany("INSERT INTO branch_event_match VALUES(?,?,?,?,?,?,?)",
                      [(snapshot.sha,*x[:5],_json(x[5])) for x in matches])
    return {"branch_lineage_records":len(lineage),"branch_event_matches":len(matches)}


def _context(db,recorded_at,canon=None):
    commit,canon=_revision(db,recorded_at,canon)
    if not db.execute("SELECT 1 FROM branch_revision WHERE commit_sha=?",(commit,)).fetchone():
        raise ValueError("branch history not indexed at revision; build exact ref first")
    return commit,canon


def branch_history(db,recorded_at=None):
    commit,canon=_context(db,recorded_at)
    row=db.execute("SELECT canons_json,primary_canon FROM temporal_revision WHERE commit_sha=?",(commit,)).fetchone()
    lineage=[json.loads(x[0]) for x in db.execute("SELECT evidence_json FROM branch_lineage WHERE commit_sha=? ORDER BY child",(commit,))]
    return {"commit":commit,"authority":"discovery_only","canons":json.loads(row[0]),
            "primary":row[1],"lineage":lineage,
            "interpretation":"Recorded fork metadata; no automatic inheritance or cross-canon authority."}


def branch_matches(db,canon=None,node_id=None,other_canon=None,recorded_at=None,limit=50,offset=0):
    commit,canon=_context(db,recorded_at,canon)
    if not 1<=limit<=200 or offset<0:
        raise ValueError("invalid pagination")
    if other_canon:
        _,other_canon=_context(db,commit,other_canon)
        if other_canon==canon:
            raise ValueError("comparison requires distinct canons")
    results=[]
    for row in db.execute("""SELECT * FROM branch_event_match WHERE commit_sha=?
      AND (left_canon=? OR right_canon=?) ORDER BY left_canon,left_node,right_canon,right_node""",
      (commit,canon,canon)):
        item=dict(row)
        left=item["left_canon"]==canon
        own="left" if left else "right"
        other="right" if left else "left"
        if node_id and item[own+"_node"]!=node_id:
            continue
        if other_canon and item[other+"_canon"]!=other_canon:
            continue
        item["evidence"]=json.loads(item.pop("evidence_json"))
        results.append(item)
    return {"commit":commit,"canon":canon,"authority":"discovery_only",
            "results":results[offset:offset+limit],
            "interpretation":"Chapter candidates only identify matching source sections; reviewed event pairs do not transfer fact validity or knowledge."}


def compare_branches(db,left_canon,left_event,right_canon,right_event,
                     subject,predicate,recorded_at=None,knowledge=False):
    commit,left_canon=_context(db,recorded_at,left_canon)
    _,right_canon=_context(db,commit,right_canon)
    if left_canon==right_canon:
        raise ValueError("comparison requires distinct canons")
    a,b=sorted(((left_canon,left_event),(right_canon,right_event)))
    match=db.execute("""SELECT basis,evidence_json FROM branch_event_match
      WHERE commit_sha=? AND left_canon=? AND left_node=? AND right_canon=? AND right_node=?
      AND basis='reviewed_common_event'""",(commit,*a,*b)).fetchone()
    fn=knowledge_at if knowledge else fact_at
    left=fn(db,subject,predicate,left_event,canon=left_canon,recorded_at=commit)
    right=fn(db,subject,predicate,right_event,canon=right_canon,recorded_at=commit)
    return {"commit":commit,"authority":"discovery_only",
            "alignment":"reviewed_common_event" if match else "unverified_alignment",
            "alignment_evidence":json.loads(match["evidence_json"]) if match else None,
            "left":left,"right":right,
            "interpretation":"Independent canon queries; no automatic transfer or inferred divergence date. Unaligned events are not equivalent story times."}
