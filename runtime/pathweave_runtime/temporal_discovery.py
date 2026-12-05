"""Provenance-bound partial chronology. Recording order is not story time."""
from __future__ import annotations

from collections import deque
import json
import re

SCHEMA = """
CREATE TABLE IF NOT EXISTS temporal_node(
  canon TEXT NOT NULL, node_id TEXT NOT NULL, kind TEXT NOT NULL,
  title TEXT NOT NULL, status TEXT, source_path TEXT NOT NULL,
  source_blob TEXT NOT NULL, line_start INTEGER NOT NULL, line_end INTEGER NOT NULL,
  chapter_position INTEGER, PRIMARY KEY(canon,node_id)
);
CREATE TABLE IF NOT EXISTS temporal_anchor(
  canon TEXT NOT NULL, node_id TEXT NOT NULL, endpoint TEXT NOT NULL,
  package_id TEXT, message_number INTEGER, source_path TEXT, source_blob TEXT,
  line_start INTEGER, line_end INTEGER, classification TEXT,
  resolution TEXT NOT NULL, raw TEXT NOT NULL,
  PRIMARY KEY(canon,node_id,endpoint),
  FOREIGN KEY(canon,node_id) REFERENCES temporal_node ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS temporal_order(
  canon TEXT NOT NULL, earlier_id TEXT NOT NULL, later_id TEXT NOT NULL,
  basis TEXT NOT NULL, source_path TEXT NOT NULL, source_blob TEXT NOT NULL,
  line_start INTEGER NOT NULL, line_end INTEGER NOT NULL, evidence TEXT NOT NULL,
  PRIMARY KEY(canon,earlier_id,later_id,basis),
  FOREIGN KEY(canon,earlier_id) REFERENCES temporal_node(canon,node_id) ON DELETE CASCADE,
  FOREIGN KEY(canon,later_id) REFERENCES temporal_node(canon,node_id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS temporal_order_reverse ON temporal_order(canon,basis,later_id);
"""
CHAPTER = re.compile(r"^## Chapter (\d+[a-z]?)\s*[—–-]\s*(.+?)\s*$", re.M)
DECLARATION = "Events are grouped by chapter, in story order"
ANNOTATIONS = "runtime/discovery/temporal_order.json"


def _line(text, offset):
    return text.count("\n", 0, offset) + 1


def _edges(db, canon, basis):
    result = {}
    for row in db.execute(
        "SELECT * FROM temporal_order WHERE canon=? AND basis=? ORDER BY earlier_id,later_id",
        (canon,basis),
    ):
        edge = dict(row)
        result.setdefault(edge["earlier_id"], []).append(edge)
    return result


def _validate_dag(graph):
    nodes = set(graph)
    for edges in graph.values():
        nodes.update(e["later_id"] for e in edges)
    degree = dict.fromkeys(nodes, 0)
    for edges in graph.values():
        for e in edges:
            degree[e["later_id"]] += 1
    ready = deque(n for n in nodes if degree[n] == 0)
    visited = 0
    while ready:
        n = ready.popleft()
        visited += 1
        for e in graph.get(n, ()):
            target = e["later_id"]
            degree[target] -= 1
            if degree[target] == 0:
                ready.append(target)
    if visited != len(nodes):
        raise ValueError("temporal constraints contain a cycle")


def _path(graph, start, end):
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        node, proof = queue.popleft()
        for edge in graph.get(node, ()):
            target = edge["later_id"]
            if target == end:
                return proof + [edge]
            if target not in seen:
                seen.add(target)
                queue.append((target, proof + [edge]))
    return []


