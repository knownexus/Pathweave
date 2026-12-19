from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext, SessionTurn
from pathweave_runtime.critic_json import semantic_review_prompt
from pathweave_runtime.generation import GenerationCandidate
from pathweave_runtime.validation import DraftContract


class SemanticTailReviewTests(unittest.TestCase):
    def test_critic_prompt_evaluates_multi_turn_drift_patterns(self):
        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Phill, Jake",
            participant_entity_ids=("PHILL", "JAKE_THAYNE"),
            active_scopes=(),
            session_tail=(
                SessionTurn("assistant", 'Jake: "Oh great, another disaster."'),
                SessionTurn("assistant", 'Jake: "Fantastic. Love that for us."'),
                SessionTurn("assistant", 'Jake: "Sure, why not make it worse?"'),
                SessionTurn("assistant", 'Jake: "I hate all of you."'),
            ),
        )
        candidate = GenerationCandidate(
            'Jake: "Brilliant. Another thing to complain about."',
            DraftContract(),
        )
        payload = json.loads(semantic_review_prompt(context, candidate))
        rules = "\n".join(payload["rules"])
        self.assertIn("across session_tail plus draft", rules)
        self.assertIn("repeated one-note pattern", rules)
        self.assertEqual(len(payload["runtime"]["session_tail"]), 4)
        self.assertEqual(
            payload["runtime"]["draft_text"],
            'Jake: "Brilliant. Another thing to complain about."',
        )


if __name__ == "__main__":
    unittest.main()
