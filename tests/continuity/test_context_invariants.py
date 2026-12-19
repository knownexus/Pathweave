from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext
from pathweave_runtime.context_invariants import (
    ContextInvariantIssue,
    ContextInvariantReport,
    validate_scene_context,
)
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.knowledge import KnowledgeAssertion, KnowledgeMatrix, KnowledgeState
from pathweave_runtime.ledger import LedgerEntry
from pathweave_runtime.mechanics import MechanicalFact, MechanicalStatus, MechanicsRegistry
from pathweave_runtime.relationships import RelationshipBundle
from pathweave_runtime.rules import RuntimeRulesBundle
from pathweave_runtime.session import PathweaveRuntime, RuntimeAssemblyError


SHA = "a" * 40
LEDGER_SOURCE = f"canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md@{SHA}"


def source(authority: str, path: str, *, sha: str = SHA, text: str = "x") -> SourceExcerpt:
    return SourceExcerpt(path=path, grounding_sha=sha, authority=authority, text=text)


def pending(
    *,
    entry_id: str = "ALT-CP-TEST-001",
    body: str = "**Status:** PENDING\n- Phill knows the fixture fact.",
    source_path: str | None = LEDGER_SOURCE,
) -> LedgerEntry:
    return LedgerEntry(
        entry_id=entry_id,
        title="Fixture pending delta",
        status="PENDING",
        body=body,
        kind="checkpoint",
        source=source_path,
    )


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    result.add_entity(EntityRecord("UMBRA", "Umbra"))
    return result


def valid_context() -> SceneContext:
    character = CharacterBundle(
        entity_id="PHILL",
        canonical_name="Phill",
        global_aliases=(),
        active_aliases=(),
        source_excerpts=(source("current_character_mirror", "phill.md"),),
        anti_drift=(),
        pending_overrides=(),
    )
    rules = RuntimeRulesBundle(
        sources=(
            source("project_session_rules", "control/00b.md"),
            source("core_roleplay_rules", "07.md"),
            source("communication_knowledge_invariants", "07a.md"),
        ),
        complete=True,
    )
    mechanics = MechanicsRegistry(
        (
            MechanicalFact(
                entity_id="PHILL",
                field="Test state",
                value="current",
                status=MechanicalStatus.CURRENT,
                source_path="02_Phill_Stat_Sheet.md",
                grounding_sha=SHA,
            ),
        )
    )
    return SceneContext(
        grounding_sha=SHA,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="fixture",
        participants_raw="Phill",
        participant_entity_ids=("PHILL",),
        active_scopes=(),
        current_state_source=source(
            "current_state", "canons/ASCENDANT/00_CURRENT_STATE.md"
        ),
        runtime_rules=rules,
        character_bundles=(character,),
        mechanics=mechanics,
    )


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""
CONTROL = """# Rules
## 6. Continuity and knowledge discipline
Do not invent.
## 7. Roleplay portrayal and player agency
Stop for Phill.
## 8. Vex-chat
Keep channels private.
## 9. OOC and control syntax
OOC stays OOC.
"""
CORE = """## ASCENDANT narrative-camera controls — `/pov`
Camera.
# Rules
### B.1 Standing behavioral/narration rules
13. **Script/novel-style output format — current.** Script.
14. **Next rule:** other.
## Dialogue continuity validation (ASCENDANT)
Validate.
"""
COMM = """# Communication
## Core invariant
Invariant.
### 2. Vex-chat
Vex.
## Knowledge-boundary safeguards
Knowledge.
## Relationship and consent safeguards
Consent.
## Generation checklist
Check.
## Rendering reminder
Render.
"""
INDEX = """# Character sheets
- `current/Phill_Character_Sheet.md`
"""


class FakeSnapshot:
    sha = SHA

    def __init__(self):
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "control/00b_Project_Instructions_and_Session_Rules.md": CONTROL,
            "canons/ASCENDANT/00_CURRENT_STATE.md": "# State\n\n**When/where:** fixture.\n**Who:** Phill.\n",
            "canons/ASCENDANT/07_Rules_and_System_Mechanics.md": CORE,
            "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md": COMM,
            "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


class Dispatcher:
    def __init__(self):
        self.calls: list[str] = []

    def __call__(self, purpose: str, prompt: str) -> str:
        self.calls.append(purpose)
        raise AssertionError("model must not run during assembly")


