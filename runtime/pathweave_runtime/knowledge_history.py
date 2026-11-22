"""Reviewed, per-person epistemic transitions over an archived story graph.

Receipt of a message, a belief, and knowledge are distinct. World truth
is not inferred from this projection, nor is character knowledge inferred
from presence, co-mentions, or the world-fact projection.
"""
from __future__ import annotations

import hashlib
import json
from .bitemporal_discovery import _json, _revision, _graph, _compare_position
from .temporal_discovery import _validate_dag

ANNOTATIONS="runtime/discovery/knowledge_transitions.json"
SCHEMA="""
CREATE TABLE IF NOT EXISTS knowledge_revision(
  commit_sha TEXT PRIMARY KEY REFERENCES temporal_revision ON DELETE CASCADE,
  digest TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS knowledge_transition(
  commit_sha TEXT NOT NULL REFERENCES knowledge_revision ON DELETE CASCADE,
  canon TEXT NOT NULL, transition_id TEXT NOT NULL,
  holder_id TEXT NOT NULL, fact_key TEXT NOT NULL, proposition TEXT NOT NULL,
  event_id TEXT NOT NULL, mode TEXT NOT NULL, state TEXT NOT NULL,
  belief_json TEXT, communicator_id TEXT, source_path TEXT NOT NULL,
  source_blob TEXT NOT NULL, line_start INTEGER NOT NULL, line_end INTEGER NOT NULL,
  evidence TEXT NOT NULL,
  PRIMARY KEY(commit_sha,canon,transition_id)
);
CREATE INDEX IF NOT EXISTS knowledge_transition_lookup
  ON knowledge_transition(commit_sha,canon,holder_id,fact_key);
"""
MODES={
    "disclosure":{"KNOWN","BELIEVED","UNRESOLVED"},
    "observation":{"KNOWN","BELIEVED","UNRESOLVED"},
    "inference":{"BELIEVED","UNRESOLVED"},
    "correction":{"KNOWN","BELIEVED","UNKNOWN","UNRESOLVED"},
    "forgetting":{"UNKNOWN","UNRESOLVED"},
    "baseline":{"KNOWN","UNKNOWN","BELIEVED","UNRESOLVED"},
}


def _required(row,key):
    result=row.get(key)
    if not isinstance(result,str) or not result.strip():
        raise ValueError(f"knowledge transition requires {key}")
    return result


def _person(db,canon,identity):
    row=db.execute("SELECT independent_personhood FROM discovery_entity WHERE canon=? AND entity_id=?",
                   (canon,identity)).fetchone()
    if not row or not row[0]:
        raise ValueError("knowledge transition requires a canon-local independent person")


