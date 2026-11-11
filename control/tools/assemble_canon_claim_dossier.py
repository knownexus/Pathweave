#!/usr/bin/env python3
"""Phase 4m — same-SHA, multi-source claim conflict dossier (NO canon adjudication).

Uses the authenticated Phase 4k GitHub handoff for the first candidate, then
resolves every additional candidate through that SAME immutable commit's tree.
Each exact citation is validated within the indexed section. User/reviewer
claim labels and scope keys are HYPOTHESES, not facts. Literal differences are
flagged without choosing a winner. No source prose, source quotes, claim
labels, answers, access approvals or character-knowledge grants are emitted.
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
    EvidenceHandoffError, handoff, resolve_pinned_blob_path,
    SOURCE_ROOT, DISPOSITION,
)
from evaluate_canon_evidence_reconciliation import (
    ReconciliationError, _canonical_section, SUBJECT_HEAD, LEDGER_PATH, RETCON_PATH,
)
from rebuild_canon_locator_preview import _valid_sha

STATUS = "MULTISOURCE_CLAIM_REVIEW_ONLY"
MAX_REQUEST_BYTES = 24576
MAX_CARDS = 8
SCOPE_FIELDS = ("subject", "predicate", "context_id", "time_scope")
REQUIRED_CARD = {
    "id", "scope", "value_label", "path", "source_blob_sha",
    "heading_line", "evidence_anchor",
}
CANON_PREFIX = "canons/ASCENDANT/"
STAT_PATHS = {
    CANON_PREFIX + "02_Phill_Stat_Sheet.md",
    CANON_PREFIX + "02b_Mira_Stat_Sheet.md",
}
CURRENT_PATH = CANON_PREFIX + "00_CURRENT_STATE.md"
BIBLE_PATH = CANON_PREFIX + "01_Character_Bible.md"
RELATIONSHIP_PATH = CANON_PREFIX + "03_Relationship_Map.md"
ANCHOR_MAX = 320


class ClaimDossierError(ValueError):
    pass


def _scope(scope: object) -> tuple[str, str, str, str]:
    if not isinstance(scope, dict) or set(scope) != set(SCOPE_FIELDS):
        raise ClaimDossierError("exactly four scope keys required")
    values = tuple(scope[x] for x in SCOPE_FIELDS)
    if any(
        not isinstance(v, str)
        or len(v.strip()) < 2
        or len(v) > 128
        or v != v.strip()
        or any(ch in v for ch in "\r\n\x00")
        for v in values
    ):
        raise ClaimDossierError("scope claims must be bounded printable single-line strings")
    return values


def _validate_request(request: object) -> tuple[str, tuple, list, dict]:
    if not isinstance(request, dict) or set(request) != {
        "expected_main_sha", "target_scope", "evidence_cards", "knowledge_context"
    }:
        raise ClaimDossierError("unexpected dossier request fields")
    main = request["expected_main_sha"]
    if not _valid_sha(main):
        raise ClaimDossierError("invalid expected main commit SHA")
    scope = _scope(request["target_scope"])
    cards = request["evidence_cards"]
    if not isinstance(cards, list) or not 2 <= len(cards) <= MAX_CARDS:
        raise ClaimDossierError("dossier needs 2-8 evidence cards")
    seen = set()
    for card in cards:
        if not isinstance(card, dict) or set(card) != REQUIRED_CARD:
            raise ClaimDossierError("invalid card structure; no self-granted approval flags")
        ident = card["id"]
        if not isinstance(ident, str) or not re.fullmatch(r"[a-z][a-z0-9_-]{1,39}", ident):
            raise ClaimDossierError("bad card ID")
        if ident in seen:
            raise ClaimDossierError("duplicate card identity")
        seen.add(ident)
        _scope(card["scope"])
        if (
            not isinstance(card["value_label"], str)
            or not 2 <= len(card["value_label"]) <= 96
            or card["value_label"] != card["value_label"].strip()
            or any(ch in card["value_label"] for ch in "\r\n\x00")
            or not isinstance(card["evidence_anchor"], str)
            or not 10 <= len(card["evidence_anchor"]) <= ANCHOR_MAX
            or any(ch in card["evidence_anchor"] for ch in "\r\n\x00")
            or not isinstance(card["path"], str)
            or not card["path"].startswith(CANON_PREFIX)
            or not card["path"].endswith(".md")
            or any(p in ("", ".", "..") for p in card["path"].split("/"))
            or not _valid_sha(card["source_blob_sha"])
            or type(card["heading_line"]) is not int
            or card["heading_line"] < 0
        ):
            raise ClaimDossierError("bad card source/label/anchor")
    knowledge = request["knowledge_context"]
    if not isinstance(knowledge, dict) or set(knowledge) != {
        "actor", "channel", "reviewer_access_hypothesis"
    }:
        raise ClaimDossierError("exact knowledge context required")
    if (
        not isinstance(knowledge["actor"], str)
        or not 2 <= len(knowledge["actor"]) <= 64
        or knowledge["actor"] != knowledge["actor"].strip()
        or knowledge["channel"] not in (
            "unknown", "in_person", "vex_dm", "vex_group",
            "covenant", "transcript_archive", "system_view"
        )
        or knowledge["reviewer_access_hypothesis"] not in (
            "unknown", "possibly_permitted", "possibly_restricted"
        )
    ):
        raise ClaimDossierError("invalid knowledge context; access cannot be preapproved")
    return main, scope, cards, knowledge


def _classify(path: str) -> str:
    if path in STAT_PATHS:
        return "CURRENT_EXPLICIT_MECHANICS_STAT_REVIEW"
    if path == CURRENT_PATH:
        return "CURRENT_SAVE_STATE_REVIEW"
    if path == LEDGER_PATH:
        return "PENDING_LEDGER_SCOPE_REVIEW"
    if path == RETCON_PATH:
        return "OWNER_RETCON_SCOPE_REVIEW"
    if path == BIBLE_PATH:
        return "CHARACTER_AND_KNOWLEDGE_BIBLE_REVIEW"
    if path == RELATIONSHIP_PATH:
        return "RELATIONSHIP_MAP_REVIEW"
    if "/transcripts/" in path or "/chapters/" in path:
        return "EXACT_HISTORICAL_EVIDENCE_ONLY"
    if "/reference/" in path or "/character_sheets/" in path:
        return "REFERENCE_MIRROR_NO_AUTHORITY_PROMOTION"
    return "OTHER_CANON_CONTEXT_REVIEW"


def _ledger_status(section: str) -> str:
    for line in section.splitlines()[1:8]:
        if line.lstrip().startswith("**Status:**"):
            found = re.search(r"\b(PENDING|PARTIAL|MERGED)\b", line, re.I)
            return found.group(1).upper() if found else "UNPARSED"
    return "UNPARSED"


def _minimal_card_receipt(
    client: GitHubReadClient,
    card: dict,
    main_sha: str,
    tree_cache: dict,
    blob_cache: dict,
    target: tuple[str, str, str, str],
) -> dict:
    path = card["path"]
    blob = resolve_pinned_blob_path(client, main_sha, path, tree_cache)
    if blob != card["source_blob_sha"]:
        raise ClaimDossierError("evidence card blob changed at pinned commit")
    source = blob_cache.get(blob)
    if source is None:
        source = client.read_source_blob(blob)
        blob_cache[blob] = source
    section, first, last, heading_subject = _canonical_section(
        source, card["heading_line"]
    )
    anchor_present = card["evidence_anchor"].casefold() in section.casefold()
    claimed_scope = _scope(card["scope"])
    exact_scope = claimed_scope == target
    heading_conflict = bool(
        heading_subject and heading_subject.casefold() != claimed_scope[0].casefold()
    )
    classification = _classify(path)
    status = _ledger_status(section) if path == LEDGER_PATH else "NOT_A_LEDGER"
    if not anchor_present:
        disposition = "REJECT_ANCHOR_MISSING_FROM_SCOPED_SECTION"
    elif heading_conflict:
        disposition = "REJECT_EXPLICIT_HEADING_SUBJECT_MISMATCH"
    elif not exact_scope:
        disposition = "OUT_OF_TARGET_DECLARED_SCOPE"
    else:
        disposition = "SOURCE_AND_DECLARED_SCOPE_MATCH_REVIEW_ONLY"
    return {
        "id": card["id"],
        "path": path,
        "source_blob_sha": blob,
        "section_start_line": first,
        "section_end_line": last,
        "section_sha256": hashlib.sha256(section.encode("utf-8")).hexdigest(),
        "anchor_sha256": hashlib.sha256(card["evidence_anchor"].encode("utf-8")).hexdigest(),
        "value_label_sha256": hashlib.sha256(card["value_label"].encode("utf-8")).hexdigest(),
        "authority_review_class": classification,
        "ledger_status": status,
        "exact_declared_scope_match": exact_scope,
        "scope_semantically_confirmed": False,
        "explicit_heading_subject_conflict": heading_conflict,
        "exact_anchor_present": anchor_present,
        "disposition": disposition,
        "source_bytes_verified_not_truth": True,
        "knowledge_or_consent_proven": False,
    }


def assemble(client: GitHubReadClient, request: dict) -> dict:
    pinned, target_scope, cards, knowledge = _validate_request(request)
    first = cards[0]
    starter = handoff(client, {
        "path": first["path"],
        "heading_line": first["heading_line"],
        "source_blob_sha": first["source_blob_sha"],
        "expected_main_sha": pinned,
    })
    if starter.get("status") != DISPOSITION:
        return {
            "status": "BLOCKED_STALE_OR_INVALID_STARTER_EVIDENCE",
            "handoff_status": starter.get("status"),
            "actionable_routes": False,
            "answer_authorized": False,
            "source_text_disclosed": False,
        }
    if starter.get("pinned_main_sha") != pinned:
        raise ClaimDossierError("starter returned mismatched pinned SHA")
    source_cache = {}
    tree_cache = {}
    receipts = [
        _minimal_card_receipt(client, card, pinned, tree_cache, source_cache, target_scope)
        for card in cards
    ]
    # A final check covers all additional source reads after the 4k handoff.
    if client.read_main_head() != pinned:
        raise ClaimDossierError("MAIN_MOVED_DURING_CLAIM_DOSSIER")
    eligible = [
        r for r in receipts
        if r["disposition"] == "SOURCE_AND_DECLARED_SCOPE_MATCH_REVIEW_ONLY"
    ]
    values = {
        r["value_label_sha256"] for r in eligible
    }
    possible_conflict = len(values) > 1
    pending = [r["id"] for r in eligible
               if r["authority_review_class"] == "PENDING_LEDGER_SCOPE_REVIEW"
               and r["ledger_status"] in ("PENDING", "PARTIAL", "UNPARSED")]
    merged = [r["id"] for r in eligible
              if r["authority_review_class"] == "PENDING_LEDGER_SCOPE_REVIEW"
              and r["ledger_status"] == "MERGED"]
    corrections = [r["id"] for r in eligible
                   if r["authority_review_class"] == "OWNER_RETCON_SCOPE_REVIEW"]
    mechanics = [r["id"] for r in eligible
                 if r["authority_review_class"] == "CURRENT_EXPLICIT_MECHANICS_STAT_REVIEW"]
    historical = [r["id"] for r in eligible
                  if r["authority_review_class"] == "EXACT_HISTORICAL_EVIDENCE_ONLY"]
    rejects = [r["id"] for r in receipts if r["disposition"].startswith("REJECT_")]
    outside = [r["id"] for r in receipts
               if r["disposition"] == "OUT_OF_TARGET_DECLARED_SCOPE"]
    if rejects:
        triage = "REJECT_INVALID_CITATION_OR_EXPLICIT_SUBJECT"
    elif outside:
        triage = "HOLD_DECLARED_SCOPE_MISMATCH"
    elif possible_conflict:
        triage = "HOLD_COMPETING_SOURCE_ASSERTIONS"
    elif pending or corrections:
        triage = "HOLD_POSSIBLE_PENDING_OR_RETCON_PRIORITY"
    else:
        triage = "HOLD_SEMANTIC_AND_KNOWLEDGE_ADJUDICATION"
    return {
        "status": STATUS,
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "actionable_routes": False,
        "answer_authorized": False,
        "character_knowledge_granted": False,
        "consent_assumed": False,
        "source_text_disclosed": False,
        "claim_values_disclosed": False,
        "scope_labels_are_reviewer_hypotheses": True,
        "fresh_main_sha_checked_after_all_reads": True,
        "pinned_main_sha": pinned,
        "target_scope_sha256": hashlib.sha256(
            "\x1f".join(target_scope).encode("utf-8")
        ).hexdigest(),
        "triage": triage,
        "verified_card_count": len(receipts),
        "same_scope_eligible_card_count": len(eligible),
        "different_literal_value_labels_same_declared_scope": possible_conflict,
        "pending_or_partial_ledger_card_ids": pending,
        "merged_ledger_card_ids_not_overriding_canon": merged,
        "retcon_card_ids_requiring_owner_scope_review": corrections,
        "stat_card_ids_requiring_mechanical_priority_review": mechanics,
        "historical_evidence_card_ids_not_canon_authority": historical,
        "rejected_card_ids": rejects,
        "out_of_declared_scope_card_ids": outside,
        "archived_pending_and_unseen_scope_cannot_be_cleared": True,
        "priority_winner_determined": False,
        "semantic_entailment_verified": False,
        "privacy": {
            "claimed_actor_sha256": hashlib.sha256(
                knowledge["actor"].encode("utf-8")
            ).hexdigest(),
            "channel_hypothesis": knowledge["channel"],
            "access_hypothesis": knowledge["reviewer_access_hypothesis"],
            "participant_channel_and_witness_scope_verified": False,
            "private_disclosure_authorized": False,
            "consent_established": False,
        },
        "cards": receipts,
        "review_obligations": [
            "independent_query_claim_and_source_semantic_review",
            "apply_exact_current_stat_and_character_bible_priority",
            "check_each_pending_scope_and_rotated_archived_ledger_entry",
            "resolve_owner_correction_scope_without_overriding_explicit_stats",
            "read_exact_source_transcript_for_wording_when_required",
            "check_each_character_channel_witness_consent_and_visibility",
            "recheck_live_main_before_story_use",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request-json", required=True)
    args = parser.parse_args()
    try:
        path = Path(args.request_json)
        if not path.is_file() or path.stat().st_size > MAX_REQUEST_BYTES:
            raise ClaimDossierError("missing or oversized claim review request")
        request = json.loads(path.read_text(encoding="utf-8"))
        client = GitHubReadClient(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))
        output = assemble(client, request)
        print(json.dumps(output, ensure_ascii=False, indent=2))
        return 0 if output["status"] == STATUS else 2
    except (
        ClaimDossierError, EvidenceHandoffError, ReconciliationError,
        GitHubLocatorError, UnicodeError, OSError, ValueError, KeyError, TypeError,
    ) as exc:
        print(json.dumps({"status": "FAIL_CLOSED", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
