from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.entities import (
    EntityRecord,
    IdentityGraph,
    IdentityResolutionError,
    apply_projection_invariants,
)
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.validation import (
    DeterministicValidator,
    DraftContract,
    IdentityAssertion,
    ValidationDisposition,
)


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

INDEX = """# Character Sheets — Index
- `current/Phill_Character_Sheet.md`
"""

STATE = """# Current state

**When/where:** Court of Shadows Academy corridor.
**Who:** Phill and Thread Phill.

## Names
Jake Thayne and Caleb are biological brothers; Phill is their chosen brother. **Thread Phill** is Phill's contingency projection, not a separate person.
"""


class FakeSnapshot:
    def __init__(self):
        self.sha = "8" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": STATE,
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class ProjectionIdentityTests(unittest.TestCase):
    def test_explicit_projection_invariant_resolves_to_origin_person(self):
        graph = IdentityGraph()
        graph.add_entity(EntityRecord("PHILL", "Phill"))
        apply_projection_invariants(
            graph,
            "Thread Phill is Phill's contingency projection, not a separate person.",
            source="fixture",
        )
        self.assertEqual(graph.person_id("Thread Phill"), "PHILL")
        self.assertTrue(graph.same_person("Thread Phill", "Phill"))
        self.assertFalse(graph.records["THREAD_PHILL"].independent_personhood)
        self.assertEqual(graph.records["THREAD_PHILL"].origin_id, "PHILL")

    def test_scene_compiler_deduplicates_projection_and_origin_participants(self):
        canon = CanonAccess.resolve(FakeSnapshot())
        compiler = SceneContextCompiler(canon)
        graph = compiler.identity_graph()
        self.assertEqual(graph.person_id("Thread Phill"), "PHILL")
        packet = compiler.compile()
        self.assertEqual(packet.participant_entity_ids, ("PHILL",))

        report = DeterministicValidator(graph, KnowledgeMatrix()).validate(
            DraftContract(
                identity_assertions=(IdentityAssertion("Thread Phill", "PHILL"),)
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_projection_invariant_conflict_fails_closed(self):
        graph = IdentityGraph()
        graph.add_entity(EntityRecord("PHILL", "Phill"))
        graph.add_entity(EntityRecord("THREAD_PHILL", "Thread Phill"))
        with self.assertRaises(IdentityResolutionError):
            apply_projection_invariants(
                graph,
                "Thread Phill is Phill's contingency projection, not a separate person.",
            )

    def test_loose_projection_wording_does_not_create_personhood_binding(self):
        graph = IdentityGraph()
        graph.add_entity(EntityRecord("PHILL", "Phill"))
        apply_projection_invariants(
            graph,
            "A shadow projection resembles Phill and follows him.",
        )
        self.assertNotIn("SHADOW_PROJECTION", graph.records)


if __name__ == "__main__":
    unittest.main()
