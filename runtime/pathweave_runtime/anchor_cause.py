"""Conservative source-index diagnostics for unindexed historical locators.

A diagnosis explains why the existing exact lookup failed; it cannot
establish that the intended historical citation is correct.
"""
from collections import Counter
import re

from .structured_discovery import LOCATOR


def _cause(db, raw, package, number):
    match = LOCATOR.search(raw)
    if match is None:
        return "locator_parse_mismatch"
    parsed_package, path, parsed_number = match.groups()
    if package != parsed_package or number != int(parsed_number):
        return "stored_locator_mismatch"

    row = db.execute(
        "SELECT package_id,hash_verified,classification FROM source WHERE path=?",
        (path,),
    ).fetchone()
    if row is None:
        found = db.execute("SELECT 1 FROM source WHERE package_id=? LIMIT 1",
                           (package,)).fetchone()
        return "path_not_indexed" if found else "package_not_indexed"
    source_package, verified, classification = row
    if source_package != package:
        return "path_package_mismatch"
    if verified != 1:
        return "source_not_hash_verified"
    found = db.execute(
        "SELECT 1 FROM record WHERE path=? AND message_number=? LIMIT 1",
        (path,number),
    ).fetchone()
    if not found:
        return "message_not_indexed"
    return "lookup_inconsistency_requires_review"


def anchor_cause_report(db, expected_commit, canon="ASCENDANT"):
    if canon not in ("ASCENDANT","ROOT"):
        raise ValueError("unsupported canon")
    db.execute("PRAGMA query_only=ON")
    metadata = dict(db.execute("SELECT key,value FROM metadata"))
    if metadata.get("commit") != expected_commit or metadata.get("schema") != "1":
        raise ValueError("unverified discovery revision")
    counts = Counter()
    count = 0
    for raw, package, number in db.execute("""
        SELECT s.raw,s.package_id,s.message_number
        FROM discovery_event_span s
        JOIN discovery_event e ON e.event_id=s.event_id
        WHERE e.canon_scope=? AND s.resolution='locator_not_indexed'
        ORDER BY e.event_id,s.endpoint
    """, ("ASCENDANT_or_prefork" if canon == "ASCENDANT" else "ROOT_only",)):
        counts[_cause(db,raw,package,number)] += 1
        count += 1
    return {"schema":"pathweave-anchor-cause/v1",
            "authority":"diagnostic_only","commit":expected_commit,
            "canon":canon,"target_reason":"locator_not_indexed",
            "total":count,
            "causes":[{"cause":k,"count":v} for k,v in
                      sorted(counts.items(),key=lambda item:(-item[1],item[0]))],
            "interpretation":"Lookup diagnostics only; not proof of bad historical evidence."}
