"""Structured, provenance-bearing discovery; never a new canon authority."""
from __future__ import annotations

import json
import re

from .canon import CanonAccess
from .context import SceneContextCompiler
from .entities import IdentityResolutionError

SCHEMA = """
CREATE TABLE IF NOT EXISTS discovery_entity(
  canon TEXT NOT NULL, entity_id TEXT NOT NULL, name TEXT NOT NULL,
  independent_personhood INTEGER NOT NULL, origin_id TEXT, source TEXT,
  PRIMARY KEY(canon,entity_id)
);
CREATE TABLE IF NOT EXISTS discovery_alias(
  canon TEXT NOT NULL, entity_id TEXT NOT NULL, label TEXT NOT NULL,
  scope TEXT NOT NULL,
  PRIMARY KEY(canon,entity_id,label,scope),
  FOREIGN KEY(canon,entity_id) REFERENCES discovery_entity ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS discovery_alias_lookup ON discovery_alias(canon,label,scope);
CREATE TABLE IF NOT EXISTS discovery_event(
  event_id TEXT PRIMARY KEY, canon_scope TEXT NOT NULL, family TEXT NOT NULL,
  title TEXT NOT NULL, kind TEXT, status TEXT, location TEXT, question TEXT,
  result TEXT, who_raw TEXT, source_note TEXT, chapter_raw TEXT,
  index_path TEXT NOT NULL, index_line_start INTEGER NOT NULL,
  index_line_end INTEGER NOT NULL, index_blob TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS discovery_event_who(
  event_id TEXT NOT NULL REFERENCES discovery_event ON DELETE CASCADE,
  ordinal INTEGER NOT NULL, label TEXT NOT NULL, entity_id TEXT,
  resolution TEXT NOT NULL, PRIMARY KEY(event_id,ordinal)
);
CREATE TABLE IF NOT EXISTS discovery_event_tag(
  event_id TEXT NOT NULL REFERENCES discovery_event ON DELETE CASCADE,
  tag TEXT NOT NULL, PRIMARY KEY(event_id,tag)
);
CREATE TABLE IF NOT EXISTS discovery_event_related(
  event_id TEXT NOT NULL REFERENCES discovery_event ON DELETE CASCADE,
  target_id TEXT NOT NULL, PRIMARY KEY(event_id,target_id)
);
CREATE TABLE IF NOT EXISTS discovery_event_span(
  event_id TEXT NOT NULL REFERENCES discovery_event ON DELETE CASCADE,
  endpoint TEXT NOT NULL, raw TEXT NOT NULL, package_id TEXT, message_number INTEGER,
  source_path TEXT, source_blob TEXT, line_start INTEGER, line_end INTEGER,
  resolution TEXT NOT NULL, PRIMARY KEY(event_id,endpoint)
);
CREATE INDEX IF NOT EXISTS discovery_event_scope ON discovery_event(canon_scope,family,kind);
CREATE INDEX IF NOT EXISTS discovery_event_who_lookup ON discovery_event_who(label,entity_id);
CREATE INDEX IF NOT EXISTS discovery_event_tags ON discovery_event_tag(tag);
"""
EVENT = re.compile(r"^##\s+((?:FIGHT|EXP)-(?:ASC|ROOT)-\d+)\s+[—–-]\s+(.+?)\s*$", re.M)
LOCATOR = re.compile(r"\b(TX-[A-Z]+-\d{8}-\d{3})\s+(\S+)\s+msg\s+(\d+)\b")
RELATED = re.compile(r"\b(?:FIGHT|EXP)-(?:ASC|ROOT)-\d+\b")


def _key(text):
    return " ".join(text.casefold().split())


def parse_events(text):
    """Keep indexed fields verbatim; independent of source narrative parsing."""
    matches = list(EVENT.finditer(text))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[m.end():end]
        fields = {}
        for line in block.splitlines():
            for part in line.split(" · ") if line.startswith("Kind:") else [line]:
                match = re.match(r"^(Start|End|Chapter|Kind|Status|Who|Location|Question|Result|Outcome|Tags|Related|Source):\s*(.*)$", part)
                if match:
                    key, value = match.groups()
                    fields[key] = fields.get(key, "") + ("\n" if key in fields else "") + value
        yield m.group(1), m.group(2), fields, text.count("\n",0,m.start())+1, text.count("\n",0,end)+int(not text[:end].endswith("\n"))


