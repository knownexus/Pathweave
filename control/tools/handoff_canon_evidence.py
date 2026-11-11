#!/usr/bin/env python3
"""Phase 4k: authenticated, one-main-commit evidence handoff (never an RP answer).

This makes a reviewable source receipt from *live GitHub* (read-only REST
Git API), not from a historical offline index or externally asserted SHA.
A correct Git blob proves bytes and path, NOT semantics, freshness after the
last head observation, PENDING reconciliation, character knowledge or consent.
Every output remains non-authoritative and answer-disallowed.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

from github_pinned_locator_refresh import (
    GitHubReadClient, GitHubLocatorError, PATH_COMPONENT,
)
from rebuild_canon_locator_preview import _valid_sha

REPOSITORY = "knownexus/Pathweave"
CANON = "ASCENDANT"
SOURCE_ROOT = "canons/" + CANON + "/"
POLICY_PATHS = (
    "control/branch_registry.yaml",
    SOURCE_ROOT + "00_CURRENT_STATE.md",
    SOURCE_ROOT + "11_LIVE_SESSION_LEDGER.md",
    SOURCE_ROOT + "02_Phill_Stat_Sheet.md",
    SOURCE_ROOT + "02b_Mira_Stat_Sheet.md",
    SOURCE_ROOT + "01_Character_Bible.md",
    SOURCE_ROOT + "03_Relationship_Map.md",
    SOURCE_ROOT + "07_Rules_and_System_Mechanics.md",
    SOURCE_ROOT + "07a_Communication_and_Knowledge_Invariants.md",
    SOURCE_ROOT + "08_Retcons_and_Corrections.md",
)
HEADING = re.compile(r"^#{1,6} ")
MAX_SLICE_LINES = 12
MAX_CANDIDATE_JSON_BYTES = 16384

DISPOSITION = "EXACT_BYTES_VERIFIED_REVIEW_NOT_ADJUDICATED"


class EvidenceHandoffError(ValueError):
    pass


def _valid_path(path: str) -> bool:
    if not isinstance(path, str) or not path.startswith(SOURCE_ROOT):
        return False
    parts = path.split("/")
    return (
        len(parts) >= 3 and all(
            p not in ("", ".", "..") and PATH_COMPONENT.fullmatch(p)
            for p in parts
        )
        and path.endswith(".md")
    )


def resolve_pinned_blob_path(
    client: GitHubReadClient,
    pinned_sha: str,
    path: str,
    tree_cache: dict[str, dict],
) -> str:
    """Resolve a path only through one immutable Git commit's tree objects."""
    if not _valid_sha(pinned_sha) or not isinstance(path, str):
        raise EvidenceHandoffError("invalid Git commit or path")
    parts = path.split("/")
    if (
        not 1 <= len(parts) <= 18
        or any(not p or p in (".", "..") or not PATH_COMPONENT.fullmatch(p) for p in parts)
    ):
        raise EvidenceHandoffError("unsafe Git tree path")
    commit = client._get("/git/commits/" + pinned_sha)
    tree_sha = (commit.get("tree") or {}).get("sha")
    if commit.get("sha") != pinned_sha or not _valid_sha(tree_sha):
        raise EvidenceHandoffError("immutable commit/tree metadata mismatch")
    for depth, part in enumerate(parts):
        tree = tree_cache.get(tree_sha)
        if tree is None:
            tree = client._tree(tree_sha)
            tree_cache[tree_sha] = tree
        typ = "blob" if depth == len(parts)-1 else "tree"
        try:
            tree_sha = client._require_tree_entry(tree, part, typ)
        except GitHubLocatorError as exc:
            raise EvidenceHandoffError("required pinned source path missing/wrong type") from exc
    return tree_sha


def _validate_candidate(candidate: dict) -> tuple[str, str, int, str]:
    if not isinstance(candidate, dict) or set(candidate) != {
        "path", "expected_main_sha", "source_blob_sha", "heading_line"
    }:
        raise EvidenceHandoffError("expected only explicit source candidate identity")
    path = candidate["path"]
    sha = candidate["expected_main_sha"]
    blob = candidate["source_blob_sha"]
    line = candidate["heading_line"]
    if (
        not _valid_path(path)
        or not _valid_sha(sha)
        or not _valid_sha(blob)
        or type(line) is not int
        or line < 0
    ):
        raise EvidenceHandoffError("bad source candidate fields")
    return path, sha, line, blob


