from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SessionTurn
from pathweave_runtime.generation import GenerationStatus
from pathweave_runtime.session import (
    PathweaveRuntime,
    PathweaveSession,
    RegroundRequired,
    RuntimeAssemblyError,
)


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

CONTROL = """# Project rules
## 6. Continuity and knowledge discipline
Do not invent knowledge.
## 7. Roleplay portrayal and player agency
Stop for meaningful Phill choices.
## 8. Vex-chat
Private messaging rules.
## 9. OOC and control syntax
OOC stays OOC.
"""

CORE = """## ASCENDANT narrative-camera controls — `/pov`
Scripted scene remains in force.
# Rules and System Mechanics
### B.1 Standing behavioral/narration rules
13. **Script/novel-style output format — current.** Use `Name: dialogue`.
14. **Next rule:** other.
## Dialogue continuity validation (ASCENDANT)
Do not rediscover known facts.
"""

COMM = """# Communication invariants
## Core invariant
Relationship is not knowledge.
## Channel separation
### 2. Vex-chat
Vex is private.
### 3. Other
Other.
## Knowledge-boundary safeguards
Knowledge is per character.
## Relationship and consent safeguards
Consent remains scoped.
## Generation checklist — mandatory before resolving private/relational information
Verify the channel.
## Rendering reminder
Keep channels distinct.
"""

