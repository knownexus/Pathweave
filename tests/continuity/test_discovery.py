"""Discovery integration tests against a real pinned temporary Git repository."""
import hashlib
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest

from pathweave_runtime.canon import GitSnapshot
from pathweave_runtime.discovery import build, search, message_spans


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.db = self.root / "index.sqlite"
        self.write("control/branch_registry.yaml",
                   "primary: ASCENDANT\nbranches:\n  ASCENDANT:\n    path: canons/ASCENDANT\n  ROOT:\n    path: canons/ROOT\n")
        for canon in ("ROOT", "ASCENDANT"):
            self.write(f"canons/{canon}/00_CURRENT_STATE.md", f"## Current\n{canon} state\n")
            self.write(f"canons/{canon}/transcripts/packages.yaml", "packages:\n")
        self.package = "TX-ASC-20261025-003"
        self.folder = f"canons/ASCENDANT/transcripts/sessions/2026-10-25/{self.package}"
        self.payload = ("**You**:\n\nShadownet prototype\n\n---\n\n"
                        "**ChatGPT**:\n\nOri: Shadownet works.\n")
        self.shard = self.folder + "/shard.md"
        self.manifest = self.folder + "/manifest.yaml"
        self.write(self.shard, self.payload)
        self.write(self.manifest, self.manifest_text())
        self.write("canons/ASCENDANT/transcripts/packages.yaml",
                   f"packages:\n  - order: 001\n    id: {self.package}\n"
                   f"    manifest: {self.manifest.removeprefix('canons/ASCENDANT/')}\n")
        self.write("chapters/Chapter_01.md", "## Earlier\nShadownet shared mention\n")
        self.write("canons/ROOT/01_Character_Bible.md", "## ROOT\nShadownet root only\n")
        self.write("canons/ASCENDANT/transcript_archive/duplicate.md", self.payload)
        self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo).decode().strip()

    def write(self, name, data):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode("utf-8"))

    def manifest_text(self):
        h = hashlib.sha256(self.payload.encode()).hexdigest()
        return (f"transcript_id: {self.package}\ncanon: ASCENDANT\n"
                "date: 2026-10-25\nstatus: immutable\nclassification: exact\nparts:\n"
                "  - sequence: 001\n    file: shard.md\n"
                f"    sha256: {h}\n    messages_start: 0001\n    messages_end: 0002\n")

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return GitSnapshot.from_ref(self.repo)

    def test_index_locators_and_scope(self):
        report = build(GitSnapshot.from_ref(self.repo), self.db)
        hits = search(self.db, "Shadownet", role="assistant")["results"]
        self.assertEqual(len(hits), 1)
        hit = hits[0]
        self.assertEqual(hit["locator"], self.package+"#0002")
        self.assertEqual(hit["hash_verified"], 1)
        self.assertEqual(hit["classification"], "exact")
        self.assertEqual(hit["line_start"], 7)
        self.assertTrue(self.payload.encode()[hit["byte_start"]:hit["byte_end"]].startswith(b"**ChatGPT**:"))
        self.assertEqual(len(search(self.db, "Shadownet")["results"]), 2)
        self.assertEqual(len(search(self.db, "Shadownet", include_shared=True)["results"]), 3)
        self.assertEqual(len(search(self.db, "Shadownet", canon="ROOT")["results"]), 1)
        self.assertEqual(report["shard_only"], 0)

    def test_incremental_changes_deletions_and_pin(self):
        old = GitSnapshot.from_ref(self.repo)
        first = build(old, self.db)
        self.assertEqual(build(old, self.db)["updated"], 0)
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md", "## Current\nNew searchable phrase\n")
        self.assertFalse(search(self.db, "searchable")["results"])
        (self.repo / "chapters/Chapter_01.md").unlink()
        new = self.commit()
        report = build(new, self.db)
        self.assertEqual(report["updated"], 1)
        self.assertEqual(report["removed"], 1)
        self.assertEqual(search(self.db, "searchable")["commit"], new.sha)
        self.assertEqual(len(search(self.db, "searchable phrase", phrase=True)["results"]), 1)
        self.assertEqual(len(search(self.db, "Shadownet", include_shared=True)["results"]), 2)

    def test_hash_mismatch_preserves_previous_snapshot(self):
        old = GitSnapshot.from_ref(self.repo)
        build(old, self.db)
        self.write(self.shard, self.payload + "changed\n")
        wrong = self.commit()
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            build(wrong, self.db)
        self.assertEqual(search(self.db, "Shadownet")["commit"], old.sha)
        self.assertEqual(len(search(self.db, "Shadownet")["results"]), 2)

    def test_no_invented_message_ordinals(self):
        self.assertEqual(message_spans(b"unstructured evidence\n", 7, 7), [])
        self.assertEqual(message_spans(self.payload.encode(), 1, 3), [])
        self.assertEqual([x[0] for x in message_spans(self.payload.encode(), 4, 5)], [4, 5])


if __name__ == "__main__":
    unittest.main()
