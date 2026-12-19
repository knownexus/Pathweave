"""Bounded owner-facing profile navigation over the current indexed revision.

Dedicated sheets are mirrors; matching filenames are discovery routes,
not independent confirmation of identity, portrayal or current status.
"""
from __future__ import annotations

import json
import re

from .structured_discovery import _metadata, entities


def profile(db,entity_id,canon=None,scope=None,limit=50):
    meta,canon=_metadata(db,canon)
    if not 1<=limit<=100:
        raise ValueError("invalid profile section limit")
    rows=entities(db,canon,name=entity_id,scope=scope,limit=100)["results"]
    identity=next((r for r in rows if r["entity_id"]==entity_id),None)
    if identity is None:
        raise ValueError("unknown profile identity")

    # Resolve only the maintained canonical-name filename convention.
    # Never select cover files, similarly-named characters or another canon.
    stem=identity["name"].replace(" ","_")
    documents=[]
    if re.fullmatch(r"[A-Za-z0-9_]+",stem):
        filename=stem+"_Character_Sheet.md"
        sources=[dict(r) for r in db.execute("""SELECT path,blob,authority
          FROM source WHERE canon=? AND kind='reference'
          AND (substr(path,-length(?))=? OR substr(path,-length(?))=?)
          ORDER BY path""",(canon,"/character_sheets/current/"+filename,
            "/character_sheets/current/"+filename,"/character_sheets/"+filename,
            "/character_sheets/"+filename))]
        current=[s for s in sources if s["path"].endswith("/character_sheets/current/"+filename)]
        legacy=[s for s in sources if s["path"].endswith("/character_sheets/"+filename)]
        if len(current)==1:
            documents.append({**current[0],"role":"current_mirror"})
        if len(legacy)==1:
            documents.append({**legacy[0],"role":"historical_mirror" if not current else "superseded_mirror"})
    # Named authoritative stat sheets are explicit routes, not parsed values.
    stat_name={"PHILL":"02_Phill_Stat_Sheet.md","MIRA":"02b_Mira_Stat_Sheet.md"}.get(entity_id)
    if stat_name:
        suffix="/"+stat_name
        stats=[dict(r) for r in db.execute("""SELECT path,blob,authority FROM source
                 WHERE canon=? AND kind='canon' AND substr(path,-length(?))=?""",
                 (canon,suffix,suffix))]
        if len(stats)==1:
            documents.insert(0,{**stats[0],"role":"stat_sheet"})

    for doc in documents:
        doc["section_count"]=db.execute("SELECT count(*) FROM record WHERE path=?",(doc["path"],)).fetchone()[0]
        # Legacy duplicate is a labelled route only, never a competing
        # source of present-status excerpts. User can still inspect history
        # via full-text search with that source's provenance.
        doc["sections"]=[]
        if doc["role"]!="superseded_mirror":
            doc["sections"]=[dict(r) for r in db.execute("""SELECT r.path,r.locator,r.title,
                   r.line_start,r.line_end,s.blob,s.authority,s.classification
                   FROM record r JOIN source s ON s.path=r.path WHERE r.path=?
                   ORDER BY r.byte_start LIMIT ?""",(doc["path"],limit))]
        doc["sections_truncated"]=len(doc["sections"])<doc["section_count"]
    counts={
      "relationship_pairs":db.execute("""SELECT count(*) FROM discovery_relationship
         WHERE canon=? AND (left_id=? OR right_id=?)""",(canon,entity_id,entity_id)).fetchone()[0],
      "knowledge_assertions":db.execute("SELECT count(*) FROM discovery_knowledge_effective WHERE canon=? AND entity_id=?",(canon,entity_id)).fetchone()[0],
      "historical_assertions":db.execute("SELECT count(*) FROM temporal_assertion WHERE commit_sha=? AND canon=? AND subject=?",(meta["commit"],canon,entity_id)).fetchone()[0],
      "knowledge_transitions":db.execute("SELECT count(*) FROM knowledge_transition WHERE commit_sha=? AND canon=? AND holder_id=?",(meta["commit"],canon,entity_id)).fetchone()[0],
      "indexed_events":db.execute("""SELECT count(DISTINCT e.event_id) FROM discovery_event e
         JOIN discovery_event_who w ON w.event_id=e.event_id WHERE e.canon_scope=?
         AND w.entity_id=?""",({"ASCENDANT":"ASCENDANT_or_prefork","ROOT":"ROOT_only"}.get(canon),entity_id)).fetchone()[0],
    }
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only",
            "identity":identity,"documents":documents,"counts":counts,
            "interpretation":"Indexed profile routes and counts, not an authoritative merged biography. Stat sheets retain priority; current mirrors and relationship candidates require authority/PENDING review. Counts measure indexed coverage, not all history."}
