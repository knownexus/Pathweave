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

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.eval_cli import main


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

CASES = {
    "schema": "pathweave-continuity-evals/v2",
    "cases": [
        {
            "id": "DRIFT-PIN",
            "title": "Known fact re-asked",
            "description": "A known fact is asked again.",
            "expected_categories": ["KNOWN_INFORMATION_REASK"],
            "authority_hints": [
                "control/00d_Runtime_Fast_Path.md — known fact"
            ],
            "failure_example": "Umbra asks the already-settled fact again.",
            "corrected_behavior": "Preserve familiarity.",
            "corrected_example": "Umbra refers to the settled fact as already familiar.",
        }
    ],
}

FAST_PATH = """# Fast path
Known facts should not be re-asked when character knowledge is already established.
"""


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def make_repo(root: Path) -> str:
    _write(root / "control/branch_registry.yaml", REGISTRY)
    _write(root / "control/00d_Runtime_Fast_Path.md", FAST_PATH)
    _write(
        root / "tests/continuity/cases/historical_drift.json",
        json.dumps(CASES),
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
        """import json, os, sys
assert os.environ['PATHWEAVE_MODEL_PURPOSE'] == 'critic'
payload = json.loads(sys.stdin.read())
if 'asks the already-settled fact again' in payload['draft_text']:
    issues = [{'category':'KNOWN_INFORMATION_REASK','message':'Known fact re-asked.','entity_id':'UMBRA'}]
else:
    issues = []
print(json.dumps({'issues': issues}))
""",
        encoding="utf-8",
    )
    return f"{shlex.quote(sys.executable)} {shlex.quote(str(path))}"


class EvalCliTests(unittest.TestCase):
    def test_eval_cli_reads_cases_and_authority_from_pinned_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            repo.mkdir()
            sha = make_repo(repo)
            dirty = dict(CASES)
            dirty["cases"] = [dict(CASES["cases"][0])]
            dirty["cases"][0]["expected_categories"] = ["VOICE_CARICATURE"]
            _write(
                repo / "tests/continuity/cases/historical_drift.json",
                json.dumps(dirty),
            )
            bridge = make_bridge(Path(directory) / "bridge.py")
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(
                    [
                        "--repo",
                        str(repo),
                        "--ref",
                        sha,
                        "--model-command",
                        bridge,
                        "--require-strict",
                    ]
                )
            self.assertEqual(code, 0, err.getvalue())
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["grounding_sha"], sha)
            self.assertEqual(payload["strict_accuracy"], 1.0)
            self.assertEqual(payload["corrected_clean_rate"], 1.0)
            self.assertEqual(
                payload["results"][0]["expected_categories"],
                ["KNOWN_INFORMATION_REASK"],
            )
            self.assertTrue(payload["results"][0]["corrected_clean"])
            self.assertTrue(payload["results"][0]["authority"][0]["resolved"])

    def test_require_strict_returns_five_on_category_miss(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            repo.mkdir()
            make_repo(repo)
            bridge_path = Path(directory) / "bridge.py"
            bridge_path.write_text(
                "import json,sys; json.loads(sys.stdin.read()); print('{\"issues\":[]}')",
                encoding="utf-8",
            )
            bridge = f"{shlex.quote(sys.executable)} {shlex.quote(str(bridge_path))}"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = main(
                    [
                        "--repo",
                        str(repo),
                        "--model-command",
                        bridge,
                        "--require-strict",
                    ]
                )
            self.assertEqual(code, 5)

    def test_require_strict_returns_five_on_corrected_false_positive(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            repo.mkdir()
            make_repo(repo)
            bridge_path = Path(directory) / "bridge.py"
            bridge_path.write_text(
                """import json,sys
json.loads(sys.stdin.read())
print(json.dumps({'issues':[{'category':'KNOWN_INFORMATION_REASK','message':'always flags','entity_id':None}]}))
""",
                encoding="utf-8",
            )
            bridge = f"{shlex.quote(sys.executable)} {shlex.quote(str(bridge_path))}"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = main(
                    [
                        "--repo",
                        str(repo),
                        "--model-command",
                        bridge,
                        "--require-strict",
                    ]
                )
            self.assertEqual(code, 5)


if __name__ == "__main__":
    unittest.main()
