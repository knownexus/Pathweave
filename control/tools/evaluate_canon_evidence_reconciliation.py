#!/usr/bin/env python3
"""Phase 4l: scope-aware evidence reconciliation preview, deliberately NO APPROVAL.

A fresh 4k GitHub evidence handoff first validates a candidate, the registry,
and ten canon authority source blobs at one current main commit. We then
reopen the *same immutable blobs* for a bounded exact-anchor/subject check and
possible ledger/retcon scope overlaps. A final HEAD check guards this extra
read phase. This tool never judges a claim true, resolves PENDING, decides
participant knowledge, or grants a story answer.

The subject, anchor, and scope words are reviewer-supplied hypotheses, NOT
trusted relevance labels. Exact matching can reject a candidate but never
certify its semantic or confidentiality correctness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from github_pinned_locator_refresh import GitHubReadClient, GitHubLocatorError
from handoff_canon_evidence import (
    EvidenceHandoffError, handoff, POLICY_PATHS, CANON, SOURCE_ROOT,
)
from rebuild_canon_locator_preview import _valid_sha

LEDGER_PATH = SOURCE_ROOT + "11_LIVE_SESSION_LEDGER.md"
RETCON_PATH = SOURCE_ROOT + "08_Retcons_and_Corrections.md"
STATUS = "EVIDENCE_RECONCILIATION_PREVIEW_NO_AUTHORIZATION"
# Conservative finite subject disambiguation. A name at the BEGINNING of a
# heading is an explicit subject cue, never proof of total section relevance.
SUBJECTS = {
    "Phill", "Mira", "Art", "Artemis", "Villy",
    "Aven", "Jake", "Eve", "Umbra", "Viridia",
}
SUBJECT_HEAD = re.compile(
    r"^#{1,6}\s+(Phill|Mira|Art|Artemis|Villy|Aven|Jake|Eve|Umbra|Viridia)"
    r"(?=\s|[-—:(])",
    flags=re.IGNORECASE,
)
HEADING = re.compile(r"^(#{1,6})\s+\S")
MAX_CASE_BYTES = 8192


class ReconciliationError(ValueError):
    pass


def _case_info(case: dict) -> tuple[dict, str, str, list[str], str]:
    if not isinstance(case, dict) or set(case) != {
        "candidate", "subject", "evidence_anchor", "scope_terms", "privacy_scope"
    }:
        raise ReconciliationError("review request must declare exactly five fields")
    candidate = case["candidate"]
    subject = case["subject"]
    anchor = case["evidence_anchor"]
    terms = case["scope_terms"]
    privacy = case["privacy_scope"]
    if (
        subject not in SUBJECTS
        or not isinstance(anchor, str)
        or not 10 <= len(anchor) <= 256
        or "\n" in anchor
        or not isinstance(terms, list)
        or len(terms) > 6
        or any(not isinstance(t, str)
               or not 4 <= len(t) <= 72
               or "\n" in t or "\r" in t or not t.strip()
               for t in terms)
        or len(set(t.casefold() for t in terms)) != len(terms)
        or privacy not in ("unspecified", "possible_private", "established_public_by_reviewer")
    ):
        raise ReconciliationError("invalid subject/evidence/scope hypothesis")
    if not isinstance(candidate, dict):
        raise ReconciliationError("missing source candidate")
    return candidate, subject, anchor, terms, privacy


def _canonical_section(source: str, heading_line: int) -> tuple[str, int, int, str | None]:
    lines = source.splitlines(keepends=True)
    if not lines:
        raise ReconciliationError("empty pinned source")
    if heading_line == 0:
        # Whole-file reference: first heading is only a weak subject cue.
        first_heading = next((ln for ln in lines if HEADING.match(ln)), "")
        m = SUBJECT_HEAD.match(first_heading)
        return source, 1, len(lines), m.group(1) if m else None
    if heading_line > len(lines):
        raise ReconciliationError("candidate heading outside source")
    row = lines[heading_line - 1]
    m = HEADING.match(row)
    if not m:
        raise ReconciliationError("candidate line is not a heading")
    depth = len(m.group(1))
    end = len(lines)
    for index in range(heading_line, len(lines)):
        child = HEADING.match(lines[index])
        if child and len(child.group(1)) <= depth:
            end = index
            break
    body = "".join(lines[heading_line-1:end])
    explicit = SUBJECT_HEAD.match(row)
    return body, heading_line, end, explicit.group(1) if explicit else None


def _scope_sections(markdown: str, scope_terms: list[str], *, ledger: bool) -> list[dict]:
    """Literal overlaps in scoped Markdown sections; NO statement of precedence."""
    lines = markdown.splitlines()
    markers = [
        (i, line.strip()) for i, line in enumerate(lines)
        if re.match(r"^#{2,3}\s+\S", line)
    ]
    result = []
    for pos, (start, heading) in enumerate(markers):
        end = markers[pos + 1][0] if pos+1 < len(markers) else len(lines)
        section = "\n".join(lines[start:end])
        found = [t for t in scope_terms if t.casefold() in section.casefold()]
        if not found:
            continue
        status = "UNPARSED"
        if ledger:
            for line in lines[start+1:min(start+7, end)]:
                if line.lstrip().startswith("**Status:**"):
                    # Explicit statuses are *structural signals*, not
                    # effective fact-priority decisions.
                    match = re.search(r"\b(PENDING|PARTIAL|MERGED)\b", line, re.I)
                    if match:
                        status = match.group(1).upper()
                        break
        result.append({
            "section_heading_line": start + 1,
            "section_end_line": end,
            "possible_scope_terms_matched": len(found),
            "section_sha256": hashlib.sha256(section.encode("utf-8")).hexdigest(),
            "record_status": status if ledger else "CORRECTION_SCOPE_UNREVIEWED",
            "interpretation": "POSSIBLE_OVERLAP_NOT_FACT_RESOLUTION",
        })
    return result


def reconcile(client: GitHubReadClient, request: dict) -> dict:
    candidate, subject, anchor, terms, privacy = _case_info(request)
    handoff_receipt = handoff(client, candidate)
    if handoff_receipt.get("status") != "EXACT_BYTES_VERIFIED_REVIEW_NOT_ADJUDICATED":
        return {
            "status": "BLOCKED_UNVERIFIED_HANDOFF",
            "handoff_status": handoff_receipt.get("status"),
            "actionable_routes": False,
            "answer_authorized": False,
            "character_knowledge_granted": False,
            "consent_assumed": False,
            "candidate_text_disclosed": False,
        }
    pinned = handoff_receipt["pinned_main_sha"]
    policy = {entry["path"]: entry for entry in handoff_receipt["policy_evidence"]}
    if (
        set(policy) != set(POLICY_PATHS)
        or not all(_valid_sha(v["blob_sha"]) for v in policy.values())
        or any(v["interpretation"] != "NOT_ADJUDICATED" for v in policy.values())
    ):
        raise ReconciliationError("untrusted or incomplete higher-authority receipt")
    source_receipt = handoff_receipt["source"]
    if (
        source_receipt["source_integrity"] != "GIT_BLOB_VERIFIED"
        or source_receipt["subject_relevance"] != "UNREVIEWED"
        or source_receipt["path"] != candidate["path"]
        or source_receipt["source_blob_sha"] != candidate["source_blob_sha"]
        or source_receipt["requested_heading_line"] != candidate["heading_line"]
    ):
        raise ReconciliationError("candidate source receipt changed")
    source = client.read_source_blob(source_receipt["source_blob_sha"])
    ledger = client.read_source_blob(policy[LEDGER_PATH]["blob_sha"])
    retcons = client.read_source_blob(policy[RETCON_PATH]["blob_sha"])
    # Repeat the head read after the added source/policy text reads. A passing
    # check is only a point-in-time consistency test, not a lasting lease.
    if client.read_main_head() != pinned:
        raise ReconciliationError("MAIN_MOVED_DURING_RECONCILIATION")
    body, start, end, heading_subject = _canonical_section(
        source, source_receipt["requested_heading_line"]
    )
    anchor_found = anchor.casefold() in body.casefold()
    subject_conflict = (
        heading_subject is not None
        and heading_subject.casefold() != subject.casefold()
    )
    pending_hits = _scope_sections(ledger, terms, ledger=True)
    retcon_hits = _scope_sections(retcons, terms, ledger=False)
    pending_count = sum(x["record_status"] == "PENDING" for x in pending_hits)
    partial_count = sum(x["record_status"] == "PARTIAL" for x in pending_hits)
    if subject_conflict:
        triage = "REJECT_EXPLICIT_WRONG_SUBJECT"
    elif not anchor_found:
        triage = "REJECT_ANCHOR_NOT_IN_CANDIDATE_SECTION"
    elif pending_hits or retcon_hits:
        triage = "HOLD_POSSIBLE_PENDING_OR_RETCON_OVERLAP"
    else:
        triage = "HOLD_SUBJECT_AND_AUTHORITY_NOT_ADJUDICATED"
    return {
        "status": STATUS,
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "actionable_routes": False,
        "answer_authorized": False,
        "character_knowledge_granted": False,
        "consent_assumed": False,
        "candidate_text_disclosed": False,
        "main_sha_verified_twice_in_handoff_and_after_reconciliation": True,
        "live_main_sha_at_last_check": pinned,
        "source_blob_sha": source_receipt["source_blob_sha"],
        "source_path": source_receipt["path"],
        "candidate_section": {
            "start_line": start, "end_line": end,
            "exact_anchor_found_in_section": anchor_found,
            "explicit_heading_subject_detected": heading_subject,
            "requested_subject_matches_explicit_heading": (
                None if heading_subject is None else not subject_conflict
            ),
            "literal_anchor_is_not_truth_or_semantic_entailment": True,
        },
        "triage": triage,
        "policy": {
            "pending_ledger_blob_sha": policy[LEDGER_PATH]["blob_sha"],
            "retcons_blob_sha": policy[RETCON_PATH]["blob_sha"],
            "matched_ledger_sections": pending_hits,
            "matched_retcon_sections": retcon_hits,
            "potential_pending_records": pending_count,
            "potential_partial_records": partial_count,
            "no_scope_hit_does_not_clear_archived_or_ambiguous_pending": True,
            "retcon_winner_determined": False,
            "current_pending_fact_priority_reconciled": False,
        },
        "privacy": {
            "reviewer_scope_claim": privacy,
            "participant_witness_and_channel_scope_established": False,
            "disclosure_allowed": False,
            "consent_established": False,
            "relationship_is_not_knowledge_transfer": True,
        },
        "still_required": [
            "human_or_authorized_agent_review_of_query_and_source_context",
            "inspect_matching_ledger_entries_and_archived_pending_scope",
            "apply_exact_stat_character_relationship_and_retcon_priority",
            "read_immutable_transcript_and_callback_knowledge_boundaries_if_material",
            "verify_character_speaker_witness_and_disclosure_permissions",
            "recheck_live_main_before_using_any_result",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request-json", required=True, help="Source candidate + reviewer subject/anchor/scope hypotheses")
    args = parser.parse_args()
    try:
        file = Path(args.request_json)
        if not file.is_file() or file.stat().st_size > MAX_CASE_BYTES:
            raise ReconciliationError("missing/oversized evidence-review case")
        request = json.loads(file.read_text(encoding="utf-8"))
        client = GitHubReadClient(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))
        result = reconcile(client, request)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == STATUS else 2
    except (ReconciliationError, EvidenceHandoffError, GitHubLocatorError,
            OSError, ValueError, UnicodeError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL_CLOSED", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
