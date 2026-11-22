from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import json

from pathweave_runtime.historical_staging import run_exchange
from pathweave_runtime.eval_exchange import build_exchange_requests
from test_eval_exchange import canon, case, response_row, issue


class HistoricalStagingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root/"repo"
        self.repo.mkdir()
        self.canon = canon()
        self.cases = (case(),)
        self.requests = build_exchange_requests(self.canon, self.cases)
        mock = patch("pathweave_runtime.historical_staging.prepare",
                     return_value=(self.canon,self.cases,self.requests))
        mock.start()
        self.addCleanup(mock.stop)

    def run_exchange(self, **kwargs):
        return run_exchange(self.repo, self.canon.snapshot.sha, "regression",
                            runtime_sha="a"*40, **kwargs)

    def test_summary_does_not_export_prompts(self):
        report = self.run_exchange()
        self.assertEqual(report["request_count"],2)
        self.assertNotIn("SECRET",json.dumps(report))
        self.assertFalse(report["provider_called"])

    def test_private_export_and_no_overwrite(self):
        out = self.root/"requests.jsonl"
        report = self.run_exchange(export=out)
        self.assertTrue(report["exported"])
        self.assertEqual(out.stat().st_mode & 0o777,0o600)
        self.assertEqual(len(out.read_text().splitlines()),2)
        with self.assertRaises(FileExistsError):
            self.run_exchange(export=out)
        with self.assertRaises(ValueError):
            self.run_exchange(export=self.repo/"bad.jsonl")

    def test_scoring_and_missing_response(self):
        path = self.root/"responses.jsonl"
        rows = [response_row(r,issue("KNOWN_INFORMATION_REASK") if
                             r.variant=="failure" else '{"issues":[]}')
                for r in self.requests]
        path.write_text("\n".join(rows),encoding="utf-8")
        result = self.run_exchange(responses=path)
        self.assertEqual(result["strict_accuracy"],1.0)
        self.assertNotIn("results",result)
        path.write_text(rows[0],encoding="utf-8")
        with self.assertRaises(ValueError):
            self.run_exchange(responses=path)
