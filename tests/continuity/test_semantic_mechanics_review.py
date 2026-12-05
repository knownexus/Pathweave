from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext
from pathweave_runtime.critic_json import semantic_review_payload, semantic_review_prompt
from pathweave_runtime.generation import GenerationCandidate
from pathweave_runtime.mechanics import (
    MechanicalFact,
    MechanicalStatus,
    MechanicsRegistry,
)
from pathweave_runtime.validation import DraftContract, MechanicalAssertion


class SemanticMechanicsReviewTests(unittest.TestCase):
    def test_critic_receives_mechanics_and_mechanical_claim_inventory(self):
        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="Academy fixture",
            participants_raw="Phill",
            participant_entity_ids=("PHILL",),
            active_scopes=("academy",),
            mechanics=MechanicsRegistry(
                (
                    MechanicalFact(
                        entity_id="PHILL",
                        field="Combat memories state",
                        value="sealed",
                        status=MechanicalStatus.CURRENT,
                        source_path="fixture/Jake_cover_of_Phill.md",
                        grounding_sha="a" * 40,
                    ),
                )
            ),
        )
        candidate = GenerationCandidate(
            "Phill's combat memories are fully restored.",
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion(
                        "PHILL",
                        "Combat memories state",
                        "restored",
                    ),
                )
            ),
        )

        payload = semantic_review_payload(context, candidate)
        self.assertEqual(payload["mechanics"]["facts"][0]["value"], "sealed")
        self.assertEqual(
            payload["draft_contract"]["mechanical_assertions"][0]["asserted_value"],
            "restored",
        )

        prompt = semantic_review_prompt(context, candidate)
        self.assertIn("status CURRENT", prompt)
        self.assertIn("Do not recalculate missing mechanics", prompt)


if __name__ == "__main__":
    unittest.main()