class ContextInvariantTests(unittest.TestCase):
    def test_valid_context_passes(self):
        report = validate_scene_context(valid_context(), graph())
        self.assertTrue(report.passed)
        self.assertEqual(report.issues, ())

    def test_mixed_grounding_is_rejected(self):
        context = valid_context()
        bundle = context.character_bundles[0]
        stale = replace(bundle.source_excerpts[0], grounding_sha="b" * 40)
        context = replace(
            context,
            character_bundles=(replace(bundle, source_excerpts=(stale,)),),
        )
        report = validate_scene_context(context, graph())
        self.assertFalse(report.passed)
        self.assertIn("MIXED_GROUNDING", {item.code for item in report.issues})

    def test_current_state_source_must_match_selected_canon_path(self):
        context = replace(
            valid_context(),
            current_state_source=source("current_state", "canons/ROOT/00_CURRENT_STATE.md"),
        )
        report = validate_scene_context(context, graph())
        self.assertIn("CURRENT_STATE_PATH_MISMATCH", {item.code for item in report.issues})

    def test_scene_requires_location(self):
        report = validate_scene_context(replace(valid_context(), location=None), graph())
        self.assertIn("SCENE_LOCATION_MISSING", {item.code for item in report.issues})

    def test_scene_requires_at_least_one_resolved_participant(self):
        context = replace(
            valid_context(),
            participants_raw="Unmodelled NPC",
            participant_entity_ids=(),
            character_bundles=(),
            mechanics=MechanicsRegistry(),
        )
        report = validate_scene_context(context, graph())
        self.assertIn("NO_RESOLVED_PARTICIPANTS", {item.code for item in report.issues})

    def test_runtime_rule_authorities_must_be_unique(self):
        context = valid_context()
        duplicate = source("project_session_rules", "control/duplicate.md")
        context = replace(
            context,
            runtime_rules=RuntimeRulesBundle(
                sources=(*context.runtime_rules.sources, duplicate),
                complete=True,
            ),
        )
        report = validate_scene_context(context, graph())
        self.assertIn(
            "DUPLICATE_RUNTIME_RULE_AUTHORITY",
            {item.code for item in report.issues},
        )

    def test_character_source_authorities_must_be_unique(self):
        context = valid_context()
        bundle = context.character_bundles[0]
        duplicate = source("current_character_mirror", "phill-duplicate.md")
        context = replace(
            context,
            character_bundles=(
                replace(bundle, source_excerpts=(*bundle.source_excerpts, duplicate)),
            ),
        )
        report = validate_scene_context(context, graph())
        self.assertIn(
            "DUPLICATE_CHARACTER_SOURCE_AUTHORITY",
            {item.code for item in report.issues},
        )

    def test_participant_must_have_exactly_one_character_bundle(self):
        context = replace(valid_context(), character_bundles=())
        report = validate_scene_context(context, graph())
        self.assertIn("MISSING_CHARACTER_BUNDLE", {item.code for item in report.issues})

    def test_relationship_cannot_reference_nonparticipant(self):
        relationship = RelationshipBundle(
            left_id="PHILL",
            right_id="UMBRA",
            source_path="03_Relationship_Map.md",
            grounding_sha=SHA,
            excerpts=("fixture",),
            pending_overrides=(),
        )
        context = replace(valid_context(), relationships=(relationship,))
        report = validate_scene_context(context, graph())
        self.assertIn("RELATIONSHIP_OUTSIDE_SCENE", {item.code for item in report.issues})

    def test_knowledge_cannot_reference_nonparticipant(self):
        knowledge = KnowledgeMatrix(
            (
                KnowledgeAssertion(
                    fact_id="KF-OFFSCENE",
                    entity_id="UMBRA",
                    state=KnowledgeState.KNOWN,
                    statement="an off-scene secret",
                    source_path="00_CURRENT_STATE.md",
                    grounding_sha=SHA,
                    precedence=50,
                ),
            )
        )
        context = replace(valid_context(), knowledge=knowledge)
        report = validate_scene_context(context, graph())
        self.assertIn("KNOWLEDGE_OUTSIDE_SCENE", {item.code for item in report.issues})

    def test_active_cover_requires_an_active_alias(self):
        context = valid_context()
        bundle = context.character_bundles[0]
        cover = source("active_cover_record", "Jake_cover_of_Phill.md")
        context = replace(
            context,
            character_bundles=(replace(bundle, source_excerpts=(cover,)),),
        )
        report = validate_scene_context(context, graph())
        self.assertIn("COVER_WITHOUT_ACTIVE_ALIAS", {item.code for item in report.issues})

    def test_pending_entry_must_come_from_pinned_live_ledger(self):
        context = replace(
            valid_context(),
            pending_story_overrides=(pending(source_path="canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md@stale"),),
        )
        report = validate_scene_context(context, graph())
        self.assertIn("PENDING_PROVENANCE_MISMATCH", {item.code for item in report.issues})

    def test_pending_entry_projections_must_be_identical(self):
        first = pending()
        second = pending(body="**Status:** PENDING\n- Contradictory projection body.")
        context = valid_context()
        bundle = replace(
            context.character_bundles[0],
            pending_overrides=(second,),
        )
        context = replace(
            context,
            pending_story_overrides=(first,),
            character_bundles=(bundle,),
        )
        report = validate_scene_context(context, graph())
        self.assertIn("PENDING_ENTRY_CONFLICT", {item.code for item in report.issues})

    def test_runtime_build_fails_before_model_on_context_invariant_error(self):
        dispatcher = Dispatcher()
        forced = ContextInvariantReport(
            (
                ContextInvariantIssue(
                    "FORCED_CONTEXT_FAILURE",
                    "fixture structural failure",
                    "fixture",
                ),
            )
        )
        with patch(
            "pathweave_runtime.session.validate_scene_context",
            return_value=forced,
        ):
            with self.assertRaisesRegex(RuntimeAssemblyError, "FORCED_CONTEXT_FAILURE"):
                PathweaveRuntime.build(CanonAccess.resolve(FakeSnapshot()), dispatcher)
        self.assertEqual(dispatcher.calls, [])


if __name__ == "__main__":
    unittest.main()
