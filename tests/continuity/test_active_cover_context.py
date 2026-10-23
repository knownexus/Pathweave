from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.critic_json import semantic_review_payload
from pathweave_runtime.generation import GenerationCandidate
from pathweave_runtime.validation import DraftContract


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

INDEX = """# Character sheets
- `current/Phill_Character_Sheet.md`
"""

COVERS = """| Cover | Worn by | Room | Record |
|---|---|---|---|
| **Jake** | **Phill** (memory-restricted) — **not** Jake Thayne | 214 | x |
"""

PHILL = """# Phill
## Portrayal
Phill remains technically curious and socially warm.
## Knowledge boundaries
- Knows his ordinary relationships.
"""

COVER = """# Cover record — Jake = Phill

## Current status — latest
- Supersedes the older knowledge guard below. The wearer knows his real name is Phill, that Jake is an alias, and all four real identities.
- His combat memories, instincts and techniques remain sealed.
- Narration may now use "Phill"; Academy dialogue still uses "Jake".

## 1. Who wears it
- STALE_GUARD: the wearer does not know Jake is an alias.

## 2. Cover presentation
- Academy dialogue still uses Jake.
- Friendly crafter presentation.

## 4. Cover-name relationships
- Vi is his established girlfriend under the cover framing.

## 5. Who knows the truth
- STALE_TRUTH_SECTION: Jake does not know the real identities.

## 6. Bleedover guards
- Narration in his presence uses Jake, Vi, Charlie, Eli; never imply he knows real identities.
- Do not restore sealed combat history merely because the real person is Phill.
- Do not treat Jake as a separate person.

## 7. First instruction day
- HISTORICAL_DETAIL_NOT_SELECTED.
"""


class FakeSnapshot:
    def __init__(self, location: str):
        self.sha = "c" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": (
                f"# State\n\n**When/where:** {location}\n**Who:** Phill.\n"
            ),
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
            "canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md": PHILL,
            "canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md": COVERS,
            "canons/ASCENDANT/character_sheets/covers/Jake_cover_of_Phill.md": COVER,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class ActiveCoverContextTests(unittest.TestCase):
    def test_academy_bundle_layers_current_cover_on_real_person_mirror(self):
        context = SceneContextCompiler(
            CanonAccess.resolve(FakeSnapshot("Court Academy, corridor."))
        ).compile()
        bundle = next(item for item in context.character_bundles if item.entity_id == "PHILL")
        self.assertEqual(bundle.active_aliases, ("Jake",))
        by_authority = {source.authority: source for source in bundle.source_excerpts}
        self.assertIn("current_character_mirror", by_authority)
        self.assertIn("active_cover_record", by_authority)

        cover = by_authority["active_cover_record"].text
        self.assertIn("## Current status", cover)
        self.assertIn("## 2. Cover presentation", cover)
        self.assertIn("## 4. Cover-name relationships", cover)
        self.assertIn("## 6. Bleedover guards", cover)
        self.assertIn("knows his real name is Phill", cover)
        self.assertIn('Narration may now use "Phill"', cover)
        self.assertNotIn("STALE_GUARD", cover)
        self.assertNotIn("STALE_TRUTH_SECTION", cover)
        self.assertNotIn("HISTORICAL_DETAIL_NOT_SELECTED", cover)
        self.assertNotIn("Narration in his presence uses Jake", cover)
        self.assertNotIn("never imply he knows real identities", cover)
        self.assertIn("Do not restore sealed combat history", cover)
        self.assertIn("Do not treat Jake as a separate person", cover)

        self.assertTrue(
            any("separate person" in rule for rule in bundle.anti_drift)
        )
        self.assertFalse(
            any("never imply he knows real identities" in rule for rule in bundle.anti_drift)
        )
        self.assertEqual(
            context.mechanics.fact("PHILL", "Combat memories state").value,
            "sealed",
        )
        self.assertEqual(
            context.mechanics.fact("PHILL", "Combat instincts state").value,
            "sealed",
        )
        self.assertEqual(
            context.mechanics.fact("PHILL", "Combat techniques state").value,
            "sealed",
        )

    def test_cover_record_is_not_loaded_outside_active_academy_scope(self):
        context = SceneContextCompiler(
            CanonAccess.resolve(FakeSnapshot("Nevermore, private lounge."))
        ).compile()
        bundle = next(item for item in context.character_bundles if item.entity_id == "PHILL")
        self.assertFalse(
            any(source.authority == "active_cover_record" for source in bundle.source_excerpts)
        )
        self.assertEqual(bundle.active_aliases, ())
        self.assertIsNone(context.mechanics.fact("PHILL", "Combat memories state"))
        self.assertIsNone(context.mechanics.fact("PHILL", "Combat instincts state"))
        self.assertIsNone(context.mechanics.fact("PHILL", "Combat techniques state"))

    def test_semantic_critic_receives_currentized_active_cover_layer(self):
        context = SceneContextCompiler(
            CanonAccess.resolve(FakeSnapshot("Academy grounds."))
        ).compile()
        payload = semantic_review_payload(
            context,
            GenerationCandidate("Jake remembers all of his sealed combat history.", DraftContract()),
        )
        phill = next(item for item in payload["characters"] if item["entity_id"] == "PHILL")
        cover = phill["active_cover_record"][0]
        self.assertIn(
            "combat memories, instincts and techniques remain sealed",
            cover,
        )
        self.assertIn('Narration may now use "Phill"', cover)
        self.assertNotIn("STALE_GUARD", cover)
        self.assertNotIn("never imply he knows real identities", cover)


if __name__ == "__main__":
    unittest.main()
