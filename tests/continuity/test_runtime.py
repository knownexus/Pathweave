from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess, Registry
from pathweave_runtime.characters import CharacterBundleCompiler
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.entities import (
    EntityRecord,
    IdentityGraph,
    UnknownIdentity,
    academy_cover_graph,
)
from pathweave_runtime.knowledge import KnowledgeCompiler, KnowledgeState
from pathweave_runtime.ledger import parse_ledger, pending_story_entries
from pathweave_runtime.relationships import RelationshipCompiler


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

BIBLE = """# Character Bible

## Cross-character portrayal and relationship continuity safeguard (current; applies to all relationships)
Never turn Jake Thayne into perpetual comic relief or Umbra into a generic giggling girlfriend.
Vi is Umbra; Charlie is Jake Thayne.

## Other
Historical material.
"""

RELATIONSHIPS = """# Relationship Map

## CURRENT RELATIONSHIP INTERPRETATION AND IDENTITY LOCK — applies to every bond
Vi is Umbra. A cover does not split a person. Umbra and Phill are not a new courtship.

## Phill & Umbra
**Current status:** established mutually loving partners.

## Phill & Jake Thayne
**Current status:** best friends and chosen brothers; non-romantic.

## Older
Historical material.
"""

UMBRA_MIRROR = """# Umbra

## Portrayal
- Composed and analytical.
- Affection never means automatic agreement.

## Knowledge boundaries
- Knows Phill has multiple partners.
- Does not know private partner-chat wording unless told.

## Cross-relationship continuity guard (current)
Never reduce the cover to a trope.
"""

CALEB_MIRROR = """# Caleb Thayne

## Portrayal
- Calm, observant and dry.

## Knowledge safeguard
- Caleb **does not know** the later private banana-contract joke.
"""

LEDGER = """# ledger

### ALT-COVERAGE-REPAIR-20261021-015 — missing span
**Status:** `PENDING`.
Umbra appears in the missing span.

## ALT-CP-20261023-031 — live scene
**Status:** `PENDING`.
Vi (Umbra) learned the blue-door password.

## ALT-SYNC-20261023-034 — bounded sync
**Status:** `PARTIAL`.
Umbra work remains.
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
        self.assertTrue(self.graph.same_person("Vi", "Umbra", left_scope="academy"))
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
        self.assertTrue(self.graph.same_person("Jake", "Phill", left_scope="academy"))

    def test_cover_aliases_are_not_global(self):
        with self.assertRaises(UnknownIdentity):
            self.graph.resolve("Charlie")

    def test_alias_display_labels_are_preserved(self):
        labels = {binding.label for binding in self.graph.aliases_for_scope("academy")}
        self.assertIn("Vi", labels)
        self.assertIn("Vierna", labels)
        self.assertIn("Charlie", labels)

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


class LedgerTests(unittest.TestCase):
    def test_story_candidates_exclude_coverage_and_partial_sync(self):
        entries = parse_ledger(LEDGER)
        self.assertEqual(
            [entry.kind for entry in entries],
            ["coverage_repair", "checkpoint", "sync"],
        )
        self.assertEqual(
            [entry.entry_id for entry in pending_story_entries(LEDGER)],
            ["ALT-CP-20261023-031"],
        )


class CharacterBundleTests(unittest.TestCase):
    def test_bundle_has_provenance_constraints_and_pending_override(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": LEDGER,
            "canons/ASCENDANT/01_Character_Bible.md": BIBLE,
            "canons/ASCENDANT/03_Relationship_Map.md": RELATIONSHIPS,
            "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md": UMBRA_MIRROR,
            "canons/ASCENDANT/character_sheets/current/Caleb_Thayne_Character_Sheet.md": CALEB_MIRROR,
        }
        canon = CanonAccess.resolve(FakeSnapshot(files))
        graph = academy_cover_graph(COVERS, source="fixture")
        bundle = CharacterBundleCompiler(
            canon, graph, active_scopes=("academy",)
        ).compile("UMBRA")

        self.assertEqual(bundle.active_aliases, ("Vi", "Vierna"))
        self.assertEqual(
            [entry.entry_id for entry in bundle.pending_overrides],
            ["ALT-CP-20261023-031"],
        )
        self.assertTrue(
            any("generic giggling girlfriend" in line for line in bundle.anti_drift)
        )
        self.assertEqual(
            {source.authority for source in bundle.source_excerpts},
            {"character_bible", "relationship_map", "current_character_mirror"},
        )

    def test_cover_alias_alone_does_not_assign_pending_fact(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": """# ledger

