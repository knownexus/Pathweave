from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext, SceneContextCompiler
from pathweave_runtime.knowledge import (
    KnowledgeAssertion,
    KnowledgeCompiler,
    KnowledgeMatrix,
    KnowledgeState,
)
from pathweave_runtime.knowledge_retrieval import KnowledgeEvidenceResolver
from pathweave_runtime.ledger import LedgerEntry


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

INDEX = """# Character Sheets — Index
- `current/Umbra_Character_Sheet.md`
"""

UMBRA = """# Umbra

## Knowledge boundaries
- Does not know the private bell signal means the exercise is complete.
"""

LEDGER = """# Live ledger

## ALT-CP-20261023-777 — Bell signal disclosure
**Status:** PENDING

- Umbra now knows the private bell signal means the exercise is complete.
"""

STATE = """# Current state

**When/where:** Court lounge.
**Who:** Umbra.
"""


class FakeSnapshot:
    def __init__(self):
        self.sha = "b" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": STATE,
            "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md": LEDGER,
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
            "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md": UMBRA,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def pending(body: str) -> LedgerEntry:
    return LedgerEntry(
        entry_id="ALT-CP-X",
        title="knowledge delta",
        status="PENDING",
        body=body,
        kind="checkpoint",
        source="ledger.md@fixture",
    )


class PendingKnowledgeTests(unittest.TestCase):
    def test_pending_explicit_knowledge_overrides_stale_mirror(self):
        source = SourceExcerpt(
            path="Umbra.md",
            grounding_sha="a" * 40,
            authority="current_character_mirror",
            text="## Knowledge boundaries\n- Does not know the bell signal means complete.",
        )
        bundle = CharacterBundle(
            entity_id="UMBRA",
            canonical_name="Umbra",
            global_aliases=(),
            active_aliases=(),
            source_excerpts=(source,),
            anti_drift=(),
            pending_overrides=(),
        )
        matrix = KnowledgeCompiler().compile(
            (bundle,),
            pending_story_overrides=(
                pending("- Umbra now knows the bell signal means complete."),
            ),
            grounding_sha="a" * 40,
        )
        self.assertEqual(len(matrix.assertions), 2)
        fact_id = matrix.assertions[0].fact_id
        self.assertEqual(matrix.assertions[0].precedence, 10)
        self.assertEqual(matrix.assertions[1].precedence, 100)
        self.assertEqual(matrix.state("UMBRA", fact_id), KnowledgeState.KNOWN)
        self.assertEqual(matrix.precedence("UMBRA", fact_id), 100)

        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Umbra",
            participant_entity_ids=("UMBRA",),
            active_scopes=(),
            character_bundles=(bundle,),
            knowledge=matrix,
        )
        packet = KnowledgeEvidenceResolver().resolve(
            context,
            entity_id="UMBRA",
            fact_id=fact_id,
            query="bell signal means complete",
        )
        self.assertTrue(packet.deterministically_resolved)
        self.assertEqual(packet.state, KnowledgeState.KNOWN)
        self.assertEqual(packet.matched_assertion.precedence, 100)
        self.assertEqual(packet.matched_assertion.source_path, "ledger.md@fixture")

    def test_cover_shorthand_is_not_accepted_as_pending_identity_attribution(self):
        bundle = CharacterBundle(
            entity_id="JAKE_THAYNE",
            canonical_name="Jake Thayne",
            global_aliases=("Jake",),
            active_aliases=("Charlie",),
            source_excerpts=(),
            anti_drift=(),
            pending_overrides=(),
        )
        matrix = KnowledgeCompiler().compile(
            (bundle,),
            pending_story_overrides=(pending("- Jake now knows the hidden code."),),
            grounding_sha="a" * 40,
        )
        self.assertEqual(matrix.assertions, ())

    def test_same_precedence_conflict_remains_unresolved(self):
        assertions = (
            KnowledgeAssertion(
                fact_id="KF-X",
                entity_id="UMBRA",
                state=KnowledgeState.KNOWN,
                statement="x",
                source_path="one",
                grounding_sha="a" * 40,
                precedence=10,
            ),
            KnowledgeAssertion(
                fact_id="KF-X",
                entity_id="UMBRA",
                state=KnowledgeState.UNKNOWN,
                statement="x",
                source_path="two",
                grounding_sha="a" * 40,
                precedence=10,
            ),
        )
        matrix = KnowledgeMatrix(assertions)
        self.assertEqual(matrix.state("UMBRA", "KF-X"), KnowledgeState.UNRESOLVED)

    def test_scene_context_compiler_applies_pending_knowledge_precedence(self):
        context = SceneContextCompiler(CanonAccess.resolve(FakeSnapshot())).compile()
        relevant = [
            assertion
            for assertion in context.knowledge.assertions
            if assertion.entity_id == "UMBRA"
            and "private bell signal" in assertion.statement
        ]
        self.assertEqual(len(relevant), 2)
        fact_ids = {assertion.fact_id for assertion in relevant}
        self.assertEqual(len(fact_ids), 1)
        fact_id = next(iter(fact_ids))
        self.assertEqual(context.knowledge.state("UMBRA", fact_id), KnowledgeState.KNOWN)
        self.assertEqual(context.knowledge.precedence("UMBRA", fact_id), 100)
        pending_assertion = max(relevant, key=lambda item: item.precedence)
        self.assertIn("11_LIVE_SESSION_LEDGER.md", pending_assertion.source_path)
        self.assertEqual(pending_assertion.grounding_sha, "b" * 40)


if __name__ == "__main__":
    unittest.main()
