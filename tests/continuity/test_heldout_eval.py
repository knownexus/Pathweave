from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess, GitSnapshot
from pathweave_runtime.eval_exchange import build_exchange_requests, render_request_jsonl
from pathweave_runtime.eval_runner import DriftEvalRunner
from pathweave_runtime.evals import parse_drift_cases


HELDOUT = "tests/continuity/cases/heldout_drift.json"


class HeldoutDriftSuiteTests(unittest.TestCase):
    def test_heldout_suite_is_small_resolved_and_blind_exportable(self):
        snapshot = GitSnapshot.from_ref(ROOT, "HEAD")
        canon = CanonAccess.resolve(snapshot)
        cases = parse_drift_cases(snapshot.read_text(HELDOUT))
        self.assertEqual(len(cases), 4)
        self.assertEqual(
            [case.case_id for case in cases],
            ["HOLDOUT-001", "HOLDOUT-002", "HOLDOUT-003", "HOLDOUT-004"],
        )

        runner = DriftEvalRunner(canon, lambda _purpose, _prompt: "")
        for case in cases:
            authority = runner.authority(case)
            self.assertTrue(authority)
            self.assertTrue(
                all(item.resolved for item in authority),
                f"unresolved held-out authority for {case.case_id}: {authority}",
            )

        requests = build_exchange_requests(canon, cases)
        self.assertEqual(len(requests), 8)
        portable = render_request_jsonl(requests)
        rows = [json.loads(line) for line in portable.splitlines() if line.strip()]
        self.assertEqual(len(rows), 8)
        self.assertEqual(len({row["request_id"] for row in rows}), 8)
        for row in rows:
            self.assertNotIn("expected_categories", row["prompt"])
            self.assertNotIn("corrected_behavior", row["prompt"])
            self.assertNotIn("HOLDOUT-001", row["prompt"])
            self.assertNotIn("HOLDOUT-002", row["prompt"])
            self.assertNotIn("HOLDOUT-003", row["prompt"])
            self.assertNotIn("HOLDOUT-004", row["prompt"])


if __name__ == "__main__":
    unittest.main()
