"""Opt-in bounded private operator review of distinct unmatched locator keys.

This is a locator inventory, not a source repair or a new canon assertion.
"""
from collections import defaultdict
from .anchor_cause import _cause
from .structured_discovery import LOCATOR


def anchor_review_groups(db, expected_commit, *, canon="ASCENDANT",
                         kind="package", limit=10, offset=0):
    if canon not in ("ASCENDANT", "ROOT") or kind not in ("package", "message"):
        raise ValueError("unsupported review selection")
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("invalid review limit")
    if type(offset) is not int or not 0 <= offset <= 100000:
        raise ValueError("invalid review offset")
    db.execute("PRAGMA query_only=ON")
    meta = dict(db.execute("SELECT key,value FROM metadata"))
    if meta.get("commit") != expected_commit or meta.get("schema") != "1":
        raise ValueError("review revision mismatch")
    groups = defaultdict(list)
    rows = db.execute("""
        SELECT e.event_id,e.index_path,e.index_line_start,
               s.endpoint,s.raw,s.package_id,s.message_number
        FROM discovery_event_span s
        JOIN discovery_event e ON e.event_id=s.event_id
        WHERE e.canon_scope=? AND s.resolution='locator_not_indexed'
        ORDER BY e.event_id,s.endpoint
    """, ("ASCENDANT_or_prefork" if canon == "ASCENDANT" else "ROOT_only",))
    target_cause = "package_not_indexed" if kind == "package" else "message_not_indexed"
    for event, index_path, line, endpoint, raw, package, number in rows:
        if _cause(db, raw, package, number) != target_cause:
            continue
        match = LOCATOR.search(raw)
        if match is None:
            raise ValueError("unparseable diagnosed locator")
        cited_package, path, cited_number = match.groups()
        if cited_package != package or int(cited_number) != number:
            raise ValueError("stored citation mismatch")
        key = (package,) if kind == "package" else (package,path,number)
        groups[key].append({"event_id":event, "index_path":index_path,
                            "index_line":line,"endpoint":endpoint})
    ordered = sorted(groups, key=lambda key:(-len(groups[key]),key))
    result = []
    for key in ordered[offset:offset+limit]:
        refs=groups[key]
        result.append({"package_id":key[0], "references":len(refs),
                       **({"shard_path":key[1],"message_number":key[2]} if kind=="message" else {}),
                       "sample_references":refs[:5],
                       "more_references":max(0,len(refs)-5)})
    return {"schema":"pathweave-anchor-review/v1",
            "authority":"diagnostic_only","private_identifiers":True,
            "commit":expected_commit,"canon":canon,"kind":kind,
            "distinct_keys":len(groups),"total_references":sum(map(len,groups.values())),
            "offset":offset,"limit":limit,"groups":result,
            "interpretation":"Cited locator keys only. No historical correction or canon promotion."}
