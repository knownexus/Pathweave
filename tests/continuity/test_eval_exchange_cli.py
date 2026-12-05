from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess, GitSnapshot
from pathweave_runtime.eval_exchange import build_exchange_requests
from pathweave_runtime.eval_exchange_cli import main
from pathweave_runtime.evals import parse_drift_cases


CASES_PATH = "tests/continuity/cases/historical_drift.json"


def synthetic_commit_same_tree(repo: Path) -> str:
    tree = subprocess.run(
        ["git", "rev-parse", "HEAD^{tree}"],
        cwd=repo,
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout.strip()
    env = dict(os.environ)
    env.update(
        {
            "GIT_AUTHOR_NAME": "Pathweave Tests",
            "GIT_AUTHOR_EMAIL": "tests@example.invalid",
            "GIT_COMMITTER_NAME": "Pathweave Tests",
            "GIT_COMMITTER_EMAIL": "tests@example.invalid",
            "GIT_AUTHOR_DATE": "2001-01-01T00:00:00Z",
            "GIT_COMMITTER_DATE": "2001-01-01T00:00:00Z",
        }
    )
    return subprocess.run(
        ["git", "commit-tree", tree],
        cwd=repo,
        env=env,
        input="synthetic alternate grounding commit\n",
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout.strip()


class EvalExchangeCliIntegrationTests(unittest.TestCase):
    def test_real_corpus_exports_fourteen_requests_and_round_trips(self):
        snapshot = GitSnapshot.from_ref(ROOT, "HEAD")
        canon = CanonAccess.resolve(snapshot)
        cases = parse_drift_cases(snapshot.read_text(CASES_PATH))
        self.assertEqual(len(cases), 7)
        requests = build_exchange_requests(canon, cases)
        self.assertEqual(len(requests), 14)

        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            export_path = directory / "requests.jsonl"
            responses_path = directory / "responses.jsonl"
            report_path = directory / "report.json"

            stdout = io.StringIO()
            stderr = io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                export_code = main(
                    [
                        "--repo",
                        str(ROOT),
                        "--ref",
                        snapshot.sha,
                        "--export",
                        str(export_path),
                    ]
                )
            self.assertEqual(export_code, 0, stderr.getvalue())
            exported = [
                json.loads(line)
                for line in export_path.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            self.assertEqual(len(exported), 14)
            self.assertEqual(len({row["request_id"] for row in exported}), 14)
            self.assertTrue(all(len(row["prompt_sha256"]) == 64 for row in exported))

            by_case = {case.case_id: case for case in cases}
            response_rows = []
            for request in requests:
                item = by_case[request.case_id]
                if request.variant == "failure":
                    issues = [
                        {
                            "category": category.value,
                            "message": "synthetic exact-category integration response",
                            "entity_id": None,
                        }
                        for category in item.expected_categories
                    ]
                else:
                    issues = []
                response_rows.append(
                    json.dumps(
                        {
                            "request_id": request.request_id,
                            "prompt_sha256": request.prompt_sha256,
                            "response": json.dumps({"issues": issues}),
                        }
                    )
                )
            responses_path.write_text("\n".join(response_rows) + "\n", encoding="utf-8")

            stdout = io.StringIO()
            stderr = io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                score_code = main(
                    [
                        "--repo",
                        str(ROOT),
                        "--ref",
                        snapshot.sha,
                        "--responses",
                        str(responses_path),
                        "--output",
                        str(report_path),
                        "--require-strict",
                    ]
                )
            self.assertEqual(score_code, 0, stderr.getvalue())
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["case_count"], 7)
            self.assertEqual(report["strict_accuracy"], 1.0)
            self.assertEqual(report["detection_rate"], 1.0)
            self.assertEqual(report["corrected_clean_rate"], 1.0)
            self.assertEqual(report["critic_failure_count"], 0)

            alternate_sha = synthetic_commit_same_tree(ROOT)
            self.assertNotEqual(alternate_sha, snapshot.sha)
            stdout = io.StringIO()
            stderr = io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                wrong_ref_code = main(
                    [
                        "--repo",
                        str(ROOT),
                        "--ref",
                        alternate_sha,
                        "--responses",
                        str(responses_path),
                    ]
                )
            self.assertEqual(wrong_ref_code, 2)
            self.assertIn("not in this pinned exchange", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
