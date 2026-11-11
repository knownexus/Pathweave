#!/usr/bin/env python3
"""Phase 4c: conservative continuity-query route fixtures and cache model.

This tool does NOT answer story questions. Fixture authors supply literal
anchors and domains; no natural-language understanding, inference of relevance,
consent, character knowledge, or mechanical truth occurs here. Live main HEAD
must be verified independently and match the pinned index before any route.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from route_canon_heading_locator import (
    ROOT, OBSERVED_MAIN, SOURCE_ORDER, _path, _blob_sha,
    find as heading_find, validate as validate_heading,
)
from route_curated_canon_body_locator import (
    find as body_find, validate as validate_body,
)

BASE = "control/migrations/2026-11-10-canon-sharding/continuity_query_fixtures"
FIXTURES = BASE + "/cases.json"
FIXTURE_SHA = "5205e89a24db4cc2fe0d9530b69a2fde63afad45"
REQUIRED_BASE = {"canonical_authority", "current_state", "pending_ledger"}
ALLOWED_CHECKS = REQUIRED_BASE | {
    "stat_priority", "knowledge_boundaries", "relationship_boundary",
    "equipment_and_mechanics", "existing_provenance", "exact_transcript",
    "live_source_search", "retcon_review",
}
ROUTED = {"heading", "body"}
DEFERRED = {
    "knowledge_defer": (
        "read_current_07a_and_callback_knowledge_boundaries_before_disclosure",
        "consult_current_character_bible_relationship_map_and_source_participants",
        "use_live_provenance_and_exact_transcript_if_allowed",
    ),
    "provenance_fallback": (
        "use_live_reverse_provenance_and_transcript_callback_index",
        "resolve_package_manifest_then_small_exact_transcript_shard",
        "check_current_authority_and_character_knowledge_before_answering",
    ),
    "unsupported_term_fallback": (
        "do_not_interpret_unlisted_term_as_absent_from_canon",
        "search_live_numbered_source_or_provenance_at_verified_SHA",
        "recheck_current_authority_and_knowledge_before_answering",
    ),
    "external_authority_fallback": (
        "reopen_live_08_retcons_and_corrections",
        "check_live_current_state_pending_ledger_and_priority_before_answering",
    ),
}
REBUILD_ACTIONS = [
    "Pin new GitHub main HEAD and read current branch_registry.yaml at the same SHA.",
    "Compare all affected numbered-source blob SHAs and line ranges to the pinned snapshot.",
    "Regenerate and independently validate heading/body indexes from the newly pinned source text.",
    "Re-run query fixtures, PENDING/stat/knowledge tests and cache benchmarks before using new routes.",
]


class ContinuityFixtureError(ValueError):
    pass


def _load_cases(root: Path = ROOT) -> list[dict]:
    raw = _path(root.resolve(), FIXTURES).read_bytes()
    if _blob_sha(raw) != FIXTURE_SHA:
        raise ContinuityFixtureError("query fixtures blob changed: fail closed")
    doc = json.loads(raw.decode("utf-8"))
    if (
        doc.get("schema") != 1
        or doc.get("kind") != "CONTINUITY_QUERY_ROUTING_FIXTURES_NON_AUTHORITATIVE"
        or doc.get("authority_mode") != "preview_only"
        or doc.get("observed_main_sha") != OBSERVED_MAIN
        or doc.get("canon") != "ASCENDANT"
        or doc.get("cutover_status") != "BLOCKED"
        or doc.get("scope") != "20_authored_query_cases_not_semantic_accuracy_estimate"
        or len(doc.get("limitations", [])) < 4
    ):
        raise ContinuityFixtureError("fixture authority/status/snapshot gate failed")
    cases = doc.get("cases")
    if not isinstance(cases, list) or len(cases) != 20:
        raise ContinuityFixtureError("expected exactly 20 query cases")
    seen = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ContinuityFixtureError("non-object query case")
        case_id = case.get("id")
        mode = case.get("route_strategy")
        checks = case.get("required_checks")
        count = case.get("expected_candidate_count")
        first = case.get("expected_first_read_line")
        if (
            not isinstance(case_id, str) or not case_id or case_id in seen
            or not isinstance(case.get("question"), str) or len(case["question"]) < 16
            or mode not in ROUTED | set(DEFERRED)
            or not isinstance(checks, list) or len(checks) != len(set(checks))
            or not REQUIRED_BASE.issubset(checks)
            or not set(checks).issubset(ALLOWED_CHECKS)
            or case.get("authority_mode") != "preview_only"
            or case.get("can_answer_from_locator") is not False
        ):
            raise ContinuityFixtureError(f"unsafe or incomplete query case {case_id}")
        seen.add(case_id)
        if mode in ROUTED:
            if (
                case.get("source_domain") not in SOURCE_ORDER
                or not isinstance(case.get("literal_anchor"), str)
                or not case["literal_anchor"].strip()
                or type(count) is not int or count < 1
                or (count == 1 and (type(first) is not int or first < 1))
                or (count != 1 and first is not None)
                or case.get("expected_disposition") != (
                    "SOURCE_REVIEW_REQUIRED" if count == 1
                    else "DISAMBIGUATION_REQUIRED"
                )
            ):
                raise ContinuityFixtureError(f"invalid fixture literal route {case_id}")
        else:
            if (
                case.get("source_domain") is not None
                or case.get("literal_anchor") is not None
                or count != 0 or first is not None
                or case.get("expected_disposition") != (
                    "KNOWLEDGE_REVIEW_FIRST" if mode == "knowledge_defer"
                    else "FALLBACK_REQUIRED"
                )
            ):
                raise ContinuityFixtureError(f"fallback must not pretend to route: {case_id}")
            if mode == "knowledge_defer" and "knowledge_boundaries" not in checks:
                raise ContinuityFixtureError(f"missing hidden-knowledge gate: {case_id}")
    return cases


class ModelCache:
    """Small, SHA-scoped *simulated* content cache; never a real GitHub cache."""

    def __init__(self):
        self.index_keys: set[tuple] = set()
        self.range_keys: set[tuple] = set()

    def bill(self, key: tuple, content_bytes: int, is_index: bool) -> tuple[int, int]:
        if content_bytes < 0:
            raise ContinuityFixtureError("invalid modeled payload")
        seen = self.index_keys if is_index else self.range_keys
        if key in seen:
            return 0, 0
        seen.add(key)
        return 1, content_bytes


def _simulate_case(
    case: dict, heading: dict, body: dict, model_cache: ModelCache,
    independently_verified_main_sha: str,
) -> dict:
    result = {
        "id": case["id"],
        "route_strategy": case["route_strategy"],
        "authority_mode": "preview_only",
        "not_an_answer_or_character_knowledge": True,
        "requires_downstream_checks": case["required_checks"],
        "source_prose_not_returned": True,
        "index_calls": 0, "index_utf8_bytes": 0,
        "source_calls": 0, "source_utf8_bytes": 0,
    }
    if case["route_strategy"] in DEFERRED:
        result.update(
            disposition=case["expected_disposition"],
            candidate_count=0,
            fallback_actions=list(DEFERRED[case["route_strategy"]]),
            unmeasured_fallback_cost=True,
        )
        return result

    strategy = case["route_strategy"]
    domain = case["source_domain"]
    if strategy == "heading":
        index_record = next(x for x in heading["sources"] if x["domain"] == domain)
        index_key = ("heading", independently_verified_main_sha, domain,
                     index_record["index_blob_sha"])
        price = index_record["index_bytes"]
        matches = heading_find(
            heading, case["literal_anchor"], domain,
            verified_live_main_sha=independently_verified_main_sha,
        )
    else:
        index_key = ("body", independently_verified_main_sha, "all_seven",
                     "21c934cca9584f0185037a4f7f7bf39d981c251b")
        price = body["index_bytes"]
        matches = body_find(
            body, case["literal_anchor"], domain,
            verified_live_main_sha=independently_verified_main_sha,
        )
    result["index_calls"], result["index_utf8_bytes"] = model_cache.bill(
        index_key, price, is_index=True,
    )
    if len(matches) != case["expected_candidate_count"]:
        raise ContinuityFixtureError(
            f"{case['id']}: source candidate count changed; no inferred repair"
        )
    result["candidate_count"] = len(matches)
    if len(matches) != 1:
        result.update(
            disposition="DISAMBIGUATION_REQUIRED",
            source_route=None,
            selection_policy="never_choose_first_match_automatically",
        )
        return result

    hit = matches[0]
    first_line = hit["heading_line"] if strategy == "heading" else hit["matched_line"]
    if first_line != case["expected_first_read_line"]:
        raise ContinuityFixtureError(f"{case['id']}: pinned source line drifted")
    start, end = hit["suggested_initial_start_line"], hit["suggested_initial_end_line"]
    if strategy == "heading" and end - start + 1 > 12:
        raise ContinuityFixtureError("heading source range exceeds 12 lines")
    if strategy == "body" and end - start + 1 > 5:
        raise ContinuityFixtureError("body source range exceeds 5 lines")
    if not (start <= first_line <= end):
        raise ContinuityFixtureError("source anchor not within proposed read")
    lines = body["_lines"][SOURCE_ORDER.index(domain)]
    content = "".join(lines[start - 1:end])
    if not content:
        raise ContinuityFixtureError("missing source context")
    src_key = (
        "source", independently_verified_main_sha,
        hit["source_path"], hit["source_blob_sha"], start, end,
    )
    result["source_calls"], result["source_utf8_bytes"] = model_cache.bill(
        src_key, len(content.encode("utf-8")), is_index=False,
    )
    result.update(
        disposition="SOURCE_REVIEW_REQUIRED",
        source_route={
            "path": hit["source_path"],
            "blob_sha": hit["source_blob_sha"],
            "pinned_ref": independently_verified_main_sha,
            "line_start": start, "line_end": end,
            "first_matched_line": first_line,
        },
        followup="fetch_live_numbered_file_line_range_then_check_all_required_gates",
    )
    return result


def _accumulate(results: list[dict]) -> dict:
    return {
        "fixture_cases": len(results),
        "unique_source_review_routes": sum(x["disposition"] == "SOURCE_REVIEW_REQUIRED" for x in results),
        "ambiguous_route_cases": sum(x["disposition"] == "DISAMBIGUATION_REQUIRED" for x in results),
        "fallback_cases": sum(x["disposition"] == "FALLBACK_REQUIRED" for x in results),
        "private_knowledge_gate_cases": sum(x["disposition"] == "KNOWLEDGE_REVIEW_FIRST" for x in results),
        "modeled_index_calls": sum(x["index_calls"] for x in results),
        "modeled_index_utf8_bytes": sum(x["index_utf8_bytes"] for x in results),
        "modeled_source_calls": sum(x["source_calls"] for x in results),
        "modeled_source_utf8_bytes": sum(x["source_utf8_bytes"] for x in results),
        "unmeasured_fallback_cases": sum(x.get("unmeasured_fallback_cost", False) for x in results),
    }


def evaluate(
    root: Path = ROOT, independently_verified_main_sha: str | None = None,
) -> dict:
    """No freshness guessing; stale SHA always blocks even a warmed cache."""
    cases = _load_cases(root)
    if independently_verified_main_sha != OBSERVED_MAIN:
        return {
            "status": "BLOCKED_STALE_OR_UNVERIFIED_MAIN",
            "authority_mode": "preview_only",
            "expected_main_sha": OBSERVED_MAIN,
            "provided_verified_main_sha": independently_verified_main_sha,
            "routed_cases": 0,
            "rejected_cases": len(cases),
            "source_routes": [],
            "modeled_index_calls": 0,
            "modeled_source_calls": 0,
            "refresh_plan": REBUILD_ACTIONS,
        }

    heading = validate_heading(root)
    body = validate_body(root)
    if (
        heading["observed_main_sha"] != independently_verified_main_sha
        or body["observed_main_sha"] != independently_verified_main_sha
    ):
        raise ContinuityFixtureError("index snapshots disagree")
    cold_cache = ModelCache()
    cold_results = [
        _simulate_case(c, heading, body, cold_cache, independently_verified_main_sha)
        for c in cases
    ]
    warm_results = [
        _simulate_case(c, heading, body, cold_cache, independently_verified_main_sha)
        for c in cases
    ]
    independently_cold_results = [
        _simulate_case(c, heading, body, ModelCache(), independently_verified_main_sha)
        for c in cases
    ]
    for result, case in zip(cold_results, cases):
        if result["disposition"] != case["expected_disposition"]:
            raise ContinuityFixtureError(f"unexpected disposition: {case['id']}")
    cold = _accumulate(cold_results)
    warm = _accumulate(warm_results)
    unshared = _accumulate(independently_cold_results)
    if (
        cold["unique_source_review_routes"] != 8
        or cold["ambiguous_route_cases"] != 5
        or cold["fallback_cases"] != 4
        or cold["private_knowledge_gate_cases"] != 3
    ):
        raise ContinuityFixtureError("expected routing dispositions drifted")
    return {
        "status": "PASS",
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "observed_main_sha": OBSERVED_MAIN,
        "measurement_type": "modeled_source_content_bytes_not_api_latency_or_tokens",
        "fixture_authoring": "literal_anchor_and_domain_supplied_not_inferred",
        "zero_answer_claims": True,
        "no_knowledge_inference": True,
        "not_included_in_costs": [
            "Live main discovery/check, revalidation of all source/index hashes, manifest and lookup discovery.",
            "Zero-hit fallback source searches, callback/provenance/transcript reads, and knowledge/consent checks.",
            "HTTP/tool wrappers, tokenization, network latency, billing, relevance, RP answer quality.",
        ],
        "cold_session": cold,
        "warm_repeat_same_sha": warm,
        "individually_cold_queries": unshared,
        "cases": cold_results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live-main-sha",
        help="Independently checked current GitHub main SHA; omitted/wrong SHA blocks routes.",
    )
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = evaluate(independently_verified_main_sha=args.live_main_sha)
        if args.summary and result["status"] == "PASS":
            result.pop("cases")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == "PASS" else 2
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
