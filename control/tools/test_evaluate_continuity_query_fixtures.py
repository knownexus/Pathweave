#!/usr/bin/env python3
"""Phase 4c routing, cache and safety regressions (no story answers)."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from evaluate_continuity_query_fixtures import (
    FIXTURES, ROOT, OBSERVED_MAIN, ContinuityFixtureError,
    _load_cases, evaluate,
)


class ContinuityFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = evaluate(ROOT, independently_verified_main_sha=OBSERVED_MAIN)

    def test_twenty_queries_have_pinned_review_only_outcomes(self):
        result = self.result
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["cutover_status"], "BLOCKED")
        self.assertTrue(result["zero_answer_claims"])
        self.assertTrue(result["no_knowledge_inference"])
        self.assertEqual(result["fixture_authoring"], "literal_anchor_and_domain_supplied_not_inferred")
        metrics = result["cold_session"]
        self.assertEqual(metrics["fixture_cases"], 20)
        self.assertEqual(metrics["unique_source_review_routes"], 8)
        self.assertEqual(metrics["ambiguous_route_cases"], 5)
        self.assertEqual(metrics["fallback_cases"], 4)
        self.assertEqual(metrics["private_knowledge_gate_cases"], 3)
        self.assertEqual(metrics["unmeasured_fallback_cases"], 7)
        self.assertTrue(all(c["not_an_answer_or_character_knowledge"]
                            and c["source_prose_not_returned"]
                            and c["authority_mode"] == "preview_only"
                            for c in result["cases"]))

    def test_cache_and_payload_accounting_is_fixed(self):
        result = self.result
        cold = result["cold_session"]
        warm = result["warm_repeat_same_sha"]
        isolated = result["individually_cold_queries"]
        self.assertEqual(cold["modeled_index_calls"], 6)
        self.assertEqual(cold["modeled_index_utf8_bytes"], 49972)
        self.assertEqual(cold["modeled_source_calls"], 8)
        self.assertEqual(cold["modeled_source_utf8_bytes"], 7415)
        self.assertEqual(warm["modeled_index_calls"], 0)
        self.assertEqual(warm["modeled_index_utf8_bytes"], 0)
        self.assertEqual(warm["modeled_source_calls"], 0)
        self.assertEqual(warm["modeled_source_utf8_bytes"], 0)
        self.assertEqual(isolated["modeled_index_calls"], 13)
        self.assertEqual(isolated["modeled_index_utf8_bytes"], 153961)
        self.assertEqual(isolated["modeled_source_calls"], 8)
        self.assertEqual(isolated["modeled_source_utf8_bytes"], 7415)

    def test_exact_source_locators_are_bounded_and_not_disclosures(self):
        routed = [c for c in self.result["cases"]
                  if c["disposition"] == "SOURCE_REVIEW_REQUIRED"]
        self.assertEqual(len(routed), 8)
        for c in routed:
            route = c["source_route"]
            self.assertEqual(route["pinned_ref"], OBSERVED_MAIN)
            self.assertTrue(route["path"].startswith("canons/ASCENDANT/"))
            self.assertGreaterEqual(route["line_start"], 1)
            self.assertGreaterEqual(route["line_end"], route["first_matched_line"])
            self.assertLessEqual(route["line_start"], route["first_matched_line"])
            self.assertLessEqual(route["line_end"] - route["line_start"], 11)
            self.assertEqual(c["source_calls"], 1)
            self.assertIn("canonical_authority", c["requires_downstream_checks"])
            self.assertIn("pending_ledger", c["requires_downstream_checks"])
        abyss = next(c for c in routed if c["id"] == "divine_skill_definition")
        self.assertEqual(abyss["source_route"]["first_matched_line"], 426)
        self.assertIn("knowledge_boundaries", abyss["requires_downstream_checks"])

    def test_ambiguous_queries_never_pick_first_candidate(self):
        cases = [c for c in self.result["cases"]
                 if c["disposition"] == "DISAMBIGUATION_REQUIRED"]
        self.assertEqual(len(cases), 5)
        for c in cases:
            self.assertGreater(c["candidate_count"], 1)
            self.assertIsNone(c["source_route"])
            self.assertEqual(c["source_calls"], 0)
            self.assertEqual(c["selection_policy"], "never_choose_first_match_automatically")

    def test_privacy_and_callback_questions_get_no_source_route(self):
        cases = {c["id"]: c for c in self.result["cases"]}
        for case_id in (
            "private_covenant_knowledge", "villy_private_family_conversation",
            "identity_secret",
        ):
            c = cases[case_id]
            self.assertEqual(c["disposition"], "KNOWLEDGE_REVIEW_FIRST")
            self.assertIn("knowledge_boundaries", c["requires_downstream_checks"])
            self.assertEqual(c["candidate_count"], 0)
            self.assertEqual(c["source_calls"], 0)
            self.assertNotIn("source_route", c)
            self.assertTrue(c["unmeasured_fallback_cost"])
        for case_id in ("journal_reordering_callback", "exact_jake_dialogue"):
            c = cases[case_id]
            self.assertEqual(c["disposition"], "FALLBACK_REQUIRED")
            self.assertIn("exact_transcript", c["requires_downstream_checks"])
            self.assertEqual(c["source_calls"], 0)
            self.assertTrue(any("manifest" in step for step in c["fallback_actions"]))
        self.assertTrue(
            any("live_08" in step for step in cases["retcon_recency"]["fallback_actions"])
        )

    def test_missing_or_moving_main_blocks_every_route(self):
        for sha in (None, "0" * 40, "e" * 40):
            receipt = evaluate(ROOT, independently_verified_main_sha=sha)
            self.assertEqual(receipt["status"], "BLOCKED_STALE_OR_UNVERIFIED_MAIN")
            self.assertEqual(receipt["rejected_cases"], 20)
            self.assertEqual(receipt["routed_cases"], 0)
            self.assertEqual(receipt["source_routes"], [])
            self.assertEqual(receipt["modeled_index_calls"], 0)
            self.assertEqual(receipt["modeled_source_calls"], 0)
            self.assertEqual(len(receipt["refresh_plan"]), 4)
            self.assertNotIn("cases", receipt)

    def test_changed_query_fixture_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest = root / FIXTURES
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / FIXTURES, dest)
            data = json.loads(dest.read_text(encoding="utf-8"))
            data["cases"][0]["can_answer_from_locator"] = True
            dest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ContinuityFixtureError):
                _load_cases(root)


if __name__ == "__main__":
    unittest.main()
