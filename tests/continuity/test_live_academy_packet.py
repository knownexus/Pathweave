from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess, GitSnapshot
from pathweave_runtime.context import SceneContextCompiler


class LiveAcademyPacketTests(unittest.TestCase):
    """Regression checks against the actual pinned ASCENDANT Academy corpus."""

    @classmethod
    def setUpClass(cls):
        snapshot = GitSnapshot.from_ref(ROOT, "HEAD")
        cls.context = SceneContextCompiler(
            CanonAccess.resolve(snapshot, "ASCENDANT")
        ).compile()

    def test_live_scene_is_academy_and_resolves_four_real_people(self):
        self.assertIn("academy", self.context.active_scopes)
        self.assertEqual(
            set(self.context.participant_entity_ids),
            {"PHILL", "UMBRA", "JAKE_THAYNE", "CALEB_THAYNE"},
        )

    def test_phill_cover_packet_keeps_current_identity_state_and_drops_stale_bleedover(self):
        bundle = next(
            item for item in self.context.character_bundles if item.entity_id == "PHILL"
        )
        cover_sources = [
            source
            for source in bundle.source_excerpts
            if source.authority == "active_cover_record"
        ]
        self.assertEqual(len(cover_sources), 1)
        cover = cover_sources[0].text

        self.assertIn("wearer knows his real name is Phill", cover)
        self.assertIn("all four real identities", cover)
        self.assertIn('Narration may now use "Phill"', cover)
        self.assertIn(
            "combat memories, instincts and techniques remain sealed",
            cover,
        )

        self.assertNotIn("Narration in his presence uses Jake", cover)
        self.assertNotIn("never imply he knows real identities", cover)
        self.assertFalse(
            any(
                "never imply he knows real identities" in rule.casefold()
                for rule in bundle.anti_drift
            )
        )

    def test_live_current_state_and_cover_mechanics_agree_on_sealed_combat(self):
        state = self.context.current_state_source.text
        self.assertIn(
            "combat memories, instincts and techniques **remain sealed**",
            state,
        )
        for field in (
            "Combat memories state",
            "Combat instincts state",
            "Combat techniques state",
        ):
            fact = self.context.mechanics.fact("PHILL", field)
            self.assertIsNotNone(fact)
            self.assertEqual(fact.value, "sealed")


if __name__ == "__main__":
    unittest.main()
