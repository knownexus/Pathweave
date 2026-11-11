#!/usr/bin/env python3
"""Validate the 26 risk-labelled non-authoritative reconciliation review cases.

A review label is a triage decision only; it never endorses a story fact,
disclosure, mechanical value, PENDING status, or a canon cutover.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

from validate_nonappend_delta_preview import ROOT, NonappendPreviewError, validate

BASE = "control/migrations/2026-11-10-canon-sharding/nonappend_delta_preview"
QUEUE_PATH = f"{BASE}/semantic_review_queue.json"
QUEUE_SHA = "f4aa6c0e61916529a04908351c05958107965c67"
EXPECTED_COUNTS = {"current_state": 7, "phill_stats": 5, "live_ledger": 14}
CATEGORIES = {
    "current_state": {
        "checkpoint_pointer", "scene_endpoint", "scene_history", "resume_instruction",
        "scene_participants", "scene_status", "exact_endpoint",
    },
    "phill_stats": {
        "racial_skill_index", "transcendence_cost_disclosure", "racial_skill_table",
        "racial_skill_provenance", "divine_skill_definition",
    },
    "live_ledger": {
        "rotation_receipt", "checkpoint_pointer", "sync_status", "archive_pointer",
        "merged_records_rotation", "ledger_merge_entry", "checkpoint_status",
        "sync_record_label", "sync_target_summary", "new_index_entries",
        "merged_index_compaction", "partial_sync_record", "relationship_index_entry",
        "latest_partial_sync",
    },
}


class ReviewQueueError(ValueError):
    pass


def _sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def audit(root: Path = ROOT) -> dict:
    root = root.resolve()
    try:
        validated = validate(root)
        raw = (root / QUEUE_PATH).read_bytes()
        if _sha(raw) != QUEUE_SHA:
            raise ReviewQueueError("semantic queue blob does not match pinned SHA")
        queue = json.loads(raw.decode("utf-8"))
        if (
            queue.get("schema") != 1
            or queue.get("kind") != "NON_AUTHORITY_SEMANTIC_REVIEW_QUEUE"
            or queue.get("authority_mode") != "preview_only"
            or queue.get("observed_main_sha") != validated["observed_main_sha"]
            or queue.get("source") != "nonappend_delta_preview/manifest.json"
            or queue.get("review_status") != "ALL_OPEN"
            or not isinstance(queue.get("disclaimer"), str)
            or len(queue["disclaimer"]) < 60
        ):
            raise ReviewQueueError("unsafe or incomplete triage metadata")

        cases = queue.get("items")
        expected = validated["_routes"]
        if not isinstance(cases, list) or len(cases) != len(expected) or len(cases) != 26:
            raise ReviewQueueError("missing/extra source-hunk review")
        actual_counts = {key: 0 for key in EXPECTED_COUNTS}
        seen_categories = {key: set() for key in EXPECTED_COUNTS}
        for case, route in zip(cases, expected):
            sid = route["source_id"]
            if (
                not isinstance(case, dict)
                or case.get("hunk_id") != route["id"]
                or case.get("source_id") != sid
                or any(case.get(coord) != route[coord] for coord in (
                    "old_start_char", "old_end_char", "new_start_char", "new_end_char"
                ))
                or case.get("category") not in CATEGORIES[sid]
                or case.get("priority") not in {"P1", "P2"}
                or not isinstance(case.get("review_question"), str)
                or len(case["review_question"]) < 30
                or case.get("review_status") != "OPEN_NOT_SEMANTICALLY_RECONCILED"
                or case.get("authority_mode") != "preview_only"
                or case.get("requires_higher_authority_check") is not True
                or case.get("can_activate_without_review") is not False
            ):
                raise ReviewQueueError(f"unsafe or misrouted review case {route['id']}")
            actual_counts[sid] += 1
            if case["category"] in seen_categories[sid]:
                raise ReviewQueueError(f"duplicate review category in {sid}")
            seen_categories[sid].add(case["category"])
        if actual_counts != EXPECTED_COUNTS or seen_categories != CATEGORIES:
            raise ReviewQueueError("incomplete risk-topic coverage")
        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "cutover_status": "BLOCKED",
            "observed_main_sha": validated["observed_main_sha"],
            "review_cases": len(cases),
            "open_cases": len(cases),
            "by_domain": actual_counts,
        }
    except ReviewQueueError:
        raise
    except (OSError, TypeError, KeyError, ValueError, NonappendPreviewError) as exc:
        raise ReviewQueueError(f"invalid review queue: {exc}") from exc


if __name__ == "__main__":
    try:
        print(json.dumps(audit(), indent=2))
    except ReviewQueueError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