## ALT-CP-20261023-031 — live scene
**Status:** `PENDING`.
Jake Thayne learned the blue-door password.
""",
        }
        canon = CanonAccess.resolve(FakeSnapshot(files))
        graph = academy_cover_graph(COVERS, source="fixture")
        bundle = CharacterBundleCompiler(
            canon, graph, active_scopes=("academy",)
        ).compile("PHILL")
        self.assertEqual(bundle.active_aliases, ("Jake",))
        self.assertEqual(bundle.pending_overrides, ())


class RelationshipTests(unittest.TestCase):
    def test_pair_compiler_uses_relationship_specific_sections(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/03_Relationship_Map.md": RELATIONSHIPS,
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": LEDGER,
        }
        canon = CanonAccess.resolve(FakeSnapshot(files))
        graph = academy_cover_graph(COVERS, source="fixture")
        bundles = RelationshipCompiler(canon, graph).compile_for(
            ("PHILL", "UMBRA", "JAKE_THAYNE")
        )
        pairs = {(bundle.left_id, bundle.right_id) for bundle in bundles}
        self.assertIn(tuple(sorted(("PHILL", "UMBRA"))), pairs)
        self.assertIn(tuple(sorted(("PHILL", "JAKE_THAYNE"))), pairs)
        self.assertTrue(all(bundle.excerpts for bundle in bundles))


class KnowledgeTests(unittest.TestCase):
    def test_explicit_known_unknown_and_unresolved_states(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": LEDGER,
            "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md": UMBRA_MIRROR,
            "canons/ASCENDANT/character_sheets/current/Caleb_Thayne_Character_Sheet.md": CALEB_MIRROR,
        }
        canon = CanonAccess.resolve(FakeSnapshot(files))
        graph = academy_cover_graph(COVERS, source="fixture")
        compiler = CharacterBundleCompiler(canon, graph, active_scopes=("academy",))
        matrix = KnowledgeCompiler().compile(
            (
                compiler.compile("UMBRA", include_global_authority=False),
                compiler.compile("CALEB_THAYNE", include_global_authority=False),
            )
        )
        self.assertTrue(
            any(
                assertion.entity_id == "UMBRA"
                and assertion.state == KnowledgeState.KNOWN
                for assertion in matrix.assertions
            )
        )
        self.assertTrue(
            any(
                assertion.entity_id == "CALEB_THAYNE"
                and assertion.state == KnowledgeState.UNKNOWN
                for assertion in matrix.assertions
            )
        )
        self.assertEqual(
            matrix.state("UMBRA", "KF-NOT-PRESENT"), KnowledgeState.UNRESOLVED
        )


class ContextCompilerTests(unittest.TestCase):
    def test_academy_scene_compiles_runtime_packet(self):
        files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": (
                "# Current state\n\n"
                "**When/where:** Court of Shadows Academy, residential building.\n"
                "**Who:** Jake (Phill), Vi (Umbra), Charlie (Jake Thayne), "
                "Eli (Caleb Thayne).\n"
            ),
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": LEDGER,
            "canons/ASCENDANT/01_Character_Bible.md": BIBLE,
            "canons/ASCENDANT/03_Relationship_Map.md": RELATIONSHIPS,
            "canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md": COVERS,
            "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md": UMBRA_MIRROR,
            "canons/ASCENDANT/character_sheets/current/Caleb_Thayne_Character_Sheet.md": CALEB_MIRROR,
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
        self.assertEqual(
            [entry.entry_id for entry in packet.pending_story_overrides],
            ["ALT-CP-20261023-031"],
        )
        self.assertEqual(
            {bundle.entity_id for bundle in packet.character_bundles},
            set(packet.participant_entity_ids),
        )
        self.assertEqual(
            {source.authority for source in packet.global_authority_excerpts},
            {"character_bible", "relationship_map"},
        )
        self.assertTrue(packet.global_anti_drift)
        self.assertTrue(packet.relationships)
        self.assertTrue(packet.knowledge.assertions)
        for bundle in packet.character_bundles:
            self.assertNotIn(
                "character_bible", {source.authority for source in bundle.source_excerpts}
            )


if __name__ == "__main__":
    unittest.main()
