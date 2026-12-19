from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.cli import SubprocessModelDispatcher, main
from pathweave_runtime.context_invariants import ContextInvariantIssue, ContextInvariantReport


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


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def make_repo(root: Path) -> str:
    _write(root / "control/branch_registry.yaml", REGISTRY)
    _write(root / "control/00b_Project_Instructions_and_Session_Rules.md", CONTROL)
    _write(
        root / "canons/ASCENDANT/00_CURRENT_STATE.md",
        "# State\n\n**When/where:** Court lounge.\n**Who:** Phill.\n",
    )
    _write(root / "canons/ASCENDANT/07_Rules_and_System_Mechanics.md", CORE)
    _write(
        root / "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md",
        COMM,
    )
    _write(
        root / "canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
        INDEX,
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


def make_bridge(path: Path) -> str:
    path.write_text(
        """import os, sys\npurpose = os.environ['PATHWEAVE_MODEL_PURPOSE']\nprompt = sys.stdin.read()\nif purpose == 'generate':\n    print('Phill: \\\"Okay.\\\"')\nelif purpose == 'annotate':\n    print('{\\\"identity_assertions\\\":[],\\\"knowledge_uses\\\":[],\\\"callback_uses\\\":[],\\\"mechanical_assertions\\\":[],\\\"player_actions\\\":[]}')\nelif purpose == 'critic':\n    print('{\\\"issues\\\":[]}')\nelse:\n    raise SystemExit(9)\n""",
        encoding="utf-8",
    )
    return f"{shlex.quote(sys.executable)} {shlex.quote(str(path))}"


class CliTests(unittest.TestCase):
    def test_subprocess_dispatcher_sets_purpose_and_uses_stdin(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / "echo_bridge.py"
            script.write_text(
                "import os,sys; print(os.environ['PATHWEAVE_MODEL_PURPOSE'] + ':' + sys.stdin.read())",
                encoding="utf-8",
            )
            command = f"{shlex.quote(sys.executable)} {shlex.quote(str(script))}"
            dispatcher = SubprocessModelDispatcher(command, cwd=directory)
            self.assertEqual(dispatcher("critic", "payload"), "critic:payload")

    def test_context_only_pins_one_real_git_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            sha = make_repo(repo)
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(["--repo", str(repo), "--context-only"])
            self.assertEqual(code, 0)
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["grounding_sha"], sha)
            self.assertTrue(payload["runtime_rules"]["complete"])

    def test_context_only_refuses_structurally_invalid_packet(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            make_repo(repo)
            forced = ContextInvariantReport(
                (
                    ContextInvariantIssue(
                        "CLI_CONTEXT_FAILURE",
                        "fixture structural failure",
                        "fixture",
                    ),
                )
            )
            out = io.StringIO()
            err = io.StringIO()
            with patch(
                "pathweave_runtime.cli.validate_scene_context",
                return_value=forced,
            ), redirect_stdout(out), redirect_stderr(err):
                code = main(["--repo", str(repo), "--context-only"])
            self.assertEqual(code, 2)
            self.assertEqual(out.getvalue(), "")
            self.assertIn("CLI_CONTEXT_FAILURE", err.getvalue())
            self.assertIn("structural invariants", err.getvalue())

    def test_run_mode_executes_generate_annotate_critic_without_emitting_receipt(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            repo.mkdir()
            make_repo(repo)
            bridge = make_bridge(Path(directory) / "bridge.py")
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(
                    [
                        "--repo",
                        str(repo),
                        "--model-command",
                        bridge,
                        "--input",
                        "continue",
                    ]
                )
            self.assertEqual(code, 0, err.getvalue())
            self.assertEqual(out.getvalue().strip(), 'Phill: "Okay."')
            self.assertEqual(err.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
