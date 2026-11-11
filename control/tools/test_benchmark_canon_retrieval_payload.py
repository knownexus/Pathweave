#!/usr/bin/env python3
"""Ensure byte-size benchmark is deterministic and does not imply authority."""
from __future__ import annotations
import unittest
from benchmark_canon_retrieval_payload import evaluate
from validate_nonappend_delta_preview import ROOT


class BenchmarkTests(unittest.TestCase):
    def test_all_exact_routes_are_measured_without_claiming_latency(self):
        result = evaluate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["overall"]["routes"], 129)
        self.assertEqual(sum(x["routes"] for x in result["by_domain"].values()), 129)
        self.assertEqual(result["measurement_type"],
                         "exact_UTF8_payload_bytes_not_network_latency_or_tokens")
        self.assertTrue(all(x["full_file_bytes"] >= x["targeted_line_bytes"] >= x["exact_unit_bytes"]
                            for x in result["_measurements"]))

    def test_targeted_baseline_not_automatically_worse_than_preview(self):
        result = evaluate(ROOT)
        self.assertGreater(result["overall"]["preview_larger_than_targeted_routes"], 0)
        self.assertGreaterEqual(result["overall"]["preview_calls_route_known_uncached"], 129)
        self.assertEqual(result["overall"]["targeted_one_call_per_route"], 129)
        self.assertEqual(len(result["_measurements"]), 129)


if __name__ == "__main__":
    unittest.main()
