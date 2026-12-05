from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.context import SceneContextCompiler
from pathweave_runtime.rules import RuntimeRulesCompiler


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

CONTROL = """# Project rules

## 6. Continuity and knowledge discipline
AI knowledge is not character knowledge.

## 7. Roleplay portrayal and player agency
Stop for meaningful Phill decisions.

## 8. Vex-chat
Render Vex as Markdown blockquotes.

## 9. OOC and control syntax
Double parentheses are OOC.

## 10. Later maintenance
Not needed by ordinary generation.
"""

CORE = """## ASCENDANT narrative-camera controls — `/pov`
Normal scripted format remains in force.

# Rules and System Mechanics

### B.1 Standing behavioral/narration rules
12. **Earlier rule:** old.
13. **Script/novel-style output format — current.** Spoken dialogue is `Name: dialogue`; narration is third person. Do not invent Phill's inner thoughts.
14. **Historical input parsing:** archive-only detail that should not be pulled into the item-13 excerpt.

## Dialogue continuity validation (ASCENDANT)
Do not have characters unknowingly rediscover established facts.

## Mechanics catalogue
Not part of the ordinary generation packet.
"""

COMMUNICATION = """# Communication invariants

## Core invariant
Relationship is not knowledge or permission.

## Channel separation
### 1. Spoken
Normal hearing only.
### 2. Vex-chat
Vex is a private interface.
### 3. Covenant
Separate channel.

## Knowledge-boundary safeguards
### 12. POV and narration
POV is not knowledge transfer.
### 14. Secrets
Knowledge is per character.

## Relationship and consent safeguards
### 15. Relationship status never supplies missing permissions
Consent remains scoped.

## Generation checklist — mandatory before resolving private/relational information
Verify channel, sender, recipient and payload.

## Rendering reminder
Keep Vex visually distinct.
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "f" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def canon(include_communication: bool = True) -> CanonAccess:
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "control/00b_Project_Instructions_and_Session_Rules.md": CONTROL,
        "canons/ASCENDANT/07_Rules_and_System_Mechanics.md": CORE,
        "canons/ASCENDANT/00_CURRENT_STATE.md": (
            "# State\n\n**When/where:** Nevermore lounge.\n**Who:** Phill.\n"
        ),
    }
    if include_communication:
        files[
            "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md"
        ] = COMMUNICATION
    return CanonAccess.resolve(FakeSnapshot(files))


class RuntimeRulesTests(unittest.TestCase):
    def test_ascendant_bundle_requires_control_core_and_communication_rules(self):
        bundle = RuntimeRulesCompiler(canon()).compile()
        self.assertTrue(bundle.complete)
        self.assertEqual(
            {source.authority for source in bundle.sources},
            {
                "project_session_rules",
                "core_roleplay_rules",
                "communication_knowledge_invariants",
            },
        )
        core = next(
            source.text
            for source in bundle.sources
            if source.authority == "core_roleplay_rules"
        )
        self.assertIn("Name: dialogue", core)
        self.assertIn("unknowingly rediscover", core)
        self.assertNotIn("archive-only detail", core)
        self.assertNotIn("Mechanics catalogue", core)

    def test_missing_mandatory_ascendant_companion_marks_bundle_incomplete(self):
        bundle = RuntimeRulesCompiler(canon(include_communication=False)).compile()
        self.assertFalse(bundle.complete)
        self.assertNotIn(
            "communication_knowledge_invariants",
            {source.authority for source in bundle.sources},
        )

    def test_scene_context_exposes_runtime_rules_with_pinned_provenance(self):
        packet = SceneContextCompiler(canon()).compile()
        self.assertTrue(packet.runtime_rules.complete)
        payload = packet.as_dict()["runtime_rules"]
        self.assertTrue(payload["complete"])
        self.assertTrue(
            all(source["grounding_sha"] == "f" * 40 for source in payload["sources"])
        )


if __name__ == "__main__":
    unittest.main()
