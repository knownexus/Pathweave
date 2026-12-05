from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext, SessionTurn
from pathweave_runtime.diagnostics import diagnose_context
from pathweave_runtime.knowledge import KnowledgeAssertion, KnowledgeMatrix, KnowledgeState
from pathweave_runtime.ledger import LedgerEntry
from pathweave_runtime.mechanics import MechanicalFact, MechanicalStatus, MechanicsRegistry
from pathweave_runtime.relationships import RelationshipBundle
from pathweave_runtime.rules import RuntimeRulesBundle


class DiagnosticsTests(unittest.TestCase):
    def test_diagnostics_measure_full_and_generation_packets_and_text_families(self):
        pending = LedgerEntry(
            entry_id="ALT-CP-1",
            title="pending",
            status="PENDING",
            body="pending body text",
            kind="checkpoint",
            source="ledger.md@sha",
        )
        current = SourceExcerpt(
            path="canons/ASCENDANT/00_CURRENT_STATE.md",
            grounding_sha="a" * 40,
            authority="current_state",
            text="CURRENT STATE TEXT",
        )
        rule = SourceExcerpt(
            path="control/00b.md",
            grounding_sha="a" * 40,
            authority="project_session_rules",
            text="RULE TEXT",
        )
        character_source = SourceExcerpt(
            path="character.md",
            grounding_sha="a" * 40,
            authority="current_character_mirror",
            text="CHARACTER PORTRAYAL TEXT\ndo not flatten",
        )
        character = CharacterBundle(
            entity_id="PHILL",
            canonical_name="Phill",
            global_aliases=(),
            active_aliases=(),
            source_excerpts=(character_source,),
            anti_drift=("do not flatten",),
            pending_overrides=(pending,),
        )
        relationship = RelationshipBundle(
            left_id="PHILL",
            right_id="UMBRA",
            source_path="03_Relationship_Map.md",
            grounding_sha="a" * 40,
            excerpts=("A deliberately long relationship excerpt for diagnostics.",),
            pending_overrides=(pending,),
        )
        knowledge = KnowledgeMatrix(
            (
                KnowledgeAssertion(
                    fact_id="KF-1",
                    entity_id="PHILL",
                    state=KnowledgeState.KNOWN,
                    statement="known statement",
                    source_path="character.md",
                    grounding_sha="a" * 40,
                ),
            )
        )
        mechanics = MechanicsRegistry(
            (
                MechanicalFact(
                    entity_id="PHILL",
                    field="Level",
                    value="330",
                    status=MechanicalStatus.CURRENT,
                    source_path="02_Phill_Stat_Sheet.md",
                    grounding_sha="a" * 40,
                    note="explicit current value",
                ),
            )
        )
        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="fixture",
            participants_raw="Phill, Umbra",
            participant_entity_ids=("PHILL", "UMBRA"),
            active_scopes=(),
            current_state_source=current,
            session_tail=(SessionTurn("user", "hello"), SessionTurn("assistant", "hi")),
            runtime_rules=RuntimeRulesBundle(sources=(rule,), complete=True),
            global_authority_excerpts=(
                SourceExcerpt(
                    path="01_Character_Bible.md",
                    grounding_sha="a" * 40,
                    authority="character_bible",
                    text="GLOBAL AUTHORITY\nglobal guard",
                ),
            ),
            global_anti_drift=("global guard",),
            pending_story_overrides=(pending,),
            character_bundles=(character,),
            relationships=(relationship,),
            knowledge=knowledge,
            mechanics=mechanics,
        )

        diagnostics = diagnose_context(context)
        expected_serialized = len(
            json.dumps(context.as_dict(), ensure_ascii=False, separators=(",", ":"))
        )
        expected_generation = len(
            json.dumps(
                context.as_dict(include_anti_drift=False),
                ensure_ascii=False,
                separators=(",", ":"),
            )
        )
        self.assertEqual(diagnostics.serialized_context_chars, expected_serialized)
        self.assertEqual(
            diagnostics.serialized_generation_context_chars,
            expected_generation,
        )
        self.assertEqual(
            diagnostics.generation_context_saved_chars,
            expected_serialized - expected_generation,
        )
        self.assertGreater(diagnostics.generation_context_saved_chars, 0)
        self.assertEqual(diagnostics.participant_count, 2)
        self.assertEqual(diagnostics.session_turn_count, 2)
        self.assertEqual(diagnostics.character_bundle_count, 1)
        self.assertEqual(diagnostics.relationship_bundle_count, 1)
        self.assertEqual(diagnostics.pending_story_override_count, 1)
        self.assertEqual(diagnostics.knowledge_assertion_count, 1)
        self.assertEqual(diagnostics.mechanics_fact_count, 1)

        families = dict(diagnostics.family_chars)
        self.assertEqual(families["current_state"], len("CURRENT STATE TEXT"))
        self.assertEqual(families["runtime_rules"], len("RULE TEXT"))
        self.assertEqual(families["session_tail"], len("hello") + len("hi"))
        self.assertIn("relationship_excerpts", families)
        self.assertIn("character_sources", families)
        self.assertIn("global_anti_drift", families)
        self.assertIn("character_anti_drift", families)
        self.assertIn("pending_story_overrides", families)
        self.assertIn("character_pending_overrides", families)
        self.assertIn("relationship_pending_overrides", families)
        self.assertIn("knowledge_statements", families)
        self.assertIn("mechanics_facts", families)

        payload = diagnostics.as_dict(largest_limit=3)
        self.assertEqual(payload["counts"]["participants"], 2)
        self.assertEqual(
            payload["serialized_generation_context_chars"], expected_generation
        )
        self.assertEqual(
            payload["generation_context_saved_chars"],
            expected_serialized - expected_generation,
        )
        self.assertEqual(len(payload["largest_contributions"]), 3)
        self.assertGreaterEqual(
            payload["largest_contributions"][0]["chars"],
            payload["largest_contributions"][1]["chars"],
        )


if __name__ == "__main__":
    unittest.main()