def rebuild_temporal(db, snapshot, registry):
    """Rebuild inside the same transaction as the pinned discovery projection."""
    db.execute("DELETE FROM temporal_node")
    for canon,root in sorted(registry.branches.items()):
        timeline = root + "/04_Timeline.md"
        row = db.execute("SELECT blob FROM source WHERE path=?",(timeline,)).fetchone()
        if row:
            content = snapshot.read_text(timeline)
            headings = list(CHAPTER.finditer(content))
            declaration = content.find(DECLARATION)
            declared = bool(headings and 0 <= declaration < headings[0].start())
            previous = None
            for pos,heading in enumerate(headings,1):
                node = "CHAPTER:" + heading.group(1)
                following = re.search(r"^##\s+",content[heading.end():],re.M)
                end = heading.end()+following.start() if following else len(content)
                db.execute("INSERT INTO temporal_node VALUES(?,?,?,?,?,?,?,?,?,?)",
                           (canon,node,"chapter",heading.group(2),None,timeline,row[0],
                            _line(content,heading.start()),_line(content,end-1),pos))
                if previous and declared:
                    line = _line(content,declaration)
                    db.execute("INSERT INTO temporal_order VALUES(?,?,?,?,?,?,?,?,?)",
                               (canon,previous,node,"chapter",timeline,row[0],line,line,DECLARATION))
                previous = node
        scope = {"ASCENDANT":"ASCENDANT_or_prefork","ROOT":"ROOT_only"}.get(canon)
        for e in db.execute("SELECT * FROM discovery_event WHERE canon_scope=?", (scope,)):
            ident=e["event_id"]
            db.execute("INSERT INTO temporal_node VALUES(?,?,?,?,?,?,?,?,?,?)",
                       (canon,ident,e["family"],e["title"],e["status"],e["index_path"],
                        e["index_blob"],e["index_line_start"],e["index_line_end"],None))
            for a in db.execute("""SELECT a.*,s.classification,s.canon AS source_canon
                  FROM discovery_event_span a LEFT JOIN source s ON s.path=a.source_path
                  WHERE a.event_id=?""",(ident,)):
                resolution=a["resolution"]
                if resolution=="indexed_message_locator" and a["source_canon"]!=canon:
                    resolution="cross_canon_locator_unresolved"
                elif resolution=="indexed_message_locator" and a["classification"]!="exact":
                    resolution="nonexact_locator_unresolved"
                db.execute("INSERT INTO temporal_anchor VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                           (canon,ident,a["endpoint"],a["package_id"],a["message_number"],
                            a["source_path"],a["source_blob"],a["line_start"],a["line_end"],
                            a["classification"],resolution,a["raw"]))
    # An optional, pinned, human-reviewed routing annotation. Text matching
    # verifies provenance, not the semantic truth of the interpretation.
    # Default snapshots have no such edges; absence never becomes chronology.
    try:
        payload = snapshot.read_text(ANNOTATIONS)
    except FileNotFoundError:
        payload = None
    if payload is not None:
        data=json.loads(payload)
        if not isinstance(data,dict) or data.get("schema")!=1 or not isinstance(data.get("edges"),list):
            raise ValueError("invalid temporal annotation schema")
        milestones=data.get("nodes",[])
        if not isinstance(milestones,list):
            raise ValueError("invalid temporal milestone list")
        for item in milestones:
            canon,ident,title=item["canon"],item["node_id"],item["title"]
            if canon not in registry.branches or not re.fullmatch(r"EVT-[A-Z0-9-]+",ident):
                raise ValueError("invalid milestone identity")
            if not isinstance(title,str) or not title.strip():
                raise ValueError("milestone title required")
            source_path,quote=item["source_path"],item["evidence"]
            source=db.execute("""SELECT * FROM source WHERE path=? AND canon=?
              AND (authority IN ('canon_document','save_state')
                OR (kind='transcript' AND hash_verified=1 AND classification='exact'))""",
                (source_path,canon)).fetchone()
            if not source or not isinstance(quote,str) or not quote.strip():
                raise ValueError("milestone requires canon-local evidence")
            content=snapshot.read_text(source_path)
            if content.count(quote)!=1:
                raise ValueError("milestone evidence absent or ambiguous")
            at=content.index(quote)
            db.execute("INSERT INTO temporal_node VALUES(?,?,?,?,?,?,?,?,?,?)",
                       (canon,ident,"milestone",title,"reviewed",source_path,source["blob"],
                        _line(content,at),_line(content,at+len(quote)-1),None))
        for edge in data["edges"]:
            canon=edge["canon"]
            if canon not in registry.branches:
                raise ValueError("temporal annotation canon is unregistered")
            earlier,later=edge["earlier_id"],edge["later_id"]
            if earlier==later:
                raise ValueError("temporal annotation cannot order an event against itself")
            # Require both endpoints to be local nodes. Do not silently bring
            # pre-fork events or alternate-branch events into another canon.
            for ident in (earlier,later):
                node=db.execute("SELECT kind,status FROM temporal_node WHERE canon=? AND node_id=?",
                                (canon,ident)).fetchone()
                if not node:
                    raise ValueError("unknown or cross-canon temporal annotation node")
                if node["kind"] not in ("fight","experiment","milestone") or (node["status"] or "").lower() in ("retired","proposed","cancelled","canceled"):
                    raise ValueError("story annotation requires an indexed non-retired event")
            source_path=edge["source_path"]
            quote=edge["evidence"]
            # Only a canon-local, indexed authority document or verified
            # exact transcript. No shared reference index as story evidence.
            source=db.execute("""SELECT * FROM source WHERE path=? AND canon=?
                AND (authority='canon_document'
                    OR (kind='transcript' AND hash_verified=1 AND classification='exact'))""",
                (source_path,canon)).fetchone()
            if not source or not isinstance(quote,str) or not quote.strip():
                raise ValueError("temporal annotation requires canon-local evidence")
            content=snapshot.read_text(source_path)
            if content.count(quote)!=1:
                raise ValueError("temporal annotation evidence is absent or ambiguous")
            start=content.index(quote)
            db.execute("INSERT INTO temporal_order VALUES(?,?,?,?,?,?,?,?,?)",
                       (canon,earlier,later,"story",source_path,source["blob"],
                        _line(content,start),_line(content,start+len(quote)-1),quote))
    for canon in registry.branches:
        for basis in ("chapter","story"):
            _validate_dag(_edges(db,canon,basis))
    return {name:db.execute("SELECT count(*) FROM "+table).fetchone()[0]
            for name,table in (("temporal_nodes","temporal_node"),
                               ("temporal_anchors","temporal_anchor"),
                               ("temporal_edges","temporal_order"))}