INDEX = """# Character sheets
- `current/Phill_Character_Sheet.md`
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str], *, sha: str = "c" * 40):
        self.files = files
        self.sha = sha

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def canon(
    *,
    communication: bool = True,
    sha: str = "c" * 40,
    location: str = "Court lounge.",
) -> CanonAccess:
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "control/00b_Project_Instructions_and_Session_Rules.md": CONTROL,
        "canons/ASCENDANT/00_CURRENT_STATE.md": (
            f"# State\n\n**When/where:** {location}\n**Who:** Phill.\n"
        ),
        "canons/ASCENDANT/07_Rules_and_System_Mechanics.md": CORE,
        "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
    }
    if communication:
        files["canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md"] = COMM
    return CanonAccess.resolve(FakeSnapshot(files, sha=sha))


class Dispatcher:
    def __init__(self, responses=None):
        self.calls = []
        self.generate_payloads = []
        self.responses = list(responses or ['Phill: "Okay."'])
        self.generate_count = 0

    def __call__(self, purpose, prompt):
        self.calls.append(purpose)
        if purpose == "generate":
            payload = json.loads(prompt)
            self.generate_payloads.append(payload)
            index = min(self.generate_count, len(self.responses) - 1)
            self.generate_count += 1
            return self.responses[index]
        if purpose == "annotate":
            return '{"identity_assertions":[],"knowledge_uses":[],"callback_uses":[],"mechanical_assertions":[],"player_actions":[]}'
        if purpose == "critic":
            return '{"issues":[]}'
        raise AssertionError(purpose)


class BlockingDispatcher(Dispatcher):
    def __call__(self, purpose, prompt):
        self.calls.append(purpose)
        if purpose == "generate":
            self.generate_payloads.append(json.loads(prompt))
            return 'Phill: "I consent."'
        if purpose == "annotate":
            return '{"identity_assertions":[],"knowledge_uses":[],"callback_uses":[],"mechanical_assertions":[],"player_actions":[{"actor_entity_id":"PHILL","kind":"CONSENT"}]}'
        if purpose == "critic":
            raise AssertionError("critic must not run after deterministic block")
        raise AssertionError(purpose)


class SessionTests(unittest.TestCase):
    def test_build_assembles_pinned_end_to_end_runtime(self):
        dispatcher = Dispatcher()
        runtime = PathweaveRuntime.build(canon(), dispatcher)
        self.assertEqual(runtime.context.grounding_sha, "c" * 40)
        self.assertTrue(runtime.context.runtime_rules.complete)
        self.assertEqual(runtime.identity_graph.person_id("Phill"), "PHILL")
        outcome = runtime.run("continue")
        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        self.assertEqual(outcome.text, 'Phill: "Okay."')
        self.assertEqual(dispatcher.calls, ["generate", "annotate", "critic"])

    def test_build_refuses_missing_mandatory_runtime_rules(self):
        dispatcher = Dispatcher()
        with self.assertRaises(RuntimeAssemblyError):
            PathweaveRuntime.build(canon(communication=False), dispatcher)
        self.assertEqual(dispatcher.calls, [])

    def test_second_turn_receives_recent_live_conversation_in_order(self):
        dispatcher = Dispatcher(['Phill: "One."', 'Phill: "Two."'])
        runtime = PathweaveRuntime.build(canon(), dispatcher, tail_messages=40)
        first = runtime.run("first user turn")
        second = runtime.run("second user turn")
        self.assertTrue(first.emittable)
        self.assertTrue(second.emittable)
        self.assertEqual(
            dispatcher.generate_payloads[0]["runtime_context"]["session_tail"],
            [{"role": "user", "text": "first user turn"}],
        )
        self.assertEqual(
            dispatcher.generate_payloads[1]["runtime_context"]["session_tail"],
            [
                {"role": "user", "text": "first user turn"},
                {"role": "assistant", "text": 'Phill: "One."'},
                {"role": "user", "text": "second user turn"},
            ],
        )
        self.assertEqual(
            runtime.recent_history,
            (
                SessionTurn("user", "first user turn"),
                SessionTurn("assistant", 'Phill: "One."'),
                SessionTurn("user", "second user turn"),
                SessionTurn("assistant", 'Phill: "Two."'),
            ),
        )

    def test_tail_is_bounded_by_message_count(self):
        dispatcher = Dispatcher(['A1', 'A2', 'A3'])
        runtime = PathweaveRuntime.build(canon(), dispatcher, tail_messages=3)
        runtime.run("U1")
        runtime.run("U2")
        runtime.run("U3")
        self.assertEqual(len(runtime.recent_history), 3)
        self.assertEqual(
            runtime.recent_history,
            (
                SessionTurn("assistant", "A2"),
                SessionTurn("user", "U3"),
                SessionTurn("assistant", "A3"),
            ),
        )
        third_tail = dispatcher.generate_payloads[2]["runtime_context"]["session_tail"]
        self.assertEqual(len(third_tail), 3)
        self.assertEqual(third_tail[-1], {"role": "user", "text": "U3"})

    def test_blocked_draft_never_enters_session_history(self):
        dispatcher = BlockingDispatcher()
        runtime = PathweaveRuntime.build(
            canon(), dispatcher, max_attempts=1, tail_messages=40
        )
        outcome = runtime.run("Do you consent?")
        self.assertEqual(outcome.status, GenerationStatus.BLOCKED)
        self.assertEqual(
            runtime.recent_history,
            (SessionTurn("user", "Do you consent?"),),
        )
        self.assertNotIn("I consent", " ".join(turn.text for turn in runtime.recent_history))

    def test_session_turn_rejects_invalid_roles_and_empty_text(self):
        with self.assertRaises(ValueError):
            SessionTurn("system", "x")
        with self.assertRaises(ValueError):
            SessionTurn("user", "   ")

    def test_periodic_reground_blocks_before_next_generation_and_preserves_tail(self):
        dispatcher = Dispatcher(['A1', 'A2', 'A3'])
        session = PathweaveSession.build(
            canon(), dispatcher, reground_interval=2, tail_messages=6
        )
        self.assertEqual(session.run("U1").status, GenerationStatus.EMIT)
        self.assertEqual(session.run("U2").status, GenerationStatus.EMIT)
        self.assertTrue(session.reground_due)
        calls_before = list(dispatcher.calls)
        with self.assertRaises(RegroundRequired):
            session.run("U3")
        self.assertEqual(dispatcher.calls, calls_before)

        receipt = session.refresh(canon(), reason="cadence")
        self.assertFalse(receipt.changed_sha)
        self.assertEqual(receipt.preserved_turns, 4)
        self.assertEqual(
            session.runtime.recent_history,
            (
                SessionTurn("user", "U1"),
                SessionTurn("assistant", "A1"),
                SessionTurn("user", "U2"),
                SessionTurn("assistant", "A2"),
            ),
        )
        self.assertEqual(session.turns_since_grounding, 0)
        self.assertFalse(session.reground_due)
        self.assertEqual(session.run("U3").status, GenerationStatus.EMIT)
        third_tail = dispatcher.generate_payloads[-1]["runtime_context"]["session_tail"]
        self.assertEqual(third_tail[-1], {"role": "user", "text": "U3"})
        self.assertIn({"role": "assistant", "text": "A2"}, third_tail)

    def test_scene_boundary_requires_refresh_and_new_sha_updates_context(self):
        dispatcher = Dispatcher(['A1', 'A2'])
        session = PathweaveSession.build(canon(), dispatcher, reground_interval=20)
        session.run("U1")
        session.mark_scene_boundary("moved to academy grounds")
        with self.assertRaisesRegex(RegroundRequired, "academy grounds"):
            session.run("U2")

        receipt = session.refresh(
            canon(sha="d" * 40, location="Academy grounds."),
            reason="scene boundary",
        )
        self.assertTrue(receipt.changed_sha)
        self.assertEqual(receipt.old_sha, "c" * 40)
        self.assertEqual(receipt.new_sha, "d" * 40)
        self.assertEqual(receipt.new_location, "Academy grounds.")
        self.assertEqual(receipt.preserved_turns, 2)
        self.assertEqual(session.runtime.context.location, "Academy grounds.")
        self.assertEqual(
            session.runtime.recent_history,
            (SessionTurn("user", "U1"), SessionTurn("assistant", "A1")),
        )
        self.assertFalse(session.reground_due)

    def test_failed_refresh_leaves_previous_runtime_and_history_intact(self):
        dispatcher = Dispatcher(['A1'])
        session = PathweaveSession.build(canon(), dispatcher)
        session.run("U1")
        old_runtime = session.runtime
        old_history = session.runtime.recent_history
        with self.assertRaises(RuntimeAssemblyError):
            session.refresh(
                canon(communication=False, sha="d" * 40),
                reason="broken refresh",
            )
        self.assertIs(session.runtime, old_runtime)
        self.assertEqual(session.grounding_sha, "c" * 40)
        self.assertEqual(session.runtime.recent_history, old_history)

    def test_refresh_can_explicitly_drop_history(self):
        dispatcher = Dispatcher(['A1'])
        session = PathweaveSession.build(canon(), dispatcher)
        session.run("U1")
        receipt = session.refresh(canon(), preserve_history=False)
        self.assertEqual(receipt.preserved_turns, 0)
        self.assertEqual(session.runtime.recent_history, ())


if __name__ == "__main__":
    unittest.main()