def who_labels(value):
    """Do not treat names inside parenthetical recounting notes as witnesses."""
    if not value:
        return []
    return [part.strip() for part in re.split(r",\s*(?![^()]*\))", value) if part.strip()]


def resolve_label(graph, label):
    # Historical index labels have no asserted cover scope. If any scoped
    # candidate conflicts with global resolution, preserve ambiguity.
    try:
        identity = graph.person_id(label)
    except IdentityResolutionError:
        return None, "unresolved"
    for binding in graph.aliases_for_scope("academy"):
        if _key(binding.label) == _key(label):
            try:
                if graph.person_id(graph.records[binding.entity_id].canonical_name) != identity:
                    return None, "scope_ambiguous"
            except IdentityResolutionError:
                return None, "unresolved"
    return identity, "current_graph_label_match"


def _span(db, event_id, endpoint, raw):
    match = LOCATOR.search(raw)
    package, number, path, blob, start, end = (None,)*6
    resolution = "unmapped"
    if match:
        package, stated_path, msg = match.groups()
        number = int(msg)
        row = db.execute("""SELECT r.path,s.blob,r.line_start,r.line_end
          FROM record r JOIN source s ON s.path=r.path
          WHERE s.package_id=? AND r.message_number=? AND s.hash_verified=1
          AND r.path=?""", (package,number,stated_path)).fetchone()
        resolution = "locator_not_indexed"
        if row:
            path,blob,start,end = row
            resolution = "indexed_message_locator"
    db.execute("INSERT INTO discovery_event_span VALUES(?,?,?,?,?,?,?,?,?,?)",
               (event_id,endpoint,raw,package,number,path,blob,start,end,resolution))


def rebuild_structured(db, snapshot, registry):
    """Called inside the same transaction as the lexical index refresh."""
    db.execute("DELETE FROM discovery_event")
    db.execute("DELETE FROM discovery_entity")
    graphs = {}
    for canon, root in sorted(registry.branches.items()):
        graph = SceneContextCompiler(CanonAccess(snapshot,canon,root)).identity_graph()
        graphs[canon] = graph
        for identity in sorted(graph.records):
            item = graph.records[identity]
            db.execute("INSERT INTO discovery_entity VALUES(?,?,?,?,?,?)",
                       (canon,identity,item.canonical_name,int(item.independent_personhood),item.origin_id,item.source))
        for scope in (None,"academy"):
            for binding in graph.aliases_for_scope(scope):
                db.execute("INSERT OR IGNORE INTO discovery_alias VALUES(?,?,?,?)",
                           (canon,binding.entity_id,binding.label,scope or ""))
    for path in ("reference/FIGHT_INDEX.md","reference/EXPERIMENT_INDEX.md"):
        source = db.execute("SELECT blob FROM source WHERE path=?", (path,)).fetchone()
        if not source:
            continue
        for event_id,title,fields,start,end in parse_events(snapshot.read_text(path)):
            family,branch,_ = event_id.split("-")
            canon = "ASCENDANT" if branch == "ASC" else "ROOT"
            scope = "ASCENDANT_or_prefork" if branch == "ASC" else "ROOT_only"
            db.execute("INSERT INTO discovery_event VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (event_id,scope,"fight" if family=="FIGHT" else "experiment",
                        title,fields.get("Kind"),fields.get("Status"),fields.get("Location"),
                        fields.get("Question"),fields.get("Result",fields.get("Outcome")),
                        fields.get("Who"),fields.get("Source"),fields.get("Chapter"),
                        path,start,end,source[0]))
            for i,label in enumerate(who_labels(fields.get("Who"))):
                identity,resolution = resolve_label(graphs[canon],label) if canon in graphs else (None,"unresolved")
                db.execute("INSERT INTO discovery_event_who VALUES(?,?,?,?,?)",
                           (event_id,i,label,identity,resolution))
            for tag in set(re.findall(r"#([\w-]+)",fields.get("Tags",""))):
                db.execute("INSERT INTO discovery_event_tag VALUES(?,?)",(event_id,tag))
            for target in set(RELATED.findall(fields.get("Related",""))):
                db.execute("INSERT INTO discovery_event_related VALUES(?,?)",(event_id,target))
            for endpoint in ("Start","End"):
                if endpoint in fields:
                    _span(db,event_id,endpoint.lower(),fields[endpoint])
    return {k:db.execute("SELECT count(*) FROM "+table).fetchone()[0]
            for k,table in (("entities","discovery_entity"),("events","discovery_event"),
                            ("event_spans","discovery_event_span"))}


