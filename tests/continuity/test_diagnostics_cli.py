from __future__ import annotations

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.cli import main


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

CONTROL = """# Project rules
## 6. Continuity and knowledge discipline
Do not invent.
## 7. Roleplay portrayal and player agency
Preserve agency.
## 8. Vex-chat
Keep channels private.
## 9. OOC and control syntax
OOC stays OOC.
"""

CORE = """## ASCENDANT narrative-camera controls — `/pov`
Keep the active camera.
# Rules and System Mechanics
### B.1 Standing behavioral/narration rules
13. **Script/novel-style output format — current.** Use script dialogue.
14. **Next rule:** other.
## Dialogue continuity validation (ASCENDANT)
Do not rediscover known facts.
"""

COMMUNICATION = """# Communication invariants
## Core invariant
Knowledge remains character-scoped.
### 2. Vex-chat
Vex is private messaging.
## Knowledge-boundary safeguards
Do not leak hidden knowledge.
## Relationship and consent safeguards
Relationship is not permission.
## Generation checklist
Check knowledge and consent.
## Rendering reminder
Keep channels distinct.
"""


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def make_repo(root: Path) -> str:
    _write(root / "control/branch_registry.yaml", REGISTRY)
    _write(root / "control/00b_Project_Instructions_and_Session_Rules.md", CONTROL)
    _write(
        root / "canons/ASCENDANT/00_CURRENT_STATE.md",
        "# State\n\n**When/where:** Academy corridor.\n**Who:** Phill.\n\n## Resume instruction\nContinue from the corridor.\n",
    )
    _write(root / "canons/ASCENDANT/07_Rules_and_System_Mechanics.md", CORE)
    _write(
        root / "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md",
        COMMUNICATION,
    )
    _write(
        root / "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
        "# Character sheets\n- `current/Phill_Character_Sheet.md`\n",
    )
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "tests@example.invalid"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "Pathweave Tests"], cwd=root, check=True)
    subprocess.run(["git", "add", "."], cwd=root, check=True)
    subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout.strip()


class DiagnosticsCliTests(unittest.TestCase):
    def test_context_stats_reports_pinned_save_state_and_counts(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            sha = make_repo(repo)
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(["--repo", str(repo), "--context-stats"])
            self.assertEqual(code, 0)
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["grounding_sha"], sha)
            self.assertEqual(payload["counts"]["participants"], 1)
            self.assertEqual(payload["counts"]["session_turns"], 0)
            self.assertGreater(payload["serialized_context_chars"], 0)
            self.assertGreater(payload["family_chars"]["current_state"], 0)
            self.assertTrue(
                any(
                    item["family"] == "current_state"
                    for item in payload["largest_contributions"]
                )
            )


if __name__ == "__main__":
    unittest.main()
