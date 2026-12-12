from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.entities import academy_cover_graph, character_index_graph


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

INDEX = """# Character Sheets — Index

## Current live mirrors
- `current/Phill_Character_Sheet.md`
- `current/Jake_Thayne_Character_Sheet.md`
- `current/Nevermore_Eve_Character_Sheet.md`
- `current/Goddess_Artemis_Character_Sheet.md`
- `current/Mira_Character_Sheet.md`
- `current/Umbra_Character_Sheet.md`
- `current/Caleb_Thayne_Character_Sheet.md`

## Base / long-form sheets
- Blue_Character_Sheet.md
- Sylphie_Character_Sheet.md
"""

COVERS = """| Cover | Worn by | Room | Record |
|---|---|---|---|
| **Jake** | **Phill** (memory-restricted) — **not** Jake Thayne | 214 | x |
| **Vi / Vierna** | Umbra | 217 | x |
| **Charlie** | Jake Thayne | 211 | x |
| **Eli / Elias** | Caleb Thayne | 219 | x |
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "d" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class GeneralEntityTests(unittest.TestCase):
    def test_base_graph_discovers_current_and_long_form_people(self):
        graph = character_index_graph(INDEX, source="fixture")
        self.assertEqual(graph.person_id("Mira"), "MIRA")
        self.assertEqual(graph.person_id("Eve"), "NEVERMORE_EVE")
        self.assertEqual(graph.person_id("Nevermore"), "NEVERMORE_EVE")
        self.assertEqual(graph.person_id("Artemis"), "GODDESS_ARTEMIS")
        self.assertEqual(graph.person_id("Jake"), "JAKE_THAYNE")
        self.assertEqual(graph.person_id("Blue"), "BLUE")

    def test_academy_scope_overrides_global_jake_without_ambiguity(self):
        graph = character_index_graph(INDEX, source="fixture")
        academy_cover_graph(COVERS, source="fixture-covers", base=graph)
        self.assertEqual(graph.person_id("Jake"), "JAKE_THAYNE")
        self.assertEqual(graph.person_id("Jake", scope="academy"), "PHILL")
        self.assertEqual(graph.person_id("Charlie", scope="academy"), "JAKE_THAYNE")

    def test_non_academy_scene_compiles_global_alias_participants(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": (
                "# Current state\n\n"
                "**When/where:** Nevermore, private lounge.\n"
                "**Who:** Phill, Mira, Eve, Artemis, Jake.\n"
            ),
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
            "canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md": COVERS,
        }
        packet = SceneContextCompiler(CanonAccess.resolve(FakeSnapshot(files))).compile()
        self.assertEqual(packet.active_scopes, ())
        self.assertEqual(
            set(packet.participant_entity_ids),
            {"PHILL", "MIRA", "NEVERMORE_EVE", "GODDESS_ARTEMIS", "JAKE_THAYNE"},
        )


if __name__ == "__main__":
    unittest.main()
