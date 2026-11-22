from contextlib import redirect_stdout, redirect_stderr, contextmanager
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from pathweave_runtime import staging_cli
from pathweave_runtime.environment import IsolationError


class StagingCLITests(unittest.TestCase):
    def run_cli(self, command, fail=False):
        stdout, stderr = io.StringIO(), io.StringIO()
        class Service:
            workspace = Path("/nonexistent-pathweave-test-workspace")
            canon_sha = "b"*40
            def open_session(self):
                return "session", "secret"
            def dispatch(self, op, sid, token, request):
                return {"data":{"results":[{"excerpt":"private text"}]}}
            def retrieval_benchmark(self, k):
                return dict(suite="fixture", suite_digest="digest", commit=self.canon_sha,
                            k=k, cases=1, summary={"lexical":{}}, interpretation="fixture")
        @contextmanager
        def harness(*args):
            yield Service()
        with (
            patch.object(staging_cli, "verify_runtime_source",
                         side_effect=IsolationError("private error") if fail else None,
                         return_value={"runtime_sha":"a"*40}),
            patch.object(staging_cli, "snapshot_staging", side_effect=harness) as create,
            redirect_stdout(stdout),
            redirect_stderr(stderr),
        ):
            code = staging_cli.main(["--runtime-sha","a"*40,"--canon-sha","b"*40,*command])
        return code, stdout.getvalue(), stderr.getvalue(), create.call_count

    def test_doctor(self):
        code, out, err, count = self.run_cli(["doctor"])
        self.assertEqual((code,count),(0,1))
        self.assertTrue(json.loads(out)["workspace_removed"])

    def test_search_redacts_by_default(self):
        code, out, _, _ = self.run_cli(["search","private query"])
        self.assertEqual(code,0)
        self.assertNotIn("private",out)
        self.assertEqual(json.loads(out)["returned_matches"],1)

    def test_explicit_results(self):
        code, out, _, _ = self.run_cli(["search","query","--include-results"])
        self.assertEqual(code,0)
        self.assertEqual(json.loads(out)["results"][0]["excerpt"],"private text")

    def test_benchmark(self):
        code, out, _, _ = self.run_cli(["benchmark","--k","5"])
        self.assertEqual(code,0)
        self.assertEqual(json.loads(out)["benchmark"]["k"],5)

    def test_failed_source_verification_prevents_startup(self):
        code, out, err, count = self.run_cli(["doctor"],fail=True)
        self.assertEqual((code,count),(2,0))
        self.assertEqual(out,"")
        self.assertNotIn("private error",err)
