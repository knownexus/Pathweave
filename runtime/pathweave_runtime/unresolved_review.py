"""Bounded, read-only review queues from a pinned discovery index.

Aggregates reveal reason distributions. Item locators are opt-in and are
diagnostic references, not evidence of a new narrative claim.
"""
from .coverage_audit import coverage_report


def unresolved_review(db, expected_commit, *, canon="ASCENDANT", include_items=False, limit=20,
                      participant_reason=None, anchor_reason=None, offset=0):
    if canon not in ("ASCENDANT", "ROOT"):
        raise ValueError("unsupported review canon")
    if type(include_items) is not bool or type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("invalid review options")
    if type(offset) is not int or not 0 <= offset <= 100000:
        raise ValueError("invalid review offset")
    for reason in (participant_reason, anchor_reason):
        if reason is not None and (type(reason) is not str or not reason or len(reason) > 128):
            raise ValueError("invalid review reason")
    baseline = coverage_report(db, expected_commit)
    if canon not in baseline["canons"]:
        raise ValueError("canon not indexed")
    scope = "ASCENDANT_or_prefork" if canon == "ASCENDANT" else "ROOT_only"

    participants = [dict(r) for r in db.execute("""
        SELECT w.resolution AS reason, count(*) AS count
        FROM discovery_event_who w
        JOIN discovery_event e ON e.event_id=w.event_id
        WHERE e.canon_scope=? AND w.entity_id IS NULL
        GROUP BY w.resolution ORDER BY count(*) DESC,w.resolution""", (scope,))]
    anchors = [dict(r) for r in db.execute("""
        SELECT resolution AS reason,count(*) AS count
        FROM temporal_anchor WHERE canon=? AND resolution!=?
        GROUP BY resolution ORDER BY count(*) DESC,resolution""",
        (canon,"indexed_message_locator"))]
    counts = baseline["canons"][canon]
    if sum(r["count"] for r in participants) != counts["unresolved_event_people"]:
        raise ValueError("participant review counts do not reconcile")
    if sum(r["count"] for r in anchors) != counts["unresolved_event_anchors"]:
        raise ValueError("anchor review counts do not reconcile")
    out = {"schema":"pathweave-unresolved-review/v1",
           "commit":expected_commit,"canon":canon,"authority":"diagnostic_only",
           "participant_total":counts["unresolved_event_people"],
           "anchor_total":counts["unresolved_event_anchors"],
           "participant_reasons":participants,"anchor_reasons":anchors,
           "interpretation":"Unresolved routing, not proven source errors or missing canon."}
    for selected, grouped in ((participant_reason, participants), (anchor_reason, anchors)):
        if selected is not None and selected not in {r["reason"] for r in grouped}:
            raise ValueError("review reason absent from pinned index")
    if include_items:
        out["item_selection"] = {
            "participant_reason": participant_reason,
            "anchor_reason": anchor_reason,
            "offset": offset,
            "limit": limit,
        }
        out["participant_items"] = [dict(row) for row in db.execute("""
            SELECT e.event_id,e.index_path,e.index_line_start,
                   w.ordinal,w.resolution AS reason
            FROM discovery_event_who w
            JOIN discovery_event e ON e.event_id=w.event_id
            WHERE e.canon_scope=? AND w.entity_id IS NULL
              AND (? IS NULL OR w.resolution=?)
            ORDER BY e.event_id,w.ordinal LIMIT ? OFFSET ?""",
            (scope,participant_reason,participant_reason,limit,offset))]
        out["anchor_items"] = [dict(row) for row in db.execute("""
            SELECT node_id AS event_id,endpoint,resolution AS reason,
                   source_path,line_start,source_blob
            FROM temporal_anchor
            WHERE canon=? AND resolution!=?
              AND (? IS NULL OR resolution=?)
            ORDER BY node_id,endpoint LIMIT ? OFFSET ?""",
            (canon,"indexed_message_locator",anchor_reason,anchor_reason,limit,offset))]
    return out