def _meta(db,canon):
    metadata=dict(db.execute("SELECT key,value FROM metadata"))
    if metadata.get("temporal_schema")!="1":
        raise ValueError("temporal projection missing; rebuild the database")
    canon=(canon or metadata["primary"]).upper()
    if canon not in json.loads(metadata["canons"]):
        raise ValueError(f"unknown canon: {canon}")
    return metadata,canon


def _node(db,canon,ident):
    row=db.execute("SELECT * FROM temporal_node WHERE canon=? AND node_id=?",(canon,ident)).fetchone()
    if not row:
        raise ValueError(f"unknown temporal node in {canon}: {ident}")
    return dict(row)


def _anchors(db,canon,ident):
    return [dict(a) for a in db.execute("SELECT * FROM temporal_anchor WHERE canon=? AND node_id=? ORDER BY endpoint DESC",
                                        (canon,ident))]


def temporal_nodes(db,canon=None,node_id=None,kind=None,limit=20,offset=0):
    metadata,canon=_meta(db,canon)
    if not 1<=limit<=200 or offset<0:
        raise ValueError("limit must be between 1 and 200; offset must be nonnegative")
    clauses,params=["canon=?"],[canon]
    for field,value in (("node_id",node_id),("kind",kind)):
        if value is not None:
            clauses.append(field+"=?")
            params.append(value)
    rows=db.execute("SELECT * FROM temporal_node WHERE "+" AND ".join(clauses)+
                    " ORDER BY chapter_position IS NULL,chapter_position,node_id LIMIT ? OFFSET ?",
                    (*params,limit,offset))
    results=[]
    for row in rows:
        item=dict(row)
        item["anchors"]=_anchors(db,canon,item["node_id"])
        results.append(item)
    return {"commit":metadata["commit"],"canon":canon,"authority":"discovery_only",
            "results":results}


def _recorded_range(anchors):
    a={x["endpoint"]:x for x in anchors}
    start,end=a.get("start"),a.get("end")
    if not start or not end:
        return None
    if any(x["resolution"]!="indexed_message_locator" for x in (start,end)):
        return None
    if start["package_id"]!=end["package_id"] or start["message_number"]>end["message_number"]:
        return None
    return start["package_id"],start["message_number"],end["message_number"]


def chronology(db,left,right,basis="story",canon=None):
    metadata,canon=_meta(db,canon)
    if basis not in ("story","chapter","transcript"):
        raise ValueError("unknown chronology basis")
    l,r=_node(db,canon,left),_node(db,canon,right)
    relation,proof,reason="UNKNOWN",[],None
    if left==right:
        relation,reason="SAME_NODE","Same identifier, not proof of simultaneous events."
    elif basis=="transcript":
        la,ra=_anchors(db,canon,left),_anchors(db,canon,right)
        x,y=_recorded_range(la),_recorded_range(ra)
        if not x or not y or x[0]!=y[0]:
            reason="Complete verified same-package message ranges are required."
        elif x[2]<y[1]:
            relation,proof="BEFORE",la+ra
        elif y[2]<x[1]:
            relation,proof="AFTER",la+ra
        else:
            relation,proof="OVERLAPPING_MESSAGE_RANGES",la+ra
        interpretation="Recorded source-message order only, not fictional event order."
    else:
        graph=_edges(db,canon,basis)
        if forward:=_path(graph,left,right):
            relation,proof="BEFORE",forward
        elif reverse:=_path(graph,right,left):
            relation,proof="AFTER",reverse
        else:
            reason="No supported path connects these nodes on this chronology basis."
    interpretation={
        "story":"Curated story-order evidence candidates; verify against canon before asserting.",
        "chapter":"Declared chapter sequence only, not an ordering of all events within chapters.",
        "transcript":"Recorded source-message order only, not fictional event order.",
    }[basis]
    return {"commit":metadata["commit"],"canon":canon,"authority":"discovery_only",
            "basis":basis,"left":l,"right":r,"relation":relation,"proof":proof,
            "reason":reason,"interpretation":interpretation}
