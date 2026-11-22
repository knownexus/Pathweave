"""Source identity tests, using only fresh temporary Git repositories."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from pathweave_runtime.environment import IsolationError
from pathweave_runtime.runtime_identity import verify_runtime_source


class RuntimeIdentityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.package = self.repo / "runtime/pathweave_runtime"
        self.package.mkdir(parents=True)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        (self.package/"__init__.py").write_text("", encoding="utf-8")
        (self.package/"module.py").write_text("VALUE = 1\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "source")
        self.sha = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def verify(self):
        return verify_runtime_source(self.repo, self.sha, self.package)

    def test_exact_source(self):
        self.assertEqual(self.verify()["python_files"], 2)

    def test_changed_source(self):
        (self.package/"module.py").write_text("VALUE = 2\n", encoding="utf-8")
        with self.assertRaises(IsolationError):
            self.verify()

    def test_extra_and_missing_source(self):
        extra = self.package/"extra.py"
        extra.touch()
        with self.assertRaises(IsolationError):
            self.verify()
        extra.unlink()
        (self.package/"module.py").unlink()
        with self.assertRaises(IsolationError):
            self.verify()

    def test_symlink_and_moving_ref(self):
        (self.package/"alias").symlink_to(self.package/"module.py")
        with self.assertRaises(IsolationError):
            self.verify()
        with self.assertRaises(IsolationError):
            verify_runtime_source(self.repo, "HEAD", self.package)
