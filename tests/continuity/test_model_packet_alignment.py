from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.annotation import annotation_prompt
from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext, SessionTurn
from pathweave_runtime.critic_json import semantic_review_payload
from pathweave_runtime.generation import GenerationCandidate, GenerationRequest
from pathweave_runtime.knowledge import KnowledgeAssertion, KnowledgeMatrix, KnowledgeState
from pathweave_runtime.ledger import LedgerEntry
from pathweave_runtime.model_adapter import generation_payload
from pathweave_runtime.rules import RuntimeRulesBundle
from pathweave_runtime.validation import DraftContract


def source(authority: str, text: str, path: str | None = None) -> SourceExcerpt:
    return SourceExcerpt(
        path=path or f"fixture/{authority}.md",
        grounding_sha="a" * 40,
        authority=authority,
        text=text,
    )


def context() -> SceneContext:
    pending = LedgerEntry(
        entry_id="ALT-CP-FIXTURE",
        title="latest disclosure",
        status="PENDING",
        body="Umbra now knows the bell signal means the exercise is complete.",
        kind="checkpoint",
        source="ledger.md@fixture",
    )
    character = CharacterBundle(
        entity_id="UMBRA",
        canonical_name="Umbra",
        global_aliases=(),
        active_aliases=("Vi",),
        source_excerpts=(
            source("current_character_mirror", "Umbra remains composed and independent."),
            source(
                "active_cover_record",
                "## Current status\n- Vi is Umbra's active Academy cover.\n## 6. Bleedover guards\n- Do not treat Vi as a separate person.",
            ),
        ),
        anti_drift=("Do not treat Vi as a separate person.",),
        pending_overrides=(pending,),
    )
    knowledge = KnowledgeMatrix(
        (
            KnowledgeAssertion(
                fact_id="KF-BELL",
                entity_id="UMBRA",
                state=KnowledgeState.KNOWN,
                statement="the bell signal means the exercise is complete",
                source_path="ledger.md@fixture",
                grounding_sha="a" * 40,
                precedence=100,
            ),
        )
    )
    rules = RuntimeRulesBundle(
        sources=(
            source("project_session_rules", "project rules"),
            source("core_roleplay_rules", "roleplay rules"),
            source("communication_knowledge_invariants", "communication rules"),
        ),
        complete=True,
    )
    return SceneContext(
        grounding_sha="a" * 40,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="Academy corridor",
        participants_raw="Vi",
        participant_entity_ids=("UMBRA",),
        active_scopes=("academy",),
        current_state_source=source(
            "current_state",
            "# Current state\nVi is standing in the Academy corridor at the exact saved endpoint.",
            "canons/ASCENDANT/00_CURRENT_STATE.md",
        ),
        session_tail=(
            SessionTurn("user", "((Keep Vi as Umbra.))"),
            SessionTurn("assistant", 'Vi: "Of course."'),
        ),
        runtime_rules=rules,
        pending_story_overrides=(pending,),
        character_bundles=(character,),
        knowledge=knowledge,
    )


class ModelPacketAlignmentTests(unittest.TestCase):
    def test_generation_annotation_and_critic_share_continuity_critical_state(self):
        scene = context()
        candidate = GenerationCandidate('Vi: "The bell means we are done."', DraftContract())

        generation = generation_payload(
            GenerationRequest(
                user_input="continue",
                context=scene,
                attempt=1,
            )
        )["runtime_context"]
        annotation = json.loads(
            annotation_prompt(
                scene,
                "continue",
                candidate.text,
            )
        )["runtime_context"]
        critic = semantic_review_payload(scene, candidate)

        for payload in (generation, annotation):
            self.assertIn("exact saved endpoint", payload["current_state"]["text"])
            self.assertEqual(len(payload["session_tail"]), 2)
            self.assertIn(
                "bell signal",
                payload["pending_story_overrides"][0]["body"],
            )
            umbra = payload["characters"][0]
            cover = next(
                item
                for item in umbra["source_excerpts"]
                if item["authority"] == "active_cover_record"
            )
            self.assertIn("Do not treat Vi as a separate person", cover["text"])
            self.assertEqual(payload["knowledge"]["effective"][0]["state"], "KNOWN")
            self.assertEqual(payload["knowledge"]["effective"][0]["precedence"], 100)

        self.assertIn("exact saved endpoint", critic["current_state"]["text"])
        self.assertEqual(len(critic["session_tail"]), 2)
        self.assertIn(
            "bell signal",
            critic["pending_story_overrides"][0]["body"],
        )
        self.assertIn(
            "Do not treat Vi as a separate person",
            critic["characters"][0]["active_cover_record"][0],
        )
        self.assertEqual(critic["knowledge"]["effective"][0]["state"], "KNOWN")
        self.assertEqual(critic["knowledge"]["effective"][0]["precedence"], 100)


if __name__ == "__main__":
    unittest.main()
