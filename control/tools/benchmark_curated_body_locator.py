#!/usr/bin/env python3
"""Measure source-content payload and query fanout for curated body-line locators.

Offline byte arithmetic only. No GitHub timing, billing, tokenizer, semantic
relevance, quality or request-wrapper costs. 'First hit' is a deterministic
measurement fixture, NOT a relevance ranking or story claim.
"""
from __future__ import annotations

import json
import statistics
import sys

from route_curated_canon_body_locator import (
    ROOT, SOURCE_ORDER, WORDS, CONTEXT_RADIUS, validate, audit,
)


class BodyBenchmarkError(ValueError):
    pass


def evaluate(root=ROOT) -> dict:
    receipt = validate(root)
    gap = audit(receipt)
    measurements = []
    total_positive = 0
    total_zero = 0
    for literal, postings in receipt["_terms"]:
        by_domain = {domain: lines for domain, lines in postings}
        for domain, source_id in enumerate(SOURCE_ORDER):
            matches = by_domain.get(domain, [])
            if not matches:
                total_zero += 1
                continue
            total_positive += 1
            # Pick earliest line for byte measurements, with no relevance claim.
            first_line = matches[0]
            lines = receipt["_lines"][domain]
            start = max(1, first_line - CONTEXT_RADIUS)
            end = min(len(lines), first_line + CONTEXT_RADIUS)
            window = "".join(lines[start - 1:end])
            measurements.append({
                "literal_term": literal,
                "domain": source_id,
                "candidate_lines": len(matches),
                "first_candidate_line": first_line,
                "first_context_start_line": start,
                "first_context_end_line": end,
                "first_context_utf8_bytes": len(window.encode("utf-8")),
            })

    if total_positive != gap["pairs_with_literal_line_hits"] or (
        total_positive + total_zero != len(WORDS) * len(SOURCE_ORDER)
    ):
        raise BodyBenchmarkError("domain-term sample mismatch")
    if len(measurements) != 139:
        raise BodyBenchmarkError("pinned 139 positive lexical cases changed")
    window_bytes = sum(x["first_context_utf8_bytes"] for x in measurements)
    cost_once = receipt["index_bytes"] + window_bytes
    cold_repeated = receipt["index_bytes"] * total_positive + window_bytes
    return {
        "status": "PASS",
        "authority_mode": "preview_only",
        "measurement_type": "UTF8_content_bytes_and_modeled_calls_not_live_latency",
        "observed_main_sha": receipt["observed_main_sha"],
        "terms": len(WORDS),
        "domains": len(SOURCE_ORDER),
        "term_domain_queries": len(WORDS) * len(SOURCE_ORDER),
        "positive_queries": total_positive,
        "no_indexed_hit_queries": total_zero,
        "candidate_line_postings": receipt["line_postings"],
        "largest_candidate_line_set": max(m["candidate_lines"] for m in measurements),
        "median_candidate_line_set": statistics.median(m["candidate_lines"] for m in measurements),
        "index_utf8_bytes": receipt["index_bytes"],
        "total_earliest_5line_context_utf8_bytes": window_bytes,
        "median_earliest_context_utf8_bytes": statistics.median(
            m["first_context_utf8_bytes"] for m in measurements
        ),
        "index_once_batch_plus_one_context_per_positive_utf8_bytes": cost_once,
        "index_each_positive_query_plus_one_context_utf8_bytes": cold_repeated,
        "known_line_calls_for_all_positive_cases": total_positive,
        "shared_index_plus_line_calls": 1 + total_positive,
        "separately_cold_index_plus_line_calls": 2 * total_positive,
        "assumptions": [
            "First candidate only, by physical document/line order. This is NOT relevance ranking.",
            "One whole curated index (15,750 bytes) fetched on a cache miss, not per matched term in a shared-cache batch.",
            "One up-to-five-line source read at the pinned SHA per positive domain-term pair.",
            "Independently checking live main and source blob, discovering the index, HTTP/tool wrappers, validation, and 43 zero-hit fallbacks are EXCLUDED.",
            "No real GitHub response latency, user tokenization, model success, hidden-knowledge checks, or semantic recall are measured.",
            "Preview-only: the existing numbered source + higher-authority rules govern any story use.",
        ],
        "_measurements": measurements,
    }


def main() -> int:
    try:
        result = evaluate()
        result.pop("_measurements")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (BodyBenchmarkError, OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
