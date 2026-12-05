"""Revision-bound relationship evidence and conservative knowledge assertions.

A snapshot records what the existing compilers can establish at that Git
revision. It never establishes a fictional disclosure date or a relationship
status by inference from a co-mention.
"""
from __future__ import annotations

import json
from .canon import CanonAccess
from .context import SceneContextCompiler
from .characters import CharacterBundleCompiler
from .knowledge import KnowledgeCompiler
from .relationships import RelationshipCompiler

SCHEMA = """
CREATE TABLE IF NOT EXISTS discovery_relationship(
  canon TEXT NOT NULL, left_id TEXT NOT NULL, right_id TEXT NOT NULL,
  source_path TEXT NOT NULL, excerpts_json TEXT NOT NULL, pending_json TEXT NOT NULL,
  PRIMARY KEY(canon,left_id,right_id)
);
CREATE TABLE IF NOT EXISTS discovery_knowledge_assertion(
  canon TEXT NOT NULL, ordinal INTEGER NOT NULL,
  entity_id TEXT NOT NULL, fact_id TEXT NOT NULL, state TEXT NOT NULL,
  statement TEXT NOT NULL, source_path TEXT NOT NULL, precedence INTEGER NOT NULL,
  PRIMARY KEY(canon,ordinal)
);
CREATE INDEX IF NOT EXISTS discovery_knowledge_lookup
  ON discovery_knowledge_assertion(canon,entity_id,fact_id);
CREATE TABLE IF NOT EXISTS discovery_knowledge_effective(
  canon TEXT NOT NULL, entity_id TEXT NOT NULL, fact_id TEXT NOT NULL,
  state TEXT NOT NULL, precedence INTEGER NOT NULL,
  PRIMARY KEY(canon,entity_id,fact_id)
);
CREATE TABLE IF NOT EXISTS discovery_knowledge_context(
  canon TEXT PRIMARY KEY, active_scopes_json TEXT NOT NULL,
  active_participants_json TEXT NOT NULL
);
"""


def rebuild_facts(db, snapshot, registry):
    for table in ("discovery_relationship","discovery_knowledge_assertion",
                  "discovery_knowledge_effective","discovery_knowledge_context"):
        db.execute("DELETE FROM "+table)
    for canon_id,root in sorted(registry.branches.items()):
        canon = CanonAccess(snapshot,canon_id,root)
        compiler = SceneContextCompiler(canon)
        graph = compiler.identity_graph()
        # The scene compiler supplies the actual scoped context. Off-scene
        # characters never inherit the active cover simply because it exists.
        scene = compiler.compile()
        active = set(scene.participant_entity_ids)
        ids = tuple(sorted(i for i,e in graph.records.items() if e.independent_personhood))
        scene_bundles = {b.entity_id:b for b in scene.character_bundles}
        unscoped = CharacterBundleCompiler(canon,graph)
        bundles = tuple(scene_bundles[i] if i in active and i in scene_bundles
                        else unscoped.compile(i,include_global_authority=False)
                        for i in ids)
        scopes = scene.active_scopes
        matrix = KnowledgeCompiler().compile(
            bundles, pending_story_overrides=scene.pending_story_overrides,
            grounding_sha=snapshot.sha,current_state_text=canon.current_state(),
            current_state_source=f"{root}/00_CURRENT_STATE.md",
            identity_graph=graph,active_scope=scopes[0] if len(scopes)==1 else None,
        )
        db.execute("INSERT INTO discovery_knowledge_context VALUES(?,?,?)",
                   (canon_id,json.dumps(scopes),json.dumps(sorted(active))))
        for ordinal,a in enumerate(matrix.assertions):
            db.execute("INSERT INTO discovery_knowledge_assertion VALUES(?,?,?,?,?,?,?,?)",
                       (canon_id,ordinal,a.entity_id,a.fact_id,a.state.value,
                        a.statement,a.source_path,a.precedence))
        for a in matrix.effective():
            db.execute("INSERT INTO discovery_knowledge_effective VALUES(?,?,?,?,?)",
                       (canon_id,a["entity_id"],a["fact_id"],a["state"],a["precedence"]))
        for bundle in RelationshipCompiler(canon,graph).compile_for(ids):
            db.execute("INSERT INTO discovery_relationship VALUES(?,?,?,?,?,?)",
                       (canon_id,bundle.left_id,bundle.right_id,bundle.source_path,
                        json.dumps(bundle.excerpts,ensure_ascii=False),
                        json.dumps([e.as_dict() for e in bundle.pending_overrides],ensure_ascii=False)))
    return {k:db.execute("SELECT count(*) FROM "+table).fetchone()[0]
            for k,table in (("relationship_bundles","discovery_relationship"),
                            ("knowledge_assertions","discovery_knowledge_assertion"),
                            ("effective_knowledge","discovery_knowledge_effective"))}


