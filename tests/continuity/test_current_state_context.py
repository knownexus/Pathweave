from __future__ import annotations

from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.characters import SourceExcerpt
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.critic_json import semantic_review_payload
from pathweave_runtime.generation import GenerationCandidate, GenerationRequest
from pathweave_runtime.model_adapter import generation_payload
from pathweave_runtime.rules import RuntimeRulesBundle
from pathweave_runtime.validation import DraftContract


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

CURRENT_STATE = """# ASCENDANT — 00_CURRENT_STATE

**When/where:** Academy corridor, 15:40.
**Who:** Phill.

## Exact present endpoint
The hidden duck is still in Charlie's bag and has not been discovered.

## Resume instruction
Resume from the corridor. Do not invent the duck discovery.
"""


class FakeSnapshot:
    def __init__(self):
        self.sha = "7" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "canons/ASCENDANT/00_CURRENT_STATE.md": CURRENT_STATE,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def ready_rules() -> RuntimeRulesBundle:
    sources = tuple(
        SourceExcerpt(
            path=f"fixture/{authority}.md",
            grounding_sha="7" * 40,
            authority=authority,
            text="fixture rule",
        )
        for authority in (
            "project_session_rules",
            "core_roleplay_rules",
            "communication_knowledge_invariants",
        )
    )
    return RuntimeRulesBundle(sources=sources, complete=True)


class CurrentStateContextTests(unittest.TestCase):
    def test_compiler_preserves_full_pinned_current_state_as_authority(self):
        canon = CanonAccess.resolve(FakeSnapshot())
        context = SceneContextCompiler(canon).compile()
        self.assertIsNotNone(context.current_state_source)
        source = context.current_state_source
        self.assertEqual(source.authority, "current_state")
        self.assertEqual(source.grounding_sha, "7" * 40)
        self.assertTrue(source.path.endswith("/00_CURRENT_STATE.md"))
        self.assertIn("hidden duck", source.text)
        self.assertIn("Resume from the corridor", source.text)

        payload = context.as_dict()
        self.assertEqual(payload["current_state"]["authority"], "current_state")
        self.assertIn("has not been discovered", payload["current_state"]["text"])

    def test_generation_and_semantic_review_receive_current_state(self):
        canon = CanonAccess.resolve(FakeSnapshot())
        context = SceneContextCompiler(canon).compile()
        context = replace(context, runtime_rules=ready_rules())
        request = GenerationRequest(
            user_input="continue",
            context=context,
            attempt=1,
        )
        generated = generation_payload(request)
        self.assertIn(
            "hidden duck",
            generated["runtime_context"]["current_state"]["text"],
        )

        candidate = GenerationCandidate(
            "Charlie discovers the duck without Phill choosing it.", DraftContract()
        )
        reviewed = semantic_review_payload(context, candidate)
        self.assertIn("hidden duck", reviewed["current_state"]["text"])
        prompt = json.dumps(reviewed)
        self.assertNotIn("runtime clipped", prompt)


if __name__ == "__main__":
    unittest.main()
