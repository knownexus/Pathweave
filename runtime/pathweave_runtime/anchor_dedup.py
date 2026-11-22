"""Revision-bound deduplication of unmatched historical citations.

Aggregates alone are safe for CI. Raw IDs/paths are never returned here;
no registry or transcript source is modified.
"""
from collections import Counter
from .anchor_cause import _cause


def anchor_dedup_report(db, expected_commit, canon="ASCENDANT"):
    if canon not in ("ASCENDANT", "ROOT"):
        raise ValueError("unsupported canon")
    db.execute("PRAGMA query_only=ON")
    metadata = dict(db.execute("SELECT key,value FROM metadata"))
    if metadata.get("commit") != expected_commit or metadata.get("schema") != "1":
        raise ValueError("unverified discovery revision")
    scope = "ASCENDANT_or_prefork" if canon == "ASCENDANT" else "ROOT_only"
    missing_packages = Counter()
    missing_messages = Counter()
    remaining = Counter()
    for raw, package, message in db.execute("""
        SELECT s.raw,s.package_id,s.message_number
        FROM discovery_event_span s
        JOIN discovery_event e ON e.event_id=s.event_id
        WHERE e.canon_scope=? AND s.resolution='locator_not_indexed'
        ORDER BY e.event_id,s.endpoint
    """, (scope,)):
        cause = _cause(db, raw, package, message)
        if cause == "package_not_indexed":
            if not package:
                raise ValueError("missing package identifier in diagnosed locator")
            missing_packages[package] += 1
        elif cause == "message_not_indexed":
            # The indexed locator must have a unique cited shard path;
            # preserve that distinction rather than deduplicating on number alone.
            from .structured_discovery import LOCATOR
            match = LOCATOR.search(raw)
            if not match:
                raise ValueError("missing message locator after diagnosis")
            parsed_package, path, parsed_message = match.groups()
            if parsed_package != package or int(parsed_message) != message:
                raise ValueError("stored locator differs from indexed reference")
            missing_messages[(package, path, message)] += 1
        else:
            remaining[cause] += 1
    package_refs = sum(missing_packages.values())
    message_refs = sum(missing_messages.values())
    distinct_packages = len(missing_packages)
    distinct_messages = len(missing_messages)
    return {
        "schema": "pathweave-anchor-dedup/v1",
        "authority": "diagnostic_only",
        "commit": expected_commit,
        "canon": canon,
        "total": package_refs + message_refs + sum(remaining.values()),
        "missing_packages": {
            "references": package_refs,
            "distinct_ids": distinct_packages,
            "duplicate_references": package_refs - distinct_packages,
            "largest_group": max(missing_packages.values(), default=0),
        },
        "missing_messages": {
            "references": message_refs,
            "distinct_keys": distinct_messages,
            "duplicate_references": message_refs - distinct_messages,
            "largest_group": max(missing_messages.values(), default=0),
        },
        "other_causes": [
            {"cause": cause, "count": count}
            for cause, count in sorted(remaining.items())
        ],
        "interpretation": (
            "Deduplicated locator keys, not verified repairs or completeness. "
            "No package IDs, transcript paths, message IDs or source text emitted."
        ),
    }
