from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext
from pathweave_runtime.critic_json import semantic_review_payload, semantic_review_prompt
from pathweave_runtime.generation import GenerationCandidate
from pathweave_runtime.ledger import LedgerEntry
from pathweave_runtime.validation import DraftContract


class PendingCriticTests(unittest.TestCase):
    def test_global_pending_override_body_is_visible_to_semantic_critic(self):
        pending = LedgerEntry(
            entry_id="ALT-CP-20261023-777",
            title="Umbra learns the bell signal",
            status="PENDING",
            body="Umbra now knows that three short bells mean the exercise is complete.",
            kind="checkpoint",
            source="canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md@fixture",
        )
        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Umbra",
            participant_entity_ids=("UMBRA",),
            active_scopes=(),
            pending_story_overrides=(pending,),
        )
        candidate = GenerationCandidate(
            "Umbra recognizes the three-bell completion signal.",
            DraftContract(),
        )

        payload = semantic_review_payload(context, candidate)
        self.assertEqual(len(payload["pending_story_overrides"]), 1)
        override = payload["pending_story_overrides"][0]
        self.assertEqual(override["entry_id"], "ALT-CP-20261023-777")
        self.assertIn("three short bells", override["body"])

        prompt = json.loads(semantic_review_prompt(context, candidate))
        self.assertTrue(
            any("PENDING story overrides" in rule for rule in prompt["rules"])
        )
        self.assertIn(
            "three short bells",
            prompt["runtime"]["pending_story_overrides"][0]["body"],
        )


if __name__ == "__main__":
    unittest.main()
