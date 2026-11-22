"""Read-only coverage diagnostics for a pinned discovery projection.

Counts describe indexed material, not completeness of fictional canon.
No automatic assertions, timeline edges, knowledge grants or canon edits.
"""
import json


def coverage_report(db, expected_commit):
    db.execute("PRAGMA query_only=ON")
    meta = dict(db.execute("SELECT key,value FROM metadata"))
    if meta.get("commit") != expected_commit:
        raise ValueError("coverage report revision mismatch")
    if meta.get("schema") != "1":
        raise ValueError("unsupported discovery schema")
    canons = json.loads(meta["canons"])
    if not isinstance(canons, list) or not canons or any(
            not isinstance(c, str) for c in canons):
        raise ValueError("invalid indexed canons")

    def count(table, where="", parameters=()):
        return db.execute("SELECT count(*) FROM "+table+
                          (" WHERE "+where if where else ""), parameters).fetchone()[0]

    result = {"schema": "pathweave-coverage/v1", "commit": expected_commit,
              "authority": "diagnostic_only",
              "indexed_sources": count("source"),
              "indexed_records": count("record"),
              "exact_transcript_sources": count(
                  "source", "kind=? AND classification=? AND hash_verified=1",
                  ("transcript", "exact")),
              "shard_only_sources": count("source", "coverage=?", ("shard_only",)),
              "canons": {}}

    for canon in sorted(canons):
        events = count("temporal_node", "canon=? AND kind IN ('fight','experiment')",
                       (canon,))
        anchors = count("temporal_anchor", "canon=? AND resolution=?",
                        (canon, "indexed_message_locator"))
        unresolved_anchors = count("temporal_anchor",
                                   "canon=? AND resolution!=?",
                                   (canon, "indexed_message_locator"))
        unresolved_people = db.execute("""
            SELECT count(*) FROM discovery_event_who w
            JOIN discovery_event e ON e.event_id=w.event_id
            WHERE e.canon_scope=? AND w.resolution!=?""",
            ("ASCENDANT_or_prefork" if canon == "ASCENDANT" else "ROOT_only",
             "resolved")).fetchone()[0] if canon in ("ASCENDANT", "ROOT") else None
        result["canons"][canon] = {
            "entities": count("discovery_entity", "canon=?", (canon,)),
            "relationship_bundles": count("discovery_relationship", "canon=?", (canon,)),
            "knowledge_assertions": count("discovery_knowledge_assertion", "canon=?", (canon,)),
            "effective_knowledge": count("discovery_knowledge_effective", "canon=?", (canon,)),
            "structured_events": events,
            "reviewed_temporal_nodes": count("temporal_node",
                                           "canon=? AND kind='milestone'", (canon,)),
            "resolved_event_anchors": anchors,
            "unresolved_event_anchors": unresolved_anchors,
            "unresolved_event_people": unresolved_people,
            "reviewed_knowledge_transitions": count(
                "knowledge_transition", "canon=?", (canon,)),
        }

    result["interpretation"] = (
        "Indexed counts and unresolved routes only. No total number of narrative "
        "facts, absent events, undocumented relationships or character knowledge "
        "can be inferred from this report."
    )
    return result