def _metadata(db,canon):
    meta = dict(db.execute("SELECT key,value FROM metadata"))
    if meta.get("structured_schema") != "1":
        raise ValueError("structured index missing; rebuild the database")
    canon = (canon or meta["primary"]).upper()
    if canon not in json.loads(meta["canons"]):
        raise ValueError(f"unknown canon: {canon}")
    return meta,canon


def entities(db,canon=None,name=None,scope=None,limit=100):
    meta,canon = _metadata(db,canon)
    if not 1 <= limit <= 200:
        raise ValueError("limit must be between 1 and 200")
    results = []
    for row in db.execute("SELECT * FROM discovery_entity WHERE canon=? ORDER BY entity_id",(canon,)):
        item = dict(row)
        aliases = [dict(a) for a in db.execute(
            "SELECT label,scope FROM discovery_alias WHERE canon=? AND entity_id=? ORDER BY scope,label",
            (canon,item["entity_id"]))]
        visible = [a for a in aliases if not a["scope"] or a["scope"] == scope]
        if name and _key(name) not in {_key(item["name"]),_key(item["entity_id"]),*(_key(a["label"]) for a in visible)}:
            continue
        item["aliases"] = visible
        results.append(item)
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only",
            "results":results[:limit]}


def events(db,canon=None,family=None,participant=None,entity_id=None,tag=None,
           event_id=None,kind=None,status=None,limit=20):
    meta,canon = _metadata(db,canon)
    if not 1 <= limit <= 200:
        raise ValueError("limit must be between 1 and 200")
    scope = {"ASCENDANT":"ASCENDANT_or_prefork","ROOT":"ROOT_only"}.get(canon)
    clauses,params = ["e.canon_scope=?"],[scope]
    for column,value in (("family",family),("event_id",event_id),("kind",kind),("status",status)):
        if value is not None:
            clauses.append("e."+column+"=?")
            params.append(value)
    if participant is not None:
        clauses.append("EXISTS(SELECT 1 FROM discovery_event_who w WHERE w.event_id=e.event_id AND lower(w.label)=lower(?))")
        params.append(participant)
    if entity_id is not None:
        clauses.append("EXISTS(SELECT 1 FROM discovery_event_who w WHERE w.event_id=e.event_id AND w.entity_id=?)")
        params.append(entity_id)
    if tag is not None:
        clauses.append("EXISTS(SELECT 1 FROM discovery_event_tag t WHERE t.event_id=e.event_id AND t.tag=?)")
        params.append(tag.removeprefix("#"))
    params.append(limit)
    results=[]
    for row in db.execute("SELECT e.* FROM discovery_event e WHERE "+" AND ".join(clauses)+" ORDER BY e.event_id LIMIT ?",params):
        item=dict(row)
        ident=item["event_id"]
        item["indexed_who_labels"]=[dict(w) for w in db.execute("SELECT label,entity_id,resolution FROM discovery_event_who WHERE event_id=? ORDER BY ordinal",(ident,))]
        item["tags"]=[r[0] for r in db.execute("SELECT tag FROM discovery_event_tag WHERE event_id=? ORDER BY tag",(ident,))]
        item["related"]=[r[0] for r in db.execute("SELECT target_id FROM discovery_event_related WHERE event_id=? ORDER BY target_id",(ident,))]
        item["source_spans"]=[dict(r) for r in db.execute("SELECT * FROM discovery_event_span WHERE event_id=? ORDER BY endpoint DESC",(ident,))]
        results.append(item)
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only",
            "scope":scope,"results":results}
