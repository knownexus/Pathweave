from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.generation import GenerationStatus
from pathweave_runtime.session import PathweaveRuntime, RuntimeAssemblyError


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
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "c" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def canon(*, communication: bool = True) -> CanonAccess:
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "control/00b_Project_Instructions_and_Session_Rules.md": CONTROL,
        "canons/ASCENDANT/00_CURRENT_STATE.md": (
            "# State\n\n**When/where:** Court lounge.\n**Who:** Phill.\n"
        ),
        "canons/ASCENDANT/07_Rules_and_System_Mechanics.md": CORE,
        "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md": INDEX,
    }
    if communication:
        files["canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md"] = COMM
    return CanonAccess.resolve(FakeSnapshot(files))


class Dispatcher:
    def __init__(self):
        self.calls = []

    def __call__(self, purpose, prompt):
        self.calls.append(purpose)
        if purpose == "generate":
            return 'Phill: "Okay."'
        if purpose == "annotate":
            return '{"identity_assertions":[],"knowledge_uses":[],"callback_uses":[],"mechanical_assertions":[],"player_actions":[]}'
        if purpose == "critic":
            return '{"issues":[]}'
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


if __name__ == "__main__":
    unittest.main()