def _validate_registry(text: str) -> None:
    # The primary field is authoritative. This simple strict scalar
    # check intentionally refuses complex/ambiguous YAML representations.
    found = re.findall(
        r"^[ \t]*primary:[ \t]*([A-Za-z0-9_-]+)[ \t]*(?:#.*)?$",
        text, flags=re.MULTILINE,
    )
    if len(found) != 1 or found[0] != CANON:
        raise EvidenceHandoffError("live branch registry primary differs/ambiguous")
    if "canons/ASCENDANT" not in text:
        raise EvidenceHandoffError("selected canon path absent from registry")


def handoff(client: GitHubReadClient, candidate: dict) -> dict:
    """Build exact evidence inventory; *never* declare source relevance."""
    path, expected_head, heading_line, claimed_blob = _validate_candidate(candidate)
    first_head = client.read_main_head()
    if first_head != expected_head:
        return {
            "status": "BLOCKED_STALE_SOURCE_COMMIT",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "answer_authorized": False,
            "source_content_returned": False,
            "expected_main_sha": expected_head,
            "live_main_sha": first_head,
            "policy_files_verified": 0,
        }
    trees = {}
    policy = []
    for policy_path in POLICY_PATHS:
        source_sha = resolve_pinned_blob_path(client, first_head, policy_path, trees)
        content = client.read_source_blob(source_sha)
        if policy_path == "control/branch_registry.yaml":
            _validate_registry(content)
        policy.append({
            "path": policy_path, "blob_sha": source_sha,
            "utf8_bytes": len(content.encode("utf-8")),
            "interpretation": "NOT_ADJUDICATED",
        })
    current_blob = resolve_pinned_blob_path(client, first_head, path, trees)
    if current_blob != claimed_blob:
        return {
            "status": "BLOCKED_STALE_SOURCE_BLOB",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "answer_authorized": False,
            "source_content_returned": False,
            "expected_main_sha": expected_head,
            "candidate_blob_sha": claimed_blob,
            "live_blob_sha": current_blob,
            "policy_files_verified": len(policy),
        }
    source = client.read_source_blob(current_blob)
    lines = source.splitlines(keepends=True)
    if heading_line and (
        heading_line > len(lines) or not HEADING.match(lines[heading_line - 1])
    ):
        raise EvidenceHandoffError("selected source heading line is no longer a Markdown heading")
    if not heading_line:
        # Whole-document reference requires a non-empty source.
        if not source.strip():
            raise EvidenceHandoffError("empty reference source")
        first = 1
    else:
        first = heading_line
    end = min(len(lines), first + MAX_SLICE_LINES - 1)
    excerpt = "".join(lines[first - 1:end])
    if client.read_main_head() != first_head:
        raise EvidenceHandoffError("MAIN_MOVED_DURING_EVIDENCE_HANDOFF")
    return {
        "status": DISPOSITION,
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "actionable_routes": False,
        "answer_authorized": False,
        "character_knowledge_granted": False,
        "consent_assumed": False,
        "source_content_returned": False,
        "source_prose_returned": False,
        "main_sha_verified_before_after": True,
        "freshness_is_only_point_in_time": True,
        "pinned_main_sha": first_head,
        "source": {
            "path": path,
            "source_blob_sha": current_blob,
            "requested_heading_line": heading_line,
            "checked_window_start_line": first,
            "checked_window_end_line": end,
            "checked_window_utf8_bytes": len(excerpt.encode("utf-8")),
            "source_full_utf8_bytes": len(source.encode("utf-8")),
            "line_count": len(lines),
            "source_integrity": "GIT_BLOB_VERIFIED",
            "subject_relevance": "UNREVIEWED",
        },
        "policy_files_verified": len(policy),
        "policy_evidence": policy,
        "still_required": [
            "semantic_subject_and_context_relevance",
            "current_state_and_pending_ledger_fact_precedence",
            "mechanics_stat_and_relationship_authority",
            "retcons_and_original_transcript_provenance",
            "participant_witness_channel_knowledge_and_consent",
            "independent_live_head_check_before_any_future_use",
        ],
        "not_a_user_facing_answer": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate-json", required=True, help="Local JSON candidate identity, no source prose")
    args = parser.parse_args()
    try:
        file = Path(args.candidate_json)
        if not file.is_file() or file.stat().st_size > MAX_CANDIDATE_JSON_BYTES:
            raise EvidenceHandoffError("missing/oversized candidate JSON")
        candidate = json.loads(file.read_text(encoding="utf-8"))
        client = GitHubReadClient(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))
        report = handoff(client, candidate)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["status"] == DISPOSITION else 2
    except (EvidenceHandoffError, GitHubLocatorError, OSError, ValueError,
            UnicodeError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL_CLOSED", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
