from __future__ import annotations

from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext, SessionTurn
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.generation import GenerationOrchestrator, GenerationRequest, GenerationStatus
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.model_adapter import (
    ModelAdapterError,
    ModelRuntimeAdapter,
    callable_dispatcher,
    generation_payload,
)
from pathweave_runtime.rules import RuntimeRulesBundle
from pathweave_runtime.validation import DeterministicValidator


SHA = "a" * 40


def _rule_source(authority: str) -> SourceExcerpt:
    return SourceExcerpt(
        path=f"fixture/{authority}.md",
        grounding_sha=SHA,
        authority=authority,
        text=f"{authority} fixture rules",
    )


def context(*, complete_rules: bool = True, all_sources: bool = True) -> SceneContext:
    sources = (
        _rule_source("project_session_rules"),
        _rule_source("core_roleplay_rules"),
        _rule_source("communication_knowledge_invariants"),
    )
    if not all_sources:
        sources = sources[:2]
    character_source = SourceExcerpt(
        path="fixture/phill.md",
        grounding_sha=SHA,
        authority="current_character_mirror",
        text="Phill remains multidimensional. Do not flatten him.",
    )
    character = CharacterBundle(
        entity_id="PHILL",
        canonical_name="Phill",
        global_aliases=(),
        active_aliases=(),
        source_excerpts=(character_source,),
        anti_drift=("Do not flatten him.",),
        pending_overrides=(),
    )
    global_source = SourceExcerpt(
        path="fixture/global.md",
        grounding_sha=SHA,
        authority="character_bible",
        text="Global safeguard. Never reset established relationships.",
    )
    return SceneContext(
        grounding_sha=SHA,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="Court lounge",
        participants_raw="Phill",
        participant_entity_ids=("PHILL",),
        active_scopes=(),
        runtime_rules=RuntimeRulesBundle(
            sources=sources,
            complete=complete_rules,
        ),
        global_authority_excerpts=(global_source,),
        global_anti_drift=("Never reset established relationships.",),
        character_bundles=(character,),
    )


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    return result


class RecordingDispatcher:
    def __init__(self):
        self.calls: list[tuple[str, str]] = []

    def __call__(self, purpose: str, prompt: str) -> str:
        self.calls.append((purpose, prompt))
        if purpose == "generate":
            return 'Phill: "Still here."'
        if purpose == "annotate":
            return '{"identity_assertions":[],"knowledge_uses":[],"callback_uses":[],"mechanical_assertions":[],"player_actions":[]}'
        if purpose == "critic":
            return '{"issues":[]}'
        raise AssertionError(purpose)


class ModelAdapterTests(unittest.TestCase):
    def test_generation_payload_contains_pinned_context_feedback_rules_and_session_tail(self):
        scene = replace(
            context(),
            session_tail=(
                SessionTurn("user", "((Correction: Umbra already knows that.))"),
            ),
        )
        request = GenerationRequest(
            user_input="continue",
            context=scene,
            attempt=2,
            feedback=("KNOWN_INFORMATION_REASK: preserve familiarity",),
        )
        payload = generation_payload(request)
        runtime = payload["runtime_context"]
        self.assertEqual(runtime["grounding_sha"], SHA)
        self.assertTrue(runtime["runtime_rules"]["complete"])
        self.assertEqual(len(runtime["runtime_rules"]["sources"]), 3)
        self.assertEqual(
            runtime["session_tail"],
            [
                {
                    "role": "user",
                    "text": "((Correction: Umbra already knows that.))",
                }
            ],
        )
        self.assertNotIn("global_anti_drift", runtime)
        self.assertNotIn("anti_drift", runtime["characters"][0])
        self.assertIn("Do not flatten him.", runtime["characters"][0]["source_excerpts"][0]["text"])
        self.assertIn(
            "Never reset established relationships.",
            runtime["global_authority_excerpts"][0]["text"],
        )
        self.assertEqual(payload["attempt"], 2)
        self.assertIn("preserve familiarity", payload["feedback"][0])
        self.assertTrue(
            any("meaningful Phill decision" in rule for rule in payload["rules"])
        )
        self.assertTrue(any("session_tail" in rule for rule in payload["rules"]))

    def test_generation_refuses_incomplete_runtime_rules_before_model_call(self):
        dispatcher = RecordingDispatcher()
        adapter = ModelRuntimeAdapter(dispatcher)
        with self.assertRaises(ModelAdapterError):
            adapter.generator.generate(
                GenerationRequest(
                    user_input="continue",
                    context=context(complete_rules=False),
                    attempt=1,
                )
            )
        self.assertEqual(dispatcher.calls, [])

    def test_generation_refuses_missing_required_rule_source_even_if_flag_is_true(self):
        dispatcher = RecordingDispatcher()
        adapter = ModelRuntimeAdapter(dispatcher)
        with self.assertRaises(ModelAdapterError):
            adapter.generator.generate(
                GenerationRequest(
                    user_input="continue",
                    context=context(complete_rules=True, all_sources=False),
                    attempt=1,
                )
            )
        self.assertEqual(dispatcher.calls, [])

    def test_adapter_routes_roles_with_deduped_generation_annotation_and_full_critic(self):
        dispatcher = RecordingDispatcher()
        adapter = ModelRuntimeAdapter(dispatcher)
        outcome = GenerationOrchestrator(
            adapter.generator,
            DeterministicValidator(graph(), KnowledgeMatrix()),
            annotator=adapter.annotator,
            critic=adapter.critic,
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        self.assertEqual(outcome.text, 'Phill: "Still here."')
        self.assertEqual(
            [purpose for purpose, _ in dispatcher.calls],
            ["generate", "annotate", "critic"],
        )
        generation = json.loads(dispatcher.calls[0][1])
        annotation = json.loads(dispatcher.calls[1][1])
        critique = json.loads(dispatcher.calls[2][1])
        self.assertEqual(generation["task"], "Continue the Pathweave roleplay from the exact supplied endpoint.")
        self.assertIn("Extract continuity-relevant claims", annotation["task"])
        self.assertEqual(critique["task"], "Pathweave semantic continuity review")

        for runtime in (generation["runtime_context"], annotation["runtime_context"]):
            self.assertNotIn("global_anti_drift", runtime)
            self.assertNotIn("anti_drift", runtime["characters"][0])
            self.assertIn(
                "Do not flatten him.",
                runtime["characters"][0]["source_excerpts"][0]["text"],
            )

        critic_runtime = critique["runtime"]
        self.assertEqual(
            critic_runtime["global_anti_drift"],
            ["Never reset established relationships."],
        )
        self.assertEqual(
            critic_runtime["characters"][0]["anti_drift"],
            ["Do not flatten him."],
        )

    def test_callable_dispatcher_keeps_provider_functions_separate(self):
        calls = []
        dispatch = callable_dispatcher(
            generate=lambda prompt: calls.append("g") or "scene",
            annotate=lambda prompt: calls.append("a") or "{}",
            critic=lambda prompt: calls.append("c") or "{}",
        )
        self.assertEqual(dispatch("generate", "x"), "scene")
        self.assertEqual(dispatch("annotate", "x"), "{}")
        self.assertEqual(dispatch("critic", "x"), "{}")
        self.assertEqual(calls, ["g", "a", "c"])
        with self.assertRaises(ModelAdapterError):
            dispatch("other", "x")


if __name__ == "__main__":
    unittest.main()