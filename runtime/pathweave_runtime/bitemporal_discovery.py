"""Bitemporal evidence projection: story-event validity x pinned recorded revision.

Only reviewed annotations establish intervals. A recorded snapshot is the
commit examined, not an inferred first-publication or disclosure date.
"""
from __future__ import annotations

import hashlib
import json
from .temporal_discovery import _path, _validate_dag

ANNOTATIONS = "runtime/discovery/temporal_assertions.json"
SCHEMA = """
CREATE TABLE IF NOT EXISTS temporal_revision(
  commit_sha TEXT PRIMARY KEY, primary_canon TEXT NOT NULL,
  canons_json TEXT NOT NULL, digest TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS temporal_revision_node(
  commit_sha TEXT NOT NULL REFERENCES temporal_revision ON DELETE CASCADE,
  canon TEXT NOT NULL, node_id TEXT NOT NULL, node_json TEXT NOT NULL,
  PRIMARY KEY(commit_sha,canon,node_id)
);
CREATE TABLE IF NOT EXISTS temporal_revision_edge(
  commit_sha TEXT NOT NULL REFERENCES temporal_revision ON DELETE CASCADE,
  canon TEXT NOT NULL, earlier_id TEXT NOT NULL, later_id TEXT NOT NULL,
  edge_json TEXT NOT NULL, PRIMARY KEY(commit_sha,canon,earlier_id,later_id)
);
CREATE TABLE IF NOT EXISTS temporal_assertion(
  commit_sha TEXT NOT NULL REFERENCES temporal_revision ON DELETE CASCADE,
  canon TEXT NOT NULL, assertion_id TEXT NOT NULL, subject TEXT NOT NULL,
  predicate TEXT NOT NULL, value_json TEXT NOT NULL,
  valid_from TEXT, valid_until TEXT, end_kind TEXT NOT NULL,
  source_path TEXT NOT NULL, source_blob TEXT NOT NULL,
  line_start INTEGER NOT NULL, line_end INTEGER NOT NULL,
  evidence TEXT NOT NULL, annotation_path TEXT NOT NULL,
  PRIMARY KEY(commit_sha,canon,assertion_id)
);
CREATE INDEX IF NOT EXISTS temporal_assertion_subject
  ON temporal_assertion(commit_sha,canon,subject,predicate);
"""


def _json(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False)


def _nonempty(value,field):
    if not isinstance(value,str) or not value.strip():
        raise ValueError(f"temporal assertion requires {field}")
    return value


def _graph(edges,canon):
    graph={}
    for edge in edges:
        if edge["canon"]==canon:
            graph.setdefault(edge["earlier_id"],[]).append(edge)
    return graph


