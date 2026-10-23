from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess, Registry
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.entities import (
    EntityRecord,
    IdentityGraph,
    UnknownIdentity,
    academy_cover_graph,
)


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ROOT:
    path: canons/ROOT
    legacy_id: MAIN
  ASCENDANT:
    path: canons/ASCENDANT
    legacy_id: ALT
transcripts:
  noncanon: transcripts/12b_NONCANON_RAW_TRANSCRIPT.md
"""

COVERS = """# Academy cover identities — index and rules

| Cover | Worn by | Room | Record |
|---|---|---|---|
| **Jake** | **Phill** (memory-restricted) — **not** Jake Thayne | 214 | x |
| **Vi / Vierna** | Umbra | 217 | x |
| **Charlie** | Jake Thayne | 211 | x |
| **Eli / Elias** | Caleb Thayne | 219 | x |
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "a" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class RegistryTests(unittest.TestCase):
    def test_primary_and_explicit_canon_resolution(self):
        registry = Registry.parse(REGISTRY)
        self.assertEqual(registry.resolve(), ("ASCENDANT", "canons/ASCENDANT"))
        self.assertEqual(registry.resolve("root"), ("ROOT", "canons/ROOT"))


class IdentityGraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = academy_cover_graph(COVERS, source="fixture")

    def test_academy_cover_aliases_resolve_to_real_people(self):
        self.assertTrue(
            self.graph.same_person("Vi", "Umbra", left_scope="academy")
        )
        self.assertTrue(
            self.graph.same_person("Vierna", "Umbra", left_scope="academy")
        )
        self.assertTrue(
            self.graph.same_person("Charlie", "Jake Thayne", left_scope="academy")
        )
        self.assertTrue(
            self.graph.same_person("Eli", "Caleb Thayne", left_scope="academy")
        )
        self.assertTrue(
            self.graph.same_person("Elias", "Caleb Thayne", left_scope="academy")
        )
        self.assertTrue(
            self.graph.same_person("Jake", "Phill", left_scope="academy")
        )

    def test_cover_aliases_are_not_global(self):
        with self.assertRaises(UnknownIdentity):
            self.graph.resolve("Charlie")

    def test_projection_can_resolve_to_origin_person(self):
        graph = IdentityGraph()
        graph.add_entity(EntityRecord("PHILL", "Phill"))
        graph.add_entity(
            EntityRecord(
                "THREAD_PHILL",
                "Thread Phill",
                independent_personhood=False,
                origin_id="PHILL",
            )
        )
        self.assertTrue(graph.same_person("Thread Phill", "Phill"))


class ContextCompilerTests(unittest.TestCase):
    def test_academy_scene_compiles_canonical_participants(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": (
                "# Current state\n\n"
                "**When/where:** Court of Shadows Academy, residential building.\n"
                "**Who:** Jake (Phill), Vi (Umbra), Charlie (Jake Thayne), "
                "Eli (Caleb Thayne).\n"
            ),
            "canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md": COVERS,
        }
        snapshot = FakeSnapshot(files)
        canon = CanonAccess.resolve(snapshot)
        packet = SceneContextCompiler(canon).compile()

        self.assertEqual(packet.canon_id, "ASCENDANT")
        self.assertEqual(packet.active_scopes, ("academy",))
        self.assertEqual(
            set(packet.participant_entity_ids),
            {"PHILL", "UMBRA", "JAKE_THAYNE", "CALEB_THAYNE"},
        )


if __name__ == "__main__":
    unittest.main()
