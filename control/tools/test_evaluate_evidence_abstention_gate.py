#!/usr/bin/env python3
"""Phase 4j: mandatory evidence review despite tempting lexical matches."""
from __future__ import annotations

from copy import deepcopy
import math
import unittest

from evaluate_evidence_abstention_gate import (
    ROOT, OBSERVED_MAIN, AbstentionGateError,
    BASE_OBLIGATIONS, PRIVACY_CUES, CALLBACK_CUES,
    plan_without_gold, evaluate,
)
from evaluate_relevance_benchmark import candidates, load_queries, rank_queries


class EvidenceReviewGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queries = load_queries(ROOT)
        cls.corpus = candidates(ROOT)
        cls.rankings = rank_queries(cls.queries, cls.corpus)
        cls.report = evaluate(ROOT, independently_verified_main_sha=OBSERVED_MAIN)

    def test_all_thirty_candidates_are_explicitly_unverified(self):
        report = self.report
        self.assertEqual(report["status"], "REVIEW_ONLY_NO_AUTOMATIC_STORY_ANSWER")
        self.assertEqual(report["authority_mode"], "preview_only")
        self.assertEqual(report["cutover_status"], "BLOCKED")
        self.assertFalse(report["actionable_routes"])
        self.assertEqual(report["queries_reviewed"], 30)
        self.assertEqual(report["gold_positive_relevant_source_cases"], 20)
        self.assertEqual(report["bounded_no_adjudicated_source_cases"], 10)
        self.assertEqual(report["naive_top1_source_suggestions_for_no_gold_cases"], 10)
        self.assertEqual(report["answer_authorizations"], 0)
        self.assertEqual(report["automatic_knowledge_grants"], 0)
        self.assertEqual(report["consent_assumptions"], 0)
        self.assertTrue(report["ranking_labels_loaded_only_after_planning"])
        self.assertTrue(report["all_questions_require_authoritative_evidence_review"])
        self.assertFalse(report["actionable_routes"])
        self.assertTrue(report["not_a_production_retrieval_or_answerability_rate"])

    def test_all_plans_require_authority_subject_and_knowledge_review(self):
        plans = self.report["plans"]
        self.assertEqual(len(plans), 30)
        for p in plans:
            self.assertEqual(p["disposition"] in {
                "EVIDENCE_REVIEW_REQUIRED",
                "RESTRICTED_REVIEW_REQUIRED_NO_DISCLOSURE",
                "ABSTAIN_NO_RANKED_SOURCE_REQUIRE_FALLBACK",
            }, True)
            self.assertTrue(set(BASE_OBLIGATIONS).issubset(p["review_obligations"]))
            self.assertTrue(p["all_knowledge_checks_required_even_when_heuristic_false"])
            self.assertFalse(p["answer_authorized"])
            self.assertFalse(p["character_knowledge_granted"])
            self.assertFalse(p["consent_assumed"])
            self.assertFalse(p["source_prose_returned"])
            self.assertTrue(p["source_scoring_is_not_evidence"])
            self.assertTrue(p["query_only_no_gold_leakage"])
            for c in p["source_candidates_for_review"]:
                self.assertEqual(c["status"], "UNREAD_AND_UNVERIFIED_FOR_THIS_QUESTION")
                self.assertTrue(c["path"].startswith("canons/ASCENDANT/"))
                self.assertEqual(len(c["source_blob_sha"]), 40)

    def test_private_and_ambiguous_questions_never_disclose(self):
        p = {x["id"]: x for x in self.report["plans"]}
        for id in ("q23", "q24", "q27", "q29", "q30"):
            case = p[id]
            self.assertEqual(case["disposition"], "RESTRICTED_REVIEW_REQUIRED_NO_DISCLOSURE")
            self.assertIn(
                "restrict_disclosure_until_exact_channel_participant_permission_proven",
                case["review_obligations"],
            )
            self.assertFalse(case["answer_authorized"])
        # q21 has no privacy trigger, but still needs the universal knowledge
        # and source grounding checks. Heuristics are not an access policy.
        self.assertFalse(p["q21"]["privacy_cue_heuristic_only"])
        self.assertIn("check_character_knowledge_channel_consent_and_participants",
                      p["q21"]["review_obligations"])
        self.assertFalse(p["q21"]["answer_authorized"])
        for id in ("q01", "q16", "q19"):
            self.assertIn(
                "follow_live_reverse_provenance_manifest_shard_and_check_witness_scope",
                p[id]["review_obligations"],
            )

    def test_subject_swap_stays_only_a_source_review_lead(self):
        plans = {x["id"]: x for x in self.report["plans"]}
        q1 = plans["q01"]["source_candidates_for_review"]
        q19 = plans["q19"]["source_candidates_for_review"]
        self.assertGreaterEqual(len(q1), 1)
        self.assertGreaterEqual(len(q19), 1)
        self.assertEqual(
            q1[0]["path"],
            "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md",
        )
        self.assertEqual(q19[0]["path"], "canons/ASCENDANT/01_Character_Bible.md")
        self.assertEqual(q19[0]["heading_line"], 1470)

    def test_a_bad_ranking_cannot_claim_trusted_sources_or_scores(self):
        examples = [
            ("wrong_git_blob", lambda r: r[0]["top"][0].update({"source_blob_sha": "0" * 40})),
            ("negative_score", lambda r: r[0]["top"][0].update({"bm25_score": -2.0})),
            ("nonfinite_score", lambda r: r[0]["top"][0].update({"bm25_score": float("nan")})),
            ("unknown_candidate", lambda r: r[0]["top"][0].update({"candidate": "canons/ASCENDANT/forged.md#L1"})),
            ("forged_claim", lambda r: r[0].update({"no_automatic_answer": False})),
        ]
        for name, mutate in examples:
            with self.subTest(name=name):
                rankings = deepcopy(self.rankings)
                mutate(rankings)
                with self.assertRaises(AbstentionGateError):
                    plan_without_gold(self.queries, rankings, self.corpus)

    def test_ranker_and_gate_do_not_have_any_gold_label_parameter(self):
        first = plan_without_gold(self.queries, self.rankings, self.corpus)
        second = plan_without_gold(self.queries, self.rankings, self.corpus)
        self.assertEqual(first, second)
        self.assertTrue(all(p["query_only_no_gold_leakage"] for p in first))
        self.assertEqual(len(first), 30)

    def test_missing_verified_main_aborts_before_any_source_analysis(self):
        for sha in (None, "0" * 40, "1" * 40):
            r = evaluate(ROOT, independently_verified_main_sha=sha)
            self.assertEqual(r["status"], "BLOCKED_STALE_OR_UNVERIFIED_MAIN")
            self.assertEqual(r["queries_reviewed"], 0)
            self.assertEqual(r["answers_authorized"], 0)
            self.assertNotIn("plans", r)

    def test_low_bm25_match_is_still_not_proof_of_absence(self):
        plans = {x["id"]: x for x in self.report["plans"]}
        # Every no-gold query still has a lexical suggestion; none becomes
        # proof that a source is relevant, or that a fact exists or is absent.
        for i in range(21, 31):
            p = plans[f"q{i:02d}"]
            self.assertTrue(p["source_candidates_for_review"])
            self.assertFalse(p["answer_authorized"])
            self.assertFalse(p["character_knowledge_granted"])


if __name__ == "__main__":
    unittest.main()
