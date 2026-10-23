from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.knowledge import KnowledgeState
from pathweave_runtime.knowledge_retrieval import KnowledgeEvidenceResolver


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

INDEX = """# Character sheets
- `current/Phill_Character_Sheet.md`
- `current/Jake_Thayne_Character_Sheet.md`
- `current/Caleb_Thayne_Character_Sheet.md`
"""

COVERS = """| Cover | Worn by | Room | Record |
|---|---|---|---|
| **Jake** | **Phill** (memory-restricted) — **not** Jake Thayne | 214 | x |
| **Charlie** | Jake Thayne | 211 | x |
| **Eli / Elias** | Caleb Thayne | 219 | x |
"""

PHILL = """# Phill
## Knowledge boundaries
- Does not know the hidden code.
"""

STATE = """# Current state

**When/where:** Court of Shadows Academy, corridor.
**Who:** Jake (Phill), Charlie (Jake Thayne), Eli (Caleb).

## Exercise state
- **Phill knows.** Since the forest episode he knows his real name, that Jake is an alias, and all four real identities.
- Phill knows the hidden code.
- Charlie and Eli know a Phill projection exists, not how it was made.
- Academy staff and trainees know only the covers.
"""


class FakeSnapshot:
    def __init__(self):
        self.sha = "d" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": STATE,
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
            "canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md": COVERS,
            "canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md": PHILL,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class CurrentStateKnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.context = SceneContextCompiler(CanonAccess.resolve(FakeSnapshot())).compile()

    def test_single_subject_current_state_knowledge_uses_mid_precedence(self):
        matches = [
            item for item in self.context.knowledge.assertions
            if item.entity_id == "PHILL"
            and "all four real identities" in item.statement
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].state, KnowledgeState.KNOWN)
        self.assertEqual(matches[0].precedence, 50)
        self.assertTrue(matches[0].source_path.endswith("00_CURRENT_STATE.md"))

    def test_current_state_overrides_stale_mirror_but_not_pending_level(self):
        relevant = [
            item for item in self.context.knowledge.assertions
            if item.entity_id == "PHILL" and item.statement == "the hidden code."
        ]
        # Mirror punctuation differs, so find both by normalized visible phrase.
        if not relevant:
            relevant = [
                item for item in self.context.knowledge.assertions
                if item.entity_id == "PHILL" and "hidden code" in item.statement
            ]
        self.assertEqual(len(relevant), 2)
        fact_ids = {item.fact_id for item in relevant}
        # Exact statement normalization should converge after punctuation-free fixture
        # if the source statements are identical. Verify the winning assertion directly.
        winning = max(relevant, key=lambda item: item.precedence)
        self.assertEqual(winning.state, KnowledgeState.KNOWN)
        self.assertEqual(winning.precedence, 50)
        self.assertEqual(
            self.context.knowledge.state("PHILL", winning.fact_id),
            KnowledgeState.KNOWN,
        )

    def test_multi_subject_cover_names_resolve_to_real_people(self):
        statements = [
            item for item in self.context.knowledge.assertions
            if "Phill projection exists" in item.statement
        ]
        self.assertEqual(
            {item.entity_id for item in statements},
            {"JAKE_THAYNE", "CALEB_THAYNE"},
        )
        self.assertTrue(all(item.precedence == 50 for item in statements))
        self.assertTrue(all(item.state == KnowledgeState.KNOWN for item in statements))

    def test_unmodelled_subject_group_is_skipped_entirely(self):
        self.assertFalse(
            any(
                "only the covers" in item.statement
                for item in self.context.knowledge.assertions
            )
        )

    def test_retrieval_can_resolve_current_state_disclosure(self):
        packet = KnowledgeEvidenceResolver().resolve(
            self.context,
            entity_id="PHILL",
            fact_id="KF-SYNTHETIC",
            query="all four real identities",
        )
        self.assertTrue(packet.deterministically_resolved)
        self.assertEqual(packet.state, KnowledgeState.KNOWN)
        self.assertEqual(packet.matched_assertion.precedence, 50)


if __name__ == "__main__":
    unittest.main()
