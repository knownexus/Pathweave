#!/usr/bin/env python3
"""Phase 4g: evidence/provenance and lexical-relevance audit of 20 RP queries.

This is an engineering REPLAY of pinned connected-GitHub receipts, not an RP
answer engine or current-source verifier. The receipt's eight small reads were
observed at a historical main SHA. No private knowledge, consent, participant
scope, semantic correctness, or transcript disclosure is inferred.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from evaluate_continuity_query_fixtures import (
    OBSERVED_MAIN, ContinuityFixtureError,
    _load_cases, evaluate as route_evaluate,
)
from route_canon_heading_locator import ROOT, SOURCE_ORDER, _blob_sha, _path, _source_texts

BASE = "control/migrations/2026-11-10-canon-sharding/retrieval_quality_preview"
RECEIPT_PATH = BASE + "/pinned_github_read_receipt.json"
RECEIPT_BLOB_SHA = "de5558eb9d927a20956bc6e8c926bb5095271bb9"
BASE_CANON = "canons/ASCENDANT/"
REFERENCE = BASE_CANON + "reference/"
TRANSCRIPTS = BASE_CANON + "transcripts/"
BIB = BASE_CANON + "01_Character_Bible.md"
STATS = BASE_CANON + "02_Phill_Stat_Sheet.md"
MIRA_STATS = BASE_CANON + "02b_Mira_Stat_Sheet.md"
REL = BASE_CANON + "03_Relationship_Map.md"
MECH = BASE_CANON + "07_Rules_and_System_Mechanics.md"
MECH_REF = BASE_CANON + "07b_Mechanics_Reference.md"
KNOWLEDGE = BASE_CANON + "07a_Communication_and_Knowledge_Invariants.md"
STATE = BASE_CANON + "00_CURRENT_STATE.md"
LEDGER = BASE_CANON + "11_LIVE_SESSION_LEDGER.md"
RETCON = BASE_CANON + "08_Retcons_and_Corrections.md"
INDEX = BASE_CANON + "12_TRANSCRIPT_INDEX.md"
PROVENANCE = REFERENCE + "00_REVERSE_PROVENANCE_MAP.md"
CALLBACKS = REFERENCE + "transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md"
BOUNDARIES = REFERENCE + "00_CALLBACK_KNOWLEDGE_BOUNDARIES.md"
PACKAGES = TRANSCRIPTS + "packages.yaml"
BAKING_REFERENCE = REFERENCE + "Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md"
BAKING_MANIFEST = TRANSCRIPTS + "sessions/2026-10-18/TX-ASC-20261018-004/manifest.yaml"
BAKING_SHARD = TRANSCRIPTS + "sessions/2026-10-18/TX-ASC-20261018-004/shard-001_messages-0001-0041.md"

CHECK_FILES = {
    "canonical_authority": (
        "control/branch_registry.yaml",
        "control/00b_Project_Instructions_and_Session_Rules.md",
        "control/00f_Transcript_Tail_Monitor.md",
    ),
    "current_state": (STATE,),
    "pending_ledger": (LEDGER,),
    "stat_priority": (STATS, MIRA_STATS),
    "knowledge_boundaries": (KNOWLEDGE, BOUNDARIES, BIB, REL),
    "relationship_boundary": (REL,),
    "equipment_and_mechanics": (MECH, MECH_REF, STATS),
    "existing_provenance": (PROVENANCE, CALLBACKS),
    "exact_transcript": (INDEX, PACKAGES),
    "live_source_search": (
        STATE, LEDGER, BIB, STATS, REL, MECH_REF,
        BASE_CANON + "10_World_Glossary.md",
    ),
    "retcon_review": (RETCON,),
}
SHA40 = re.compile(r"^[0-9a-f]{40}$")
MISMATCH_CASE = "mira_baking_section"
SOURCE_WINDOW_BYTES = 7407
MODEL_FULL_SOURCE_BYTES = 722961
FIXTURE_COUNT = 20


class QualityAuditError(ValueError):
    pass


def _receipt(root: Path) -> dict:
    raw = _path(root, RECEIPT_PATH).read_bytes()
    if _blob_sha(raw) != RECEIPT_BLOB_SHA:
        raise QualityAuditError("evidence receipt differs from observed GitHub snapshot")
    data = json.loads(raw.decode("utf-8"))
    if (
        data.get("schema") != 1
        or data.get("kind") != "PINNED_RETRIEVAL_EVIDENCE_RECEIPT_PREVIEW"
        or data.get("authority_mode") != "preview_only"
        or data.get("observed_main_sha") != OBSERVED_MAIN
        or data.get("cutover_status") != "BLOCKED"
        or data.get("confirmed_wrong_subject_case") != MISMATCH_CASE
        or data.get("preferred_fallback_for_wrong_subject") != BAKING_REFERENCE
        or data.get("required_evidence_for_fallback")
        != [BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD]
        or len(data.get("limitations", [])) < 4
    ):
        raise QualityAuditError("unsafe or incomplete pinned evidence metadata")
    entries = data.get("policy_files")
    if not isinstance(entries, list):
        raise QualityAuditError("missing policy receipt")
    policies = {}
    for row in entries:
        if not isinstance(row, dict):
            raise QualityAuditError("bad policy receipt entry")
        path, sha, size = (
            row.get("path"), row.get("blob_sha"), row.get("source_blob_bytes")
        )
        if (
            not isinstance(path, str)
            or (not path.startswith(BASE_CANON) and not path.startswith("control/"))
            or ".." in Path(path).parts
            or path in policies or not isinstance(sha, str)
            or not SHA40.fullmatch(sha)
            or type(size) is not int or size <= 0
        ):
            raise QualityAuditError("duplicate/unsafe policy path, SHA or size")
        policies[path] = row
    all_required = set().union(*map(set, CHECK_FILES.values())) | {
        BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD,
    }
    if set(policies) != all_required:
        raise QualityAuditError("missing/extra pinned policy or transcript source")
    if len(policies) != 22:
        raise QualityAuditError("pinned source directory coverage changed")
    return {"data": data, "policies": policies}


def audit(
    root: Path = ROOT, independently_verified_main_sha: str | None = None,
) -> dict:
    # Do not touch historical routes if freshness was not checked elsewhere.
    if independently_verified_main_sha != OBSERVED_MAIN:
        return {
            "status": "BLOCKED_STALE_OR_UNVERIFIED_MAIN",
            "actionable_routes": False,
            "authority_mode": "preview_only",
            "case_count": FIXTURE_COUNT,
            "source_reads": 0,
            "case_answers": 0,
            "required_next_action": "check_live_main_and_rebuild_replay_receipts",
        }

    root = root.resolve()
    cases = _load_cases(root)
    prior = route_evaluate(root, independently_verified_main_sha)
    if prior["status"] != "PASS" or len(prior["cases"]) != FIXTURE_COUNT:
        raise QualityAuditError("Phase 4c source-finding fixture failed")
    receipt = _receipt(root)
    policy = receipt["policies"]
    texts = _source_texts(root)
    tracked_paths = {info[0]: (domain, info[1], info[2])
                     for domain, info in texts.items()}
    for path, (domain, content, sha) in tracked_paths.items():
        if path not in policy or policy[path]["blob_sha"] != sha:
            raise QualityAuditError(f"{domain}: policy source/tree blob changed")
        if len(content.encode("utf-8")) != policy[path]["source_blob_bytes"]:
            raise QualityAuditError(f"{domain}: policy source size changed")

    observed_windows = receipt["data"].get("source_windows")
    if not isinstance(observed_windows, list) or len(observed_windows) != 8:
        raise QualityAuditError("expected eight independently observed source windows")
    matched = {
        entry["id"]: entry for entry in prior["cases"]
        if entry["disposition"] == "SOURCE_REVIEW_REQUIRED"
    }
    if len(matched) != 8:
        raise QualityAuditError("Phase 4c unique source count drifted")
    seen = set()
    actual_window_bytes = 0
    verified_paths = set()
    semantic_rejected = set()
    for entry in observed_windows:
        if not isinstance(entry, dict):
            raise QualityAuditError("malformed source window")
        cid = entry.get("case_id")
        if cid not in matched or cid in seen:
            raise QualityAuditError("window claim without unique candidate")
        seen.add(cid)
        route = matched[cid]["source_route"]
        path, start, end = entry.get("path"), entry.get("start"), entry.get("end")
        if (
            route["path"] != path or route["pinned_ref"] != OBSERVED_MAIN
            or route["line_start"] != start or route["line_end"] != end
            or route["blob_sha"] != entry.get("blob_sha")
            or type(start) is not int or type(end) is not int
            or start < 1 or end < start or end - start >= 12
        ):
            raise QualityAuditError(f"{cid}: stale or substituted source-window route")
        domain, content, sha = tracked_paths[path]
        if sha != entry["blob_sha"]:
            raise QualityAuditError(f"{cid}: canonical Git blob mismatch")
        lines = content.splitlines(keepends=True)
        # Connected fetch_file line-range response omitted exactly one final
        # newline compared with the local whole-file lines.
        expected_range = "".join(lines[start-1:end]).removesuffix("\n")
        b = len(expected_range.encode("utf-8"))
        if entry.get("observed_content_bytes") != b:
            raise QualityAuditError(f"{cid}: observed GitHub line-range bytes disagree")
        actual_window_bytes += b
        verified_paths.add(path)
        if cid == MISMATCH_CASE:
            if (
                entry.get("semantic_status") != "REJECT_WRONG_SUBJECT"
                or "Phill — cooking and baking history" not in lines[start - 1]
            ):
                raise QualityAuditError("failed to flag wrongly attributed baking route")
            semantic_rejected.add(cid)
        elif entry.get("semantic_status") != "UNREVIEWED":
            raise QualityAuditError("unreviewed source route was falsely approved")
    if seen != set(matched) or semantic_rejected != {MISMATCH_CASE}:
        raise QualityAuditError("missing semantic review of known wrong-subject route")
    full_source_bytes = sum(policy[path]["source_blob_bytes"] for path in verified_paths)
    if actual_window_bytes != SOURCE_WINDOW_BYTES or full_source_bytes != MODEL_FULL_SOURCE_BYTES:
        raise QualityAuditError("pinned source payload accounting drifted")

    results = []
    unique_sources = 0
    ambiguous = 0
    deferred = 0
    for case, route in zip(cases, prior["cases"]):
        if case["id"] != route["id"] or case["can_answer_from_locator"] is not False:
            raise QualityAuditError("fixture/result identity or authority mismatch")
        checks = case["required_checks"]
        if not all(check in CHECK_FILES for check in checks):
            raise QualityAuditError("unmapped source/knowledge gate")
        needed = set().union(*(CHECK_FILES[c] for c in checks))
        if case["id"] == MISMATCH_CASE:
            needed |= {BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD}
        if not needed.issubset(policy):
            raise QualityAuditError("missing source-provenance path for required gate")
        if route["disposition"] == "SOURCE_REVIEW_REQUIRED":
            if case["id"] == MISMATCH_CASE:
                outcome = "REJECT_WRONG_SUBJECT_FALLBACK_TO_MIRA_PROVENANCE"
            else:
                outcome = "EXACT_SOURCE_LOCATED_SEMANTICS_UNREVIEWED"
            unique_sources += 1
        elif route["disposition"] == "DISAMBIGUATION_REQUIRED":
            outcome = "BLOCK_AMBIGUOUS_LITERAL_MATCH"
            ambiguous += 1
        elif route["disposition"] == "KNOWLEDGE_REVIEW_FIRST":
            outcome = "BLOCK_PRIVATE_KNOWLEDGE_UNADJUDICATED"
            deferred += 1
        else:
            outcome = "BLOCK_FALLBACK_UNRESOLVED"
            deferred += 1
        results.append({
            "case_id": case["id"],
            "outcome": outcome,
            "answer_authorized": False,
            "character_knowledge_granted": False,
            "consent_assumed": False,
            "required_evidence_files": sorted(needed),
            "required_policy_file_count": len(needed),
            "modeled_if_all_required_policy_blobs_fetched_bytes": sum(
                policy[path]["source_blob_bytes"] for path in needed
            ),
            "policy_sources_read_in_this_offline_replay": 0,
            "exact_transcript_content_reviewed": False,
        })
    if (unique_sources, ambiguous, deferred) != (8, 5, 7):
        raise QualityAuditError("source/ambiguous/fallback classification drift")
    policy_union = set().union(*(set(x["required_evidence_files"]) for x in results))
    return {
        "status": "PASS_WITH_SEMANTIC_NO_GO",
        "authority_mode": "preview_only",
        "actionable_routes": False,
        "observed_main_sha": OBSERVED_MAIN,
        "scope": "20_authored_routes_and_one_confirmed_wrong_subject_not_semantic_accuracy",
        "case_count": len(results),
        "exact_unique_source_routes": unique_sources,
        "lexically_unique_but_wrong_subject": 1,
        "lexically_unique_semantics_unreviewed": 7,
        "ambiguous_cases_blocked": ambiguous,
        "fallback_or_private_cases_blocked": deferred,
        "story_answers_authorized": 0,
        "source_windows_observed_with_connected_github": len(observed_windows),
        "observed_targeted_source_utf8_bytes": actual_window_bytes,
        "distinct_full_source_git_blob_bytes_if_fetched": full_source_bytes,
        "distinct_full_source_git_blob_count": len(verified_paths),
        "full_blob_to_targeted_window_ratio": round(
            full_source_bytes / actual_window_bytes, 2
        ),
        "pinned_policy_file_receipt_count": len(policy),
        "required_policy_file_union_count": len(policy_union),
        "modeled_full_policy_blob_union_bytes_not_fetched": sum(
            policy[p]["source_blob_bytes"] for p in policy_union
        ),
        "limitations": receipt["data"]["limitations"],
        "cases": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-main-sha", help="Independently verified live main SHA")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = audit(independently_verified_main_sha=args.live_main_sha)
        if args.summary:
            result.pop("cases", None)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == "PASS_WITH_SEMANTIC_NO_GO" else 2
    except (QualityAuditError, ContinuityFixtureError, OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
