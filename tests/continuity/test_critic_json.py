from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext, SessionTurn
from pathweave_runtime.critic import SemanticCategory
from pathweave_runtime.critic_json import (
    JsonSemanticCritic,
    parse_semantic_review,
    semantic_review_prompt,
)
from pathweave_runtime.evals import load_drift_cases
from pathweave_runtime.generation import GenerationCandidate
from pathweave_runtime.validation import DraftContract, KnowledgeUse


class CriticJsonTests(unittest.TestCase):
    def setUp(self):
        self.context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Phill, Umbra",
            participant_entity_ids=("PHILL", "UMBRA"),
            active_scopes=(),
            session_tail=(
                SessionTurn(
                    "user",
                    "((Correction: Umbra already knows Phill's fox association.))",
                ),
            ),
            global_anti_drift=("Do not make Umbra rediscover known relationship facts.",),
        )
        self.candidate = GenerationCandidate(
            "Umbra asks Phill the same established preference again.",
            DraftContract(
                knowledge_uses=(
                    KnowledgeUse(
                        "UMBRA",
                        "KQ-FOX",
                        query="Phill's established fox association",
                    ),
                )
            ),
        )

    def test_prompt_requests_review_not_rewrite_and_contains_runtime(self):
        payload = json.loads(semantic_review_prompt(self.context, self.candidate))
        self.assertEqual(payload["task"], "Pathweave semantic continuity review")
        self.assertIn("KNOWN_INFORMATION_REASK", payload["allowed_categories"])
        self.assertEqual(payload["runtime"]["grounding_sha"], "a" * 40)
        self.assertEqual(payload["runtime"]["draft_text"], self.candidate.text)
        self.assertEqual(
            payload["runtime"]["draft_contract"]["knowledge_uses"][0]["query"],
            "Phill's established fox association",
        )
        self.assertEqual(
            payload["runtime"]["session_tail"],
            [
                {
                    "role": "user",
                    "text": "((Correction: Umbra already knows Phill's fox association.))",
                }
            ],
        )
        self.assertTrue(any("do not rewrite" in rule.casefold() for rule in payload["rules"]))
        self.assertTrue(any("session_tail" in rule for rule in payload["rules"]))
        self.assertTrue(
            any(
                "unsupported_invention" in rule.casefold()
                and "capability" in rule.casefold()
                for rule in payload["rules"]
            )
        )

    def test_valid_json_maps_to_semantic_report(self):
        report = parse_semantic_review(
            json.dumps(
                {
                    "issues": [
                        {
                            "category": "KNOWN_INFORMATION_REASK",
                            "message": "Umbra already knows this fact.",
                            "entity_id": "UMBRA",
                        }
                    ]
                }
            )
        )
        self.assertFalse(report.passed)
        self.assertEqual(report.issues[0].category, SemanticCategory.KNOWN_INFORMATION_REASK)

    def test_malformed_critic_output_fails_closed(self):
        report = parse_semantic_review("not json")
        self.assertFalse(report.passed)
        self.assertEqual(report.issues[0].category, SemanticCategory.CRITIC_FAILURE)

    def test_adapter_uses_strict_parser(self):
        critic = JsonSemanticCritic(lambda prompt: '{"issues":[]}')
        self.assertTrue(critic.review(self.context, self.candidate).passed)


class DriftEvalSchemaTests(unittest.TestCase):
    def test_historical_corpus_loads_with_expected_failure_families(self):
        cases = load_drift_cases(
            ROOT / "tests" / "continuity" / "cases" / "historical_drift.json"
        )
        self.assertGreaterEqual(len(cases), 7)
        self.assertIn("DRIFT-007", {case.case_id for case in cases})
        categories = {
            category
            for case in cases
            for category in case.expected_categories
        }
        self.assertIn(SemanticCategory.KNOWN_INFORMATION_REASK, categories)
        self.assertIn(SemanticCategory.VOICE_CARICATURE, categories)
        self.assertIn(SemanticCategory.RELATIONSHIP_REGRESSION, categories)
        self.assertIn(SemanticCategory.IMPLIED_KNOWLEDGE_LEAK, categories)
        self.assertIn(SemanticCategory.UNSUPPORTED_INVENTION, categories)

    def test_loader_rejects_duplicate_ids(self):
        payload = {
            "cases": [
                {
                    "id": "X",
                    "title": "one",
                    "description": "d",
                    "expected_categories": ["CHARACTER_DRIFT"],
                    "authority_hints": [],
                    "failure_example": "bad",
                    "corrected_behavior": "good",
                    "corrected_example": "good example",
                },
                {
                    "id": "X",
                    "title": "two",
                    "description": "d",
                    "expected_categories": ["CHARACTER_DRIFT"],
                    "authority_hints": [],
                    "failure_example": "bad",
                    "corrected_behavior": "good",
                    "corrected_example": "good example",
                },
            ]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cases.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_drift_cases(path)


if __name__ == "__main__":
    unittest.main()