def _metadata(db,canon):
    meta = dict(db.execute("SELECT key,value FROM metadata"))
    if meta.get("facts_schema") != "1":
        raise ValueError("fact projection missing; rebuild the database")
    canon = (canon or meta["primary"]).upper()
    if canon not in json.loads(meta["canons"]):
        raise ValueError(f"unknown canon: {canon}")
    return meta,canon


def _validate_limit(limit):
    if not 1<=limit<=200:
        raise ValueError("limit must be between 1 and 200")


def _entity(db,canon,identity):
    if not db.execute("SELECT 1 FROM discovery_entity WHERE canon=? AND entity_id=?",
                      (canon,identity)).fetchone():
        raise ValueError(f"unknown entity ID: {identity}")


def relationships(db,canon=None,entity_id=None,other_id=None,limit=20):
    meta,canon = _metadata(db,canon)
    _validate_limit(limit)
    if other_id and not entity_id:
        raise ValueError("other_id requires entity_id")
    terms,params = ["canon=?"],[canon]
    for identity in (entity_id,other_id):
        if identity:
            _entity(db,canon,identity)
            terms.append("(left_id=? OR right_id=?)")
            params.extend((identity,identity))
    if entity_id and other_id and entity_id==other_id:
        raise ValueError("relationship requires distinct entities")
    params.append(limit)
    results=[]
    for row in db.execute("SELECT * FROM discovery_relationship WHERE "+
                          " AND ".join(terms)+" ORDER BY left_id,right_id LIMIT ?",params):
        item=dict(row)
        item["excerpts"]=json.loads(item.pop("excerpts_json"))
        item["pending_overrides"]=json.loads(item.pop("pending_json"))
        item["interpretation"]="evidence candidates, not a resolved relationship status"
        results.append(item)
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only",
            "results":results}


def knowledge(db,canon=None,entity_id=None,fact_id=None,query=None,limit=20):
    meta,canon = _metadata(db,canon)
    _validate_limit(limit)
    if entity_id:
        _entity(db,canon,entity_id)
    terms,params=["e.canon=?"],[canon]
    if entity_id:
        terms.append("e.entity_id=?")
        params.append(entity_id)
    if fact_id:
        terms.append("e.fact_id=?")
        params.append(fact_id)
    if query:
        # Substring lookup over explicit asserted statements; no semantic
        # equivalence or fact identity is inferred.
        terms.append("""EXISTS(SELECT 1 FROM discovery_knowledge_assertion a
          WHERE a.canon=e.canon AND a.entity_id=e.entity_id AND a.fact_id=e.fact_id
          AND instr(lower(a.statement),lower(?))>0)""")
        params.append(query)
    params.append(limit)
    results=[]
    for row in db.execute("SELECT e.* FROM discovery_knowledge_effective e WHERE "+
                          " AND ".join(terms)+" ORDER BY entity_id,fact_id LIMIT ?",params):
        item=dict(row)
        item["assertions"]=[dict(a) for a in db.execute(
            """SELECT state,statement,source_path,precedence
               FROM discovery_knowledge_assertion
               WHERE canon=? AND entity_id=? AND fact_id=? ORDER BY precedence DESC,ordinal""",
            (canon,item["entity_id"],item["fact_id"]))]
        results.append(item)
    context=db.execute("SELECT * FROM discovery_knowledge_context WHERE canon=?",(canon,)).fetchone()
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only",
            "default":"UNRESOLVED","active_scopes":json.loads(context["active_scopes_json"]),
            "active_participants":json.loads(context["active_participants_json"]),"results":results}


def compare_knowledge(before,after,canon=None,entity_id=None):
    """Compare two already-built snapshots. Missing assertions stay unresolved.

    The caller chooses chronological order; we do not infer ancestry, dates,
    disclosures or causality from a changed effective projection.
    """
    old,canon = _metadata(before,canon)
    new,_ = _metadata(after,canon)
    def rows(db):
        sql="SELECT entity_id,fact_id,state,precedence FROM discovery_knowledge_effective WHERE canon=?"
        args=[canon]
        if entity_id:
            sql+=" AND entity_id=?"
            args.append(entity_id)
        return {(r["entity_id"],r["fact_id"]):(r["state"],r["precedence"]) for r in db.execute(sql,args)}
    a,b=rows(before),rows(after)
    changes=[]
    for key in sorted(a.keys()|b.keys()):
        x,y=a.get(key),b.get(key)
        if x==y:
            continue
        changes.append({"entity_id":key[0],"fact_id":key[1],
                        "before_state":x[0] if x else "UNRESOLVED",
                        "after_state":y[0] if y else "UNRESOLVED",
                        "before_precedence":x[1] if x else None,
                        "after_precedence":y[1] if y else None,
                        "before_asserted":x is not None,"after_asserted":y is not None})
    return {"before_commit":old["commit"],"after_commit":new["commit"],
            "canon":canon,"authority":"discovery_only","changes":changes,
            "interpretation":"projection changes only; not disclosure dates or fictional chronology"}
