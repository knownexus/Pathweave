from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext
from pathweave_runtime.ledger import pending_story_entries


LEDGER = """# Live ledger

## ALT-CP-20261023-001 — Umbra learns the bell signal
**Status:** PENDING

- Umbra now knows the private bell signal means the exercise is complete.
"""


class PendingPayloadTests(unittest.TestCase):
    def test_pending_story_override_body_travels_with_scene_packet(self):
        entries = pending_story_entries(
            LEDGER,
            source="canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md@fixture",
        )
        self.assertEqual(len(entries), 1)
        self.assertTrue(entries[0].is_story_override_candidate)
        self.assertIn("private bell signal", entries[0].body)

        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Umbra",
            participant_entity_ids=("UMBRA",),
            active_scopes=(),
            pending_story_overrides=entries,
        )
        payload = context.as_dict()
        override = payload["pending_story_overrides"][0]
        self.assertEqual(override["entry_id"], "ALT-CP-20261023-001")
        self.assertIn("private bell signal", override["body"])
        self.assertIn("Status", override["body"])


if __name__ == "__main__":
    unittest.main()
