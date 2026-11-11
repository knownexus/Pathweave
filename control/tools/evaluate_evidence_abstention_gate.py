#!/usr/bin/env python3
"""Phase 4j: fail-closed pre-answer evidence gate for source *candidates*.

This is a non-authoritative, query-only review planner over Phase 4i ranking.
It cannot verify current GitHub state, authenticate story evidence, assess
consent, infer character knowledge, or authorize an RP answer. It never turns
a lexical ranking score into an answerability/confidence score.

Labels are read only AFTER the gate has processed all query/rank pairs.
"""
from __future__ import annotations

import argparse
import json
from math import isfinite
from pathlib import Path
import re
import sys

from evaluate_relevance_benchmark import (
    ROOT, OBSERVED_MAIN, RelevanceBenchmarkError,
    candidates, load_queries, rank_queries, load_labels,
    POSITIVE_LABEL,
)

CALLBACK_CUES = re.compile(
    r"\b(?:happened|when|incident|accident|history|remember|"
    r"witness|witnessed|retelling|conversation|chat|baking|said|told)\b",
    re.IGNORECASE,
)
PRIVACY_CUES = re.compile(
    r"\b(?:private|secret|hidden|vex|dm|overhear|overheard|"
    r"passive|thoughts?|feelings?|mind|consent|permission|"
    r"witness|witnessed|reveal|know|knowledge)\b",
    re.IGNORECASE,
)
BASE_OBLIGATIONS = (
    "independently_verify_current_main_and_registry",
    "fetch_exact_canonical_source_and_check_git_blob_sha",
    "check_subject_identity_and_evidence_relevance",
    "apply_current_state_pending_and_stat_priority",
    "check_character_knowledge_channel_consent_and_participants",
    "check_newer_retcons_and_transcript_provenance_when_material",
)
PREVIEW_STATUS = "REVIEW_ONLY_NO_AUTOMATIC_STORY_ANSWER"


class AbstentionGateError(ValueError):
    pass


def plan_without_gold(queries: list[dict], ranked: list[dict], corpus: list[dict]) -> list[dict]:
    """Pure bounded review plans. Does not inspect relevance labels or facts."""
    if len(queries) != len(ranked):
        raise AbstentionGateError("queries and rankings are not aligned")
    indexed = {candidate["id"]: candidate for candidate in corpus}
    if len(indexed) != len(corpus):
        raise AbstentionGateError("duplicated source candidate identities")
    results = []
    seen = set()
    for query, result in zip(queries, ranked):
        if (
            not isinstance(query, dict) or not isinstance(result, dict)
            or query.get("id") != result.get("id")
            or query["id"] in seen
            or result.get("query_only_ranking") is not True
            or result.get("source_only_not_a_story_answer") is not True
            or result.get("no_automatic_answer") is not True
            or not isinstance(query.get("question"), str)
            or not isinstance(result.get("top"), list)
            or len(result["top"]) > 5
        ):
            raise AbstentionGateError("malformed or non-query-only rank receipt")
        seen.add(query["id"])
        checked = set()
        sources = []
        for candidate in result["top"]:
            if (
                not isinstance(candidate, dict)
                or set(candidate) != {"candidate", "source_blob_sha", "bm25_score"}
                or candidate["candidate"] in checked
                or type(candidate["bm25_score"]) not in (float, int)
                or not isfinite(candidate["bm25_score"])
                or candidate["bm25_score"] <= 0
            ):
                raise AbstentionGateError("unsafe ranked-source candidate")
            checked.add(candidate["candidate"])
            entry = indexed.get(candidate["candidate"])
            if (
                entry is None
                or entry["source_blob_sha"] != candidate["source_blob_sha"]
                or not entry["path"].startswith("canons/ASCENDANT/")
            ):
                raise AbstentionGateError("candidate source is missing or blob-substituted")
            # Deliberately only identity/location, never the indexed source text.
            sources.append({
                "path": entry["path"],
                "heading_line": entry["heading_line"],
                "source_blob_sha": entry["source_blob_sha"],
                "status": "UNREAD_AND_UNVERIFIED_FOR_THIS_QUESTION",
            })
        private = bool(PRIVACY_CUES.search(query["question"]))
        callback = bool(CALLBACK_CUES.search(query["question"]))
        obligations = list(BASE_OBLIGATIONS)
        if callback:
            obligations.append(
                "follow_live_reverse_provenance_manifest_shard_and_check_witness_scope"
            )
        if private:
            obligations.append(
                "restrict_disclosure_until_exact_channel_participant_permission_proven"
            )
        if not sources:
            disposition = "ABSTAIN_NO_RANKED_SOURCE_REQUIRE_FALLBACK"
            obligations.append("search_live_canon_and_callback_indexes_without_absence_claim")
        elif private:
            disposition = "RESTRICTED_REVIEW_REQUIRED_NO_DISCLOSURE"
        else:
            disposition = "EVIDENCE_REVIEW_REQUIRED"
        results.append({
            "id": query["id"],
            "disposition": disposition,
            "source_candidates_for_review": sources,
            "review_obligations": obligations,
            "privacy_cue_heuristic_only": private,
            "callback_cue_heuristic_only": callback,
            "all_knowledge_checks_required_even_when_heuristic_false": True,
            "query_only_no_gold_leakage": True,
            "source_prose_returned": False,
            "answer_authorized": False,
            "character_knowledge_granted": False,
            "consent_assumed": False,
            "source_scoring_is_not_evidence": True,
        })
    return results


