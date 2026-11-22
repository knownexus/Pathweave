"""Tests use a new local Git repository, never live canon."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from pathweave_runtime.environment import IsolationError
from pathweave_runtime.snapshot_staging import snapshot_staging


class SnapshotStagingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.write("control/branch_registry.yaml",
                   "primary: ASCENDANT\nbranches:\n  ASCENDANT:\n    path: canons/ASCENDANT\n")
        self.write("canons/ASCENDANT/transcripts/packages.yaml", "packages:\n")
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md", "## Current\nSynthetic apple\n")
        self.old = self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def write(self, path, data):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data, encoding="utf-8")

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def test_pin_refresh_and_cleanup(self):
        with snapshot_staging(self.repo, self.old, self.old) as svc:
            workspace = svc.workspace
            sid, token = svc.open_session()
            def read(query):
                return svc.dispatch("read", sid, token, {"query":query})
            self.assertTrue(read("apple")["data"]["results"])
            self.write("canons/ASCENDANT/00_CURRENT_STATE.md", "## Current\nSynthetic banana\n")
            new = self.commit()
            self.assertFalse(read("banana")["data"]["results"])
            svc.refresh(new)
            self.assertEqual(svc.canon_sha, new)
            self.assertTrue(read("banana")["data"]["results"])
            self.assertEqual(read("banana")["authority"], "discovery_only")
            self.assertFalse(read("apple")["data"]["results"])
            with self.assertRaises(IsolationError):
                svc.refresh("main")
            self.assertEqual(svc.canon_sha, new)
            self.assertEqual(self.git("status", "--porcelain"), "")
            self.assertEqual(self.git("rev-parse", "HEAD"), new)
        self.assertFalse(workspace.exists())

    def test_denied_requests_and_cross_instance_tokens(self):
        with snapshot_staging(self.repo, self.old, self.old) as a, snapshot_staging(self.repo, self.old, self.old) as b:
            sid, token = a.open_session()
            other, _ = b.open_session()
            self.assertNotEqual(a.workspace,b.workspace)
            for op, request in (("checkpoint", {"query":"apple"}),
                                ("read", {"query":"apple","ref":"main"}),
                                ("capture", {"query":"apple"})):
                with self.assertRaises(IsolationError):
                    a.dispatch(op,sid,token,request)
            with self.assertRaises(IsolationError):
                b.dispatch("read",other,token,{"query":"apple"})
            result = a.dispatch("evaluate",sid,token,{"query":"apple"})
            self.assertGreater(result["returned_matches"],0)
            self.assertEqual(result["indexed_commit"],self.old)

    def test_moving_refs_rejected(self):
        with self.assertRaises(IsolationError):
            with snapshot_staging(self.repo,"HEAD",self.old):
                pass
        with self.assertRaises(IsolationError):
            with snapshot_staging(self.repo,self.old,"HEAD"):
                pass
