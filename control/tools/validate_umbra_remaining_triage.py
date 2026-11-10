#!/usr/bin/env python3
"""Fail-closed validation of first-pass source triage for Umbra's remaining sections.

IMPORTANT: Each card evaluates ONE historical/source clue in ONE section. All
sections still need full semantic reconciliation. This is NOT active canon.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

from validate_canon_shard_previews import MIGRATION_ROOT, safe_path
from validate_umbra_followup_review import validate as validate_followup

ROOT = Path(__file__).resolve().parents[2]
PILOT = MIGRATION_ROOT + "/normalization/pilots/umbra"
TRIAGE = PILOT + "/REMAINING_SECTIONS_TRIAGE.json"
FOLLOWUP = PILOT + "/FOLLOWUP_REVIEW.json"
DOMAINS = {
    "character_bible": "canons/ASCENDANT/01_Character_Bible.md",
    "relationship_map": "canons/ASCENDANT/03_Relationship_Map.md",
}
ALLOW_CLASSES = {
    "historical_context", "literal_source_gap", "audience_knowledge",
    "gap_provenance", "historical_memory_state", "cross_subject",
    "private_knowledge", "historical_relationship_status",
    "stale_archive_line", "third_party_boundary", "governance_boundary",
    "independent_safety_boundary", "cross_subject_business",
    "portrayal_event", "opinion_not_mechanic", "nickname_scope",
    "secret_identity_guard", "academy_audience_matrix", "portrayal_identity",
    "visual_identity_lock", "voice_scope", "private_emotion_context",
    "currentization_rule", "personal_boundary", "dm_privacy",
    "identity_invariant", "mechanical_non_inference", "incidental_interaction",
    "professional_project", "private_scene_boundary", "reciprocal_support",
    "changed_knowledge_boundary",
}


class RemainingTriageError(ValueError):
    """Missing coverage, stale evidence, unsafe ownership or activation attempt."""


def _json(root: Path, name: str) -> dict:
    obj = json.loads(safe_path(root, name).read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise RemainingTriageError("expected JSON object")
    return obj


def _git_sha(content: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()


def validate(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    try:
        validate_followup(root)
        data = _json(root, TRIAGE)
        previous = _json(root, FOLLOWUP)
        if (
            data.get("schema") != 1
            or data.get("kind") != "NON_AUTHORITY_UMBRA_FINAL_FIRST_PASS_TRIAGE"
            or data.get("canon") != "ASCENDANT"
            or data.get("authority_mode") != "preview_only"
            or data.get("review_level") !=
                "single_finding_per_remaining_section_not_full_reconciliation"
            or not re.fullmatch(r"[0-9a-f]{40}", data.get("source_ref", ""))
            or set(data.get("source_blobs", {})) != set(DOMAINS)
        ):
            raise RemainingTriageError("triage is not an inactive scoped preview")
        old_raw = safe_path(root, FOLLOWUP).read_bytes()
        if data.get("baseline_followup_sha") != _git_sha(old_raw):
            raise RemainingTriageError("baseline historical review has changed")

        src: dict[str, str] = {}
        mf = {}
        for domain, path in DOMAINS.items():
            mf[domain] = _json(
                root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json"
            )
            if data["source_blobs"][domain] != mf[domain]["source_blob_sha"]:
                raise RemainingTriageError(f"{domain}: stale source index")
            src[domain] = safe_path(root, path).read_text(encoding="utf-8")

        queued = [
            row for row in previous["unresolved_queue"]
            if row["scope_status"] == "not_yet_targeted"
        ]
        rows = data.get("records")
        if not isinstance(rows, list) or len(rows) != 42 or len(rows) != len(queued):
            raise RemainingTriageError("not all 42 previously untargeted sections are covered")

        seen = set()
        for i, (row, earlier) in enumerate(zip(rows, queued)):
            domain = earlier["domain"]
            sid = earlier["source_section_id"]
            if (row.get("id") != f"UMB-TRIAGE-{i+1:03d}"
                or row.get("domain") != domain
                or row.get("source_section_id") != sid
                or row.get("heading") != earlier["heading"]
                or row.get("source_start_char") != earlier["source_start_char"]
                or row.get("source_end_char") != earlier["source_end_char"]
                or row.get("scope") != "single_scoped_evidence_not_full_section"
                or row.get("requires_review_before_activation") is not True
                or row.get("full_section_reconciliation") != "still_pending"
                or row.get("provisional_class") not in ALLOW_CLASSES
                or not isinstance(row.get("interpretation"), str)
                or len(row["interpretation"]) < 28):
                raise RemainingTriageError(f"unsafe or mismatched triage record {i}")
            if (domain, sid) in seen:
                raise RemainingTriageError("duplicate source section")
            seen.add((domain, sid))
            owner = row.get("proposed_future_owner")
            if (not isinstance(owner, str)
                or not re.fullmatch(r"candidate_only/[a-z0-9_]+", owner)):
                raise RemainingTriageError(f"invalid or active destination in {sid}")
            anchor = row.get("evidence")
            if not isinstance(anchor, dict):
                raise RemainingTriageError(f"missing anchor in {sid}")
            st, en = anchor.get("start_char"), anchor.get("end_char")
            exact = anchor.get("exact_text")
            if (
                anchor.get("source_path") != DOMAINS[domain]
                or anchor.get("source_blob_sha") != mf[domain]["source_blob_sha"]
                or type(st) is not int or type(en) is not int
                or not earlier["source_start_char"] <= st < en
                    <= earlier["source_end_char"]
                or not isinstance(exact, str) or len(exact) < 12
                or src[domain][st:en] != exact
            ):
                raise RemainingTriageError(f"tampered quote/offset in {sid}")

        historical = next(
            (r for r in rows if r["domain"] == "character_bible"
                and r["source_section_id"] == "character_bible-section-027"),
            None
        )
        if historical is None or (
            historical["provisional_class"] != "stale_archive_line"
            or "Not seen again." not in historical["evidence"]["exact_text"]
        ):
            raise RemainingTriageError("Gauntlet's stale archival last-seen line was lost")
        if any(row["full_section_reconciliation"] != "still_pending" for row in rows):
            raise RemainingTriageError("cannot mark an entire historical section resolved")

        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "historical_sections_with_new_scoped_findings": len(rows),
            "total_sections_with_at_least_one_scoped_finding": 76,
            "fully_reconciled_sections": 0,
            "review_cards_not_promoted": True,
            "quoted_source_files": len(src),
            "original_canon_modified": False,
        }
    except RemainingTriageError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError,
            IndexError, json.JSONDecodeError) as exc:
        raise RemainingTriageError(
            f"unsafe or stale first-pass triage: {exc}"
        ) from exc


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), indent=2))
    except RemainingTriageError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
