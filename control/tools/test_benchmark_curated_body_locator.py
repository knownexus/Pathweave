#!/usr/bin/env python3
"""Pin the source-byte/fanout tradeoffs of Phase 4b body discovery."""
from __future__ import annotations

import unittest

from benchmark_curated_body_locator import evaluate
from route_curated_canon_body_locator import ROOT


class BodyBenchmarkTests(unittest.TestCase):
    def test_balanced_query_probe_with_exact_fixed_totals(self):
        result = evaluate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["measurement_type"], "UTF8_content_bytes_and_modeled_calls_not_live_latency")
        self.assertEqual(result["term_domain_queries"], 182)
        self.assertEqual(result["positive_queries"], 139)
        self.assertEqual(result["no_indexed_hit_queries"], 43)
        self.assertEqual(result["candidate_line_postings"], 3380)
        self.assertEqual(result["largest_candidate_line_set"], 235)
        self.assertEqual(result["median_candidate_line_set"], 8)
        self.assertEqual(result["index_utf8_bytes"], 15750)
        self.assertEqual(result["total_earliest_5line_context_utf8_bytes"], 177540)
        self.assertEqual(result["median_earliest_context_utf8_bytes"], 1083)
        self.assertEqual(result["index_once_batch_plus_one_context_per_positive_utf8_bytes"], 193290)
        self.assertEqual(result["index_each_positive_query_plus_one_context_utf8_bytes"], 2366790)
        self.assertEqual(result["known_line_calls_for_all_positive_cases"], 139)
        self.assertEqual(result["shared_index_plus_line_calls"], 140)
        self.assertEqual(result["separately_cold_index_plus_line_calls"], 278)
        self.assertEqual(len(result["_measurements"]), 139)

    def test_measured_line_range_is_small_and_never_a_fact_claim(self):
        result = evaluate(ROOT)
        for m in result["_measurements"]:
            self.assertGreater(m["candidate_lines"], 0)
            self.assertGreater(m["first_context_utf8_bytes"], 0)
            self.assertLessEqual(m["first_context_end_line"] - m["first_context_start_line"], 4)
            self.assertLessEqual(m["first_context_start_line"], m["first_candidate_line"])
            self.assertGreaterEqual(m["first_context_end_line"], m["first_candidate_line"])
        self.assertTrue(any(m["literal_term"] == "Price of Severance"
                            for m in result["_measurements"]))


if __name__ == "__main__":
    unittest.main()