def evaluate(root: Path = ROOT, independently_verified_main_sha: str | None = None) -> dict:
    if independently_verified_main_sha != OBSERVED_MAIN:
        return {
            "status": "BLOCKED_STALE_OR_UNVERIFIED_MAIN",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "queries_reviewed": 0,
            "answers_authorized": 0,
        }
    queries = load_queries(root)
    corpus = candidates(root)
    ranked = rank_queries(queries, corpus)
    plans = plan_without_gold(queries, ranked, corpus)
    # The gold file is NOT a gate input: labels are consulted only to report
    # how a naive "first BM25 source means answerable" policy would behave.
    labels = load_labels(root)
    if len(plans) != 30 or len(labels) != 30:
        raise AbstentionGateError("benchmark corpus or review count drifted")
    positives = 0
    no_gold = 0
    naive_unanswerable = 0
    restricted_no_gold = 0
    for plan, label in zip(plans, labels):
        if plan["id"] != label["id"]:
            raise AbstentionGateError("review / label identity mismatch")
        if label["relevance"] == POSITIVE_LABEL:
            positives += 1
        else:
            no_gold += 1
            naive_unanswerable += bool(plan["source_candidates_for_review"])
            restricted_no_gold += plan["disposition"] == "RESTRICTED_REVIEW_REQUIRED_NO_DISCLOSURE"
        if (plan["answer_authorized"] or plan["character_knowledge_granted"]
                or plan["consent_assumed"]):
            raise AbstentionGateError("review plan was improperly promoted to authority")
    if (positives, no_gold) != (20, 10):
        raise AbstentionGateError("gold cohort counts changed")
    return {
        "status": PREVIEW_STATUS,
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "actionable_routes": False,
        "observed_main_sha": OBSERVED_MAIN,
        "queries_reviewed": 30,
        "gold_positive_relevant_source_cases": positives,
        "bounded_no_adjudicated_source_cases": no_gold,
        "naive_top1_source_suggestions_for_no_gold_cases": naive_unanswerable,
        "no_gold_explicit_restricted_review_cases": restricted_no_gold,
        "answer_authorizations": 0,
        "automatic_knowledge_grants": 0,
        "consent_assumptions": 0,
        "all_questions_require_authoritative_evidence_review": True,
        "ranking_labels_loaded_only_after_planning": True,
        "not_a_production_retrieval_or_answerability_rate": True,
        "not_a_live_github_freshness_check": True,
        "notes": [
            "Candidate lists are review leads only. Absence of a gold label does not mean global canon absence.",
            "Cues identify additional precautions but are not privacy or knowledge authorization rules.",
            "No actual evidence admission is implemented: real reads, participants, consent and PENDING reconciliation remain mandatory.",
            "Automatically deferring all 30 is a safe pre-answer boundary, not a useful stand-alone user-facing answering system.",
        ],
        "plans": plans,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-main-sha", help="A separately verified SHA; this CLI does not verify the claim")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        report = evaluate(independently_verified_main_sha=args.live_main_sha)
        if args.summary:
            report.pop("plans", None)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["status"] == PREVIEW_STATUS else 2
    except (AbstentionGateError, RelevanceBenchmarkError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
