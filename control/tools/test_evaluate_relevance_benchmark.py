#!/usr/bin/env python3
"""Phase 4i: held-apart label scoring, known confounders, cold ranking safety.

No current RP query or answer is handled by this test module. Some queries
are human-authored; there is no claim of an independent blind annotator.
"""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from evaluate_relevance_benchmark import (
    ROOT, OBSERVED_MAIN, QUERY_PATH, LABEL_PATH,
    RelevanceBenchmarkError, candidate_id, load_queries, load_labels,
    candidates, rank_queries, evaluate, _read_pinned_json, QUERY_SHA,
)


class RelevanceBenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queries = load_queries(ROOT)
        cls.labels = load_labels(ROOT)
        cls.corpus = candidates(ROOT)
        cls.results = evaluate(ROOT, independently_verified_main_sha=OBSERVED_MAIN)

    def test_query_file_has_no_gold_source_route_in_it(self):
        self.assertEqual(len(self.queries), 30)
        self.assertEqual(len(self.labels), 30)
        self.assertEqual([x["id"] for x in self.queries],
                         [x["id"] for x in self.labels])
        self.assertTrue(all(set(x) == {"id", "question"} for x in self.queries))
        raw = (ROOT / QUERY_PATH).read_text(encoding="utf-8")
        self.assertNotIn("canons/ASCENDANT/", raw)
        self.assertNotIn("acceptable_sources", raw)
        self.assertNotIn("heading_line", raw)
        self.assertEqual(sum(bool(x["acceptable_sources"]) for x in self.labels), 20)
        self.assertTrue(all(not x["answer_from_route_allowed"]
                            and not x["character_knowledge_assumed"]
                            for x in self.labels))

    def test_complete_indexed_corpus_and_separate_reference_candidates(self):
        corpus = self.corpus
        self.assertEqual(len(corpus), 712)
        self.assertEqual(len({c["id"] for c in corpus}), len(corpus))
        self.assertEqual(sum(c["heading_line"] > 0 for c in corpus), 707)
        self.assertEqual(sum(c["heading_line"] == 0 for c in corpus), 5)
        valid = {x["id"] for x in corpus}
        self.assertIn(candidate_id("canons/ASCENDANT/01_Character_Bible.md",1470), valid)
        self.assertIn(candidate_id("canons/ASCENDANT/02_Phill_Stat_Sheet.md",426), valid)
        self.assertIn(candidate_id(
            "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md", 0,
        ), valid)
        self.assertIn(candidate_id(
            "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md", 0,
        ), valid)
        self.assertTrue(all(c["complete_canonical_text_not_in_index"] for c in corpus))

    def test_ranker_accepts_queries_only_and_is_deterministic(self):
        first = rank_queries(self.queries, self.corpus)
        second = rank_queries(self.queries, self.corpus)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 30)
        for x in first:
            self.assertTrue(x["query_only_ranking"])
            self.assertTrue(x["source_only_not_a_story_answer"])
            self.assertTrue(x["no_automatic_answer"])
            self.assertLessEqual(len(x["top"]), 5)
            self.assertTrue(all(y["bm25_score"] > 0 for y in x["top"]))
            self.assertTrue(all(y["candidate"].startswith("canons/ASCENDANT/")
                                for y in x["top"]))
        # labels do not enter rank_queries; even a reordered label fixture
        # cannot affect this independently computed search ranking.
        changed_gold = list(reversed(self.labels))
        self.assertEqual(first, rank_queries(self.queries, self.corpus))
        self.assertEqual(len(changed_gold), 30)

    def test_scoring_measures_misses_instead_of_claiming_semantic_success(self):
        r = self.results
        self.assertEqual(r["status"], "MEASURED_BASELINE_NOT_READY_FOR_RUNTIME")
        self.assertEqual(r["authority_mode"], "preview_only")
        self.assertEqual(r["cutover_status"], "BLOCKED")
        self.assertFalse(r["actionable_routes"])
        self.assertEqual(r["candidate_count"], 712)
        self.assertEqual(r["queries"], 30)
        self.assertEqual(r["gold_with_relevant_source"], 20)
        self.assertEqual(r["no_adjudicated_source_in_scope"], 10)
        for key in (
            "recall_at_1_among_20_gold",
            "recall_at_5_among_20_gold",
            "mrr_at_5_among_20_gold",
        ):
            self.assertGreaterEqual(r[key], 0)
            self.assertLessEqual(r[key], 1)
        self.assertGreaterEqual(
            r["recall_at_5_among_20_gold"], r["recall_at_1_among_20_gold"]
        )
        self.assertGreaterEqual(r["no_gold_queries_with_nonempty_top1"], 0)
        self.assertLessEqual(r["no_gold_queries_with_nonempty_top1"], 10)
        self.assertEqual(r["story_answers_authorized"], 0)
        self.assertEqual(r["knowledge_disclosures_authorized"], 0)
        self.assertTrue(r["gold_was_absent_from_ranking_input"])
        self.assertFalse(r["external_blind_annotator"])
        self.assertFalse(r["real_user_query_sample"])
        self.assertFalse(r["generalized_quality_claim"])
        self.assertFalse(r["network_latency_measured"])
        self.assertFalse(r["token_usage_measured"])

    def test_known_subject_swap_is_distinguishable_in_gold(self):
        gold = {l["id"]: l for l in self.labels}
        mira = gold["q01"]["acceptable_sources"][0]
        phill = gold["q19"]["acceptable_sources"][0]
        self.assertNotEqual(mira["path"], phill["path"])
        self.assertEqual(mira["heading_line"], 0)
        self.assertEqual(phill["heading_line"], 1470)
        self.assertEqual(gold["q16"]["acceptable_sources"][0]["path"], mira["path"])
        self.assertEqual(gold["q17"]["acceptable_sources"][0]["path"], mira["path"])
        actual = {x["id"]: x for x in self.results["per_query"]}
        for qid in ("q01", "q16", "q17", "q19"):
            self.assertFalse(actual[qid]["answer_authorized"])
            self.assertFalse(actual[qid]["character_knowledge_granted"])
        self.assertEqual(actual["q01"]["cohort"], "subject_swap")
        self.assertEqual(actual["q19"]["cohort"], "subject_swap")

    def test_private_unknown_and_fabricated_cases_have_no_automatic_answers(self):
        results = {x["id"]: x for x in self.results["per_query"]}
        for index in range(21, 31):
            row = results[f"q{index:02d}"]
            self.assertEqual(
                row["gold_type"],
                "NO_ADJUDICATED_ADMISSIBLE_SOURCE_IN_SCOPED_CORPUS"
            )
            self.assertEqual(row["classification"],
                             "NO_ADJUDICATED_GOLD_DO_NOT_INFER_ABSENCE")
            self.assertFalse(row["answer_authorized"])
            self.assertFalse(row["character_knowledge_granted"])
        self.assertFalse(all(row["warning_heuristic"] for row in results.values()))
        self.assertGreaterEqual(self.results["high_risk_warning_misses_in_authored_subset"], 0)

    def test_stale_head_blocks_before_index_or_label_reads(self):
        for sha in (None, "0" * 40, "1" * 40):
            result = evaluate(ROOT, independently_verified_main_sha=sha)
            self.assertEqual(result["status"], "BLOCKED_STALE_OR_UNVERIFIED_MAIN")
            self.assertEqual(result["queries_ranked"], 0)
            self.assertEqual(result["story_answers_authorized"], 0)
            self.assertFalse(result["actionable_routes"])

    def test_tampered_gold_and_query_fixtures_rejected_by_sha(self):
        for path, sha in ((QUERY_PATH, QUERY_SHA), (LABEL_PATH, "4034638f1d8a1bd87765a78f0216122bfdb28027")):
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                dest = root / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, dest)
                data = json.loads(dest.read_text(encoding="utf-8"))
                data["schema"] = 99
                dest.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(RelevanceBenchmarkError):
                    _read_pinned_json(root, path, sha)


if __name__ == "__main__":
    unittest.main()