def _annotation_rows(db,snapshot,registry,nodes,edges):
    try:
        text=snapshot.read_text(ANNOTATIONS)
    except FileNotFoundError:
        return []
    data=json.loads(text)
    if not isinstance(data,dict) or data.get("schema")!=1 or not isinstance(data.get("assertions"),list):
        raise ValueError("invalid temporal assertion schema")
    node_lookup={(n["canon"],n["node_id"]):n for n in nodes}
    graph_lookup={canon:_graph(edges,canon) for canon in registry.branches}
    rows=[]
    seen=set()
    for a in data["assertions"]:
        if not isinstance(a,dict):
            raise ValueError("temporal assertion must be an object")
        canon=_nonempty(a.get("canon"),"canon")
        if canon not in registry.branches:
            raise ValueError("unregistered assertion canon")
        ident=_nonempty(a.get("assertion_id"),"assertion_id")
        if (canon,ident) in seen:
            raise ValueError("duplicate temporal assertion ID")
        seen.add((canon,ident))
        subject=_nonempty(a.get("subject"),"subject")
        predicate=_nonempty(a.get("predicate"),"predicate")
        if not db.execute("SELECT 1 FROM discovery_entity WHERE canon=? AND entity_id=?",
                          (canon,subject)).fetchone():
            raise ValueError("unknown temporal assertion subject")
        if "value" not in a or a["value"] is None:
            raise ValueError("temporal assertion requires non-null value")
        start,end=a.get("valid_from"),a.get("valid_until")
        end_kind=a.get("end_kind")
        if end_kind not in ("event","open","unknown") or (end_kind=="event")!=(end is not None):
            raise ValueError("invalid temporal assertion end boundary")
        for bound in (start,end):
            if bound is not None:
                _nonempty(bound,"event boundary")
                node=node_lookup.get((canon,bound))
                if not node or node["kind"] not in ("fight","experiment","milestone") or (node["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
                    raise ValueError("unknown, inactive or cross-canon assertion boundary")
        if start is not None and end is not None and not _path(graph_lookup[canon],start,end):
            raise ValueError("interval requires supported strict story order")
        path=_nonempty(a.get("source_path"),"source_path")
        quote=_nonempty(a.get("evidence"),"evidence")
        # Do not promote callback or shared mirrors, or raw unknown
        # transcripts. Pending ledger assertions require a future dedicated
        # entry-level validator and are intentionally excluded here.
        source=db.execute("""SELECT * FROM source WHERE path=? AND canon=? AND
           (authority IN ('canon_document','save_state')
            OR (kind='transcript' AND hash_verified=1 AND classification='exact'))""",
           (path,canon)).fetchone()
        if not source:
            raise ValueError("temporal assertion requires canon-local evidence")
        content=snapshot.read_text(path)
        if content.count(quote)!=1:
            raise ValueError("temporal assertion quote absent or ambiguous")
        offset=content.index(quote)
        rows.append({
            "canon":canon,"assertion_id":ident,"subject":subject,"predicate":predicate,
            "value_json":_json(a["value"]),"valid_from":start,"valid_until":end,
            "end_kind":end_kind,"source_path":path,"source_blob":source["blob"],
            "line_start":content.count("\n",0,offset)+1,
            "line_end":content.count("\n",0,offset+len(quote)-1)+1,
            "evidence":quote,"annotation_path":ANNOTATIONS,
        })
    return sorted(rows,key=lambda a:(a["canon"],a["assertion_id"]))


def archive_revision(db,snapshot,registry):
    """Archive the exact projection atomically with the current index refresh."""
    nodes=[dict(r) for r in db.execute("SELECT * FROM temporal_node ORDER BY canon,node_id")]
    edges=[dict(r) for r in db.execute("SELECT * FROM temporal_order WHERE basis='story' ORDER BY canon,earlier_id,later_id")]
    assertions=_annotation_rows(db,snapshot,registry,nodes,edges)
    canons=sorted(registry.branches)
    digest=hashlib.sha256(_json([registry.primary,canons,nodes,edges,assertions]).encode()).hexdigest()
    previous=db.execute("SELECT digest FROM temporal_revision WHERE commit_sha=?",(snapshot.sha,)).fetchone()
    if previous:
        if previous[0]!=digest:
            raise ValueError("archived revision differs; use a new database for changed projection logic")
    else:
        db.execute("INSERT INTO temporal_revision VALUES(?,?,?,?)",
                   (snapshot.sha,registry.primary,_json(canons),digest))
        db.executemany("INSERT INTO temporal_revision_node VALUES(?,?,?,?)",
                       [(snapshot.sha,n["canon"],n["node_id"],_json(n)) for n in nodes])
        db.executemany("INSERT INTO temporal_revision_edge VALUES(?,?,?,?,?)",
                       [(snapshot.sha,e["canon"],e["earlier_id"],e["later_id"],_json(e)) for e in edges])
        db.executemany("""INSERT INTO temporal_assertion(
            commit_sha,canon,assertion_id,subject,predicate,value_json,valid_from,
            valid_until,end_kind,source_path,source_blob,line_start,line_end,evidence,
            annotation_path) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            [(snapshot.sha,a["canon"],a["assertion_id"],a["subject"],a["predicate"],
              a["value_json"],a["valid_from"],a["valid_until"],a["end_kind"],
              a["source_path"],a["source_blob"],a["line_start"],a["line_end"],
              a["evidence"],a["annotation_path"]) for a in assertions])
    return {"temporal_assertions":len(assertions),
            "archived_temporal_revisions":db.execute("SELECT count(*) FROM temporal_revision").fetchone()[0]}


def _revision(db,commit=None,canon=None):
    metadata=dict(db.execute("SELECT key,value FROM metadata"))
    if metadata.get("bitemporal_schema")!="1":
        raise ValueError("bitemporal projection missing; rebuild the database")
    commit=commit or metadata["commit"]
    row=db.execute("SELECT * FROM temporal_revision WHERE commit_sha=?",(commit,)).fetchone()
    if not row:
        raise ValueError("revision not indexed; build that exact Git ref first")
    canon=(canon or row["primary_canon"]).upper()
    if canon not in json.loads(row["canons_json"]):
        raise ValueError("canon not registered at selected revision")
    return commit,canon


def revisions(db):
    _revision(db)
    rows=[dict(r) for r in db.execute("""SELECT r.commit_sha,r.primary_canon,r.canons_json,r.digest,
      (SELECT count(*) FROM temporal_assertion a WHERE a.commit_sha=r.commit_sha) assertion_count
      FROM temporal_revision r ORDER BY r.commit_sha""")]
    for row in rows:
        row["canons"]=json.loads(row.pop("canons_json"))
    return {"authority":"discovery_only","ordering":"SHA lexical order, not recorded chronology","results":rows}


def _assertions(db,commit,canon,subject=None,predicate=None):
    terms=["commit_sha=?","canon=?"]
    params=[commit,canon]
    for k,v in (("subject",subject),("predicate",predicate)):
        if v is not None:
            terms.append(k+"=?")
            params.append(v)
    result=[]
    for row in db.execute("SELECT * FROM temporal_assertion WHERE "+" AND ".join(terms)+
                          " ORDER BY assertion_id",params):
        item=dict(row)
        item["value"]=json.loads(item.pop("value_json"))
        result.append(item)
    return result


def assertion_history(db,subject=None,predicate=None,canon=None,recorded_at=None):
    commit,canon=_revision(db,recorded_at,canon)
    return {"commit":commit,"canon":canon,"authority":"discovery_only",
            "results":_assertions(db,commit,canon,subject,predicate)}


def _compare_position(graph, a,b):
    if a is None or b is None:
        return "UNKNOWN",[]
    if a==b:
        return "EQUAL",[]
    if p:=_path(graph,a,b):
        return "BEFORE",p
    if p:=_path(graph,b,a):
        return "AFTER",p
    return "UNKNOWN",[]


def fact_at(db,subject,predicate,at_event,canon=None,recorded_at=None):
    commit,canon=_revision(db,recorded_at,canon)
    row=db.execute("SELECT node_json FROM temporal_revision_node WHERE commit_sha=? AND canon=? AND node_id=?",
                   (commit,canon,at_event)).fetchone()
    if not row:
        raise ValueError("story event not indexed at selected revision")
    node=json.loads(row[0])
    if node["kind"] not in ("fight","experiment","milestone") or (node["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
        raise ValueError("query requires an active indexed story event")
    graph=_graph([json.loads(r[0]) for r in db.execute(
        "SELECT edge_json FROM temporal_revision_edge WHERE commit_sha=? AND canon=? ORDER BY earlier_id,later_id",
        (commit,canon))],canon)
    _validate_dag(graph)
    matches,uncertain,excluded=[],[],[]
    for assertion in _assertions(db,commit,canon,subject,predicate):
        start,start_proof=_compare_position(graph,assertion["valid_from"],at_event)
        end,end_proof=_compare_position(graph,at_event,assertion["valid_until"])
        item={**assertion,"start_relation":start,"end_relation":end,
              "start_proof":start_proof,"end_proof":end_proof}
        if start=="AFTER" or end in ("AFTER","EQUAL"):
            excluded.append(item)
        elif start in ("EQUAL","BEFORE") and (assertion["end_kind"]=="open" or end=="BEFORE"):
            matches.append(item)
        else:
            uncertain.append(item)
    values={_json(a["value"]) for a in matches}
    state="CONFLICT" if len(values)>1 else (
        "SUPPORTED" if len(values)==1 and not uncertain else "UNRESOLVED")
    return {"commit":commit,"canon":canon,"authority":"discovery_only","story_event":at_event,
            "subject":subject,"predicate":predicate,"state":state,
            "value":matches[0]["value"] if state=="SUPPORTED" else None,
            "matches":matches,"uncertain":uncertain,"excluded":excluded,
            "interpretation":"Reviewed interval candidates only; current canon authority, PENDING changes, and semantic applicability require review."}


def compare_assertions(db,before,after,canon=None,subject=None,predicate=None):
    old,canon=_revision(db,before,canon)
    new,_=_revision(db,after,canon)
    a={x["assertion_id"]:x for x in _assertions(db,old,canon,subject,predicate)}
    b={x["assertion_id"]:x for x in _assertions(db,new,canon,subject,predicate)}
    changes=[]
    for ident in sorted(a.keys()|b.keys()):
        x,y=a.get(ident),b.get(ident)
        def payload(item):
            return {k:v for k,v in item.items() if k!="commit_sha"} if item is not None else None
        if payload(x)==payload(y):
            continue
        changes.append({"assertion_id":ident,
                        "change":"ADDED" if x is None else "REMOVED" if y is None else "REVISED",
                        "before":x,"after":y})
    return {"before_commit":old,"after_commit":new,"canon":canon,"authority":"discovery_only",
            "changes":changes,"interpretation":"Snapshot differences, not inferred retcons or first-recorded dates."}