def archive_knowledge(db,snapshot,registry):
    try:
        data=json.loads(snapshot.read_text(ANNOTATIONS))
    except FileNotFoundError:
        data={"schema":1,"transitions":[]}
    if not isinstance(data,dict) or data.get("schema")!=1 or not isinstance(data.get("transitions"),list):
        raise ValueError("invalid knowledge transition schema")
    rows=[]
    seen=set()
    propositions={}
    for a in data["transitions"]:
        if not isinstance(a,dict):
            raise ValueError("invalid knowledge transition row")
        canon=_required(a,"canon")
        ident=_required(a,"transition_id")
        holder=_required(a,"holder_id")
        fact=_required(a,"fact_key")
        prop=_required(a,"proposition")
        event=_required(a,"event_id")
        mode,state=_required(a,"mode"),_required(a,"state")
        if canon not in registry.branches or (canon,ident) in seen:
            raise ValueError("unregistered canon or duplicate transition ID")
        seen.add((canon,ident))
        if propositions.setdefault((canon,fact),prop)!=prop:
            raise ValueError("inconsistent proposition for knowledge fact key")
        if state not in MODES.get(mode,set()):
            raise ValueError("invalid knowledge transition state for mode")
        belief=a.get("belief")
        if (state=="BELIEVED")!=(belief is not None):
            raise ValueError("belief payload required only for BELIEVED state")
        _person(db,canon,holder)
        communicator=a.get("communicator_id")
        if communicator is not None:
            _required(a,"communicator_id")
            _person(db,canon,communicator)
        node=db.execute("SELECT kind,status FROM temporal_node WHERE canon=? AND node_id=?",(canon,event)).fetchone()
        if not node or node["kind"] not in ("fight","experiment","milestone") or (node["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
            raise ValueError("knowledge transition requires local active story event")
        path,quote=_required(a,"source_path"),_required(a,"evidence")
        source=db.execute("""SELECT * FROM source WHERE path=? AND canon=?
          AND (authority IN ('canon_document','save_state')
            OR (kind='transcript' AND hash_verified=1 AND classification='exact'))""",
            (path,canon)).fetchone()
        if not source:
            raise ValueError("knowledge transition requires canon-local evidence")
        content=snapshot.read_text(path)
        if content.count(quote)!=1:
            raise ValueError("knowledge transition quote absent or ambiguous")
        pos=content.index(quote)
        rows.append((snapshot.sha,canon,ident,holder,fact,prop,event,mode,state,
                     _json(belief) if belief is not None else None,communicator,path,
                     source["blob"],content.count("\n",0,pos)+1,
                     content.count("\n",0,pos+len(quote)-1)+1,quote))
    rows.sort(key=lambda r:(r[1],r[2]))
    digest=hashlib.sha256(_json(rows).encode()).hexdigest()
    previous=db.execute("SELECT digest FROM knowledge_revision WHERE commit_sha=?",(snapshot.sha,)).fetchone()
    if previous and previous[0]!=digest:
        raise ValueError("archived knowledge revision differs")
    if not previous:
        db.execute("INSERT INTO knowledge_revision VALUES(?,?)",(snapshot.sha,digest))
        db.executemany("INSERT INTO knowledge_transition VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",rows)
    return {"knowledge_transitions":len(rows)}


def _context(db,recorded_at,canon):
    commit,canon=_revision(db,recorded_at,canon)
    if not db.execute("SELECT 1 FROM knowledge_revision WHERE commit_sha=?",(commit,)).fetchone():
        raise ValueError("knowledge history not indexed at this revision; rebuild that exact ref")
    return commit,canon


def _rows(db,commit,canon,holder=None,fact=None):
    conditions,args=["commit_sha=?","canon=?"],[commit,canon]
    for field,val in (("holder_id",holder),("fact_key",fact)):
        if val is not None:
            conditions.append(field+"=?")
            args.append(val)
    result=[]
    for row in db.execute("SELECT * FROM knowledge_transition WHERE "+" AND ".join(conditions)+" ORDER BY transition_id",args):
        item=dict(row)
        raw=item.pop("belief_json")
        item["belief"]=json.loads(raw) if raw is not None else None
        result.append(item)
    return result


def knowledge_history(db,holder=None,fact=None,canon=None,recorded_at=None):
    commit,canon=_context(db,recorded_at,canon)
    return {"commit":commit,"canon":canon,"authority":"discovery_only",
            "ordering":"stable transition ID, not chronological order",
            "results":_rows(db,commit,canon,holder,fact)}


def knowledge_at(db,holder,fact,event,canon=None,recorded_at=None):
    commit,canon=_context(db,recorded_at,canon)
    node=db.execute("SELECT node_json FROM temporal_revision_node WHERE commit_sha=? AND canon=? AND node_id=?",
                    (commit,canon,event)).fetchone()
    if not node:
        raise ValueError("story event not indexed at selected revision")
    target=json.loads(node[0])
    if target["kind"] not in ("fight","experiment","milestone") or (target["status"] or "").lower() in ("retired","proposed","abandoned","cancelled","canceled"):
        raise ValueError("knowledge query requires active story event")
    graph=_graph([json.loads(r[0]) for r in db.execute(
        "SELECT edge_json FROM temporal_revision_edge WHERE commit_sha=? AND canon=? ORDER BY earlier_id,later_id",
        (commit,canon))],canon)
    _validate_dag(graph)
    eligible,uncertain,future=[],[],[]
    for row in _rows(db,commit,canon,holder,fact):
        relation,proof=_compare_position(graph,row["event_id"],event)
        item={**row,"relation_to_query":relation,"proof":proof}
        (eligible if relation in ("BEFORE","EQUAL") else future if relation=="AFTER" else uncertain).append(item)
    # Only a supported strict order can supersede a prior epistemic state.
    # Conflicting same-event or incomparable maximal states remain conflicts.
    maximal=[]
    superseded=[]
    for item in eligible:
        successors=[]
        for other in eligible:
            relation,proof=_compare_position(graph,item["event_id"],other["event_id"])
            if relation=="BEFORE":
                successors.append({"transition_id":other["transition_id"],"proof":proof})
        if successors:
            superseded.append({**item,"superseded_by":successors})
        else:
            maximal.append(item)
    states={(x["state"],_json(x["belief"])) for x in maximal}
    if len(states)>1:
        state="CONFLICT"
    elif not states or uncertain:
        state="UNRESOLVED"
    else:
        state=next(iter(states))[0]
    return {"commit":commit,"canon":canon,"authority":"discovery_only",
            "holder_id":holder,"fact_key":fact,"story_event":event,"state":state,
            "belief":maximal[0]["belief"] if state=="BELIEVED" else None,
            "support":maximal,"superseded":superseded,"uncertain":uncertain,"future":future,
            "interpretation":"Reviewed historical evidence candidates; not an RP knowledge grant. Query is after the indicated event boundary. Missing evidence is UNRESOLVED."}
