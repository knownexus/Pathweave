from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.knowledge import (
    KnowledgeAssertion,
    KnowledgeMatrix,
    KnowledgeState,
)


class KnowledgeEffectiveTests(unittest.TestCase):
    def test_effective_payload_exposes_winning_precedence(self):
        matrix = KnowledgeMatrix(
            (
                KnowledgeAssertion(
                    fact_id="KF-X",
                    entity_id="UMBRA",
                    state=KnowledgeState.UNKNOWN,
                    statement="the bell signal",
                    source_path="mirror.md",
                    grounding_sha="a" * 40,
                    precedence=10,
                ),
                KnowledgeAssertion(
                    fact_id="KF-X",
                    entity_id="UMBRA",
                    state=KnowledgeState.KNOWN,
                    statement="the bell signal",
                    source_path="ledger.md",
                    grounding_sha="a" * 40,
                    precedence=100,
                ),
            )
        )
        payload = matrix.as_dict()
        self.assertEqual(len(payload["assertions"]), 2)
        self.assertEqual(
            payload["effective"],
            [
                {
                    "entity_id": "UMBRA",
                    "fact_id": "KF-X",
                    "state": "KNOWN",
                    "precedence": 100,
                }
            ],
        )

    def test_equal_precedence_conflict_is_explicitly_unresolved(self):
        matrix = KnowledgeMatrix(
            (
                KnowledgeAssertion(
                    fact_id="KF-X",
                    entity_id="UMBRA",
                    state=KnowledgeState.KNOWN,
                    statement="x",
                    source_path="one",
                    grounding_sha="a" * 40,
                    precedence=10,
                ),
                KnowledgeAssertion(
                    fact_id="KF-X",
                    entity_id="UMBRA",
                    state=KnowledgeState.UNKNOWN,
                    statement="x",
                    source_path="two",
                    grounding_sha="a" * 40,
                    precedence=10,
                ),
            )
        )
        effective = matrix.as_dict()["effective"]
        self.assertEqual(effective[0]["state"], "UNRESOLVED")
        self.assertEqual(effective[0]["precedence"], 10)


if __name__ == "__main__":
    unittest.main()
