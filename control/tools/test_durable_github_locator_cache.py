#!/usr/bin/env python3
"""Phase 4f multi-commit cache durability, corruption and concurrent writer tests.

No real GitHub token or canon writes; source mutations exist in memory only.
Tests use the already verified GitHub Git-API JSON fixture adapter.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

from durable_github_locator_cache import (
    DurableLocatorCache, DurableLocatorError, POINTER_NAME,
)
from github_pinned_locator_refresh import GitHubReadClient, GitHubLocatorError
from rebuild_canon_locator_preview import (
    ROOT, SOURCE_ORDER, _blob_sha, seed_snapshot,
)
from test_github_pinned_locator_refresh import FakeGitHub

HEAD_A = "a" * 40
HEAD_B = "b" * 40
HEAD_C = "c" * 40


class DurableCacheTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = seed_snapshot(ROOT)

    def fake(self, base, head, changes=None, heads=None):
        fake = FakeGitHub(base, heads=heads or [head] * 10, change=changes)
        return GitHubReadClient("synthetic-only-token", fake), fake

    @staticmethod
    def stat_change(snapshot):
        before = snapshot.segments["phill_stats"].text
        marker = "### [The Abyss That Remembers You]"
        if before.count(marker) != 1:
            raise AssertionError("pinned source changed unexpectedly")
        return before.replace(marker, "## SYNTHETIC INDEX SHIFT\n" + marker, 1)

    @staticmethod
    def state_change(snapshot):
        return snapshot.segments["current_state"].text + "\n## SYNTHETIC CONTINUATION\n"

    def _initial(self, parent: Path):
        cache = DurableLocatorCache(parent / "private-preview-cache")
        first = self.stat_change(self.baseline)
        client, fake = self.fake(self.baseline, HEAD_A, {"phill_stats": first})
        report = cache.refresh(client)
        self.assertEqual(report["status"], "DURABLE_PREVIEW_PUBLISHED")
        self.assertEqual(report["changed_source_domains"], ["phill_stats"])
        self.assertFalse(report["actionable_routes"])
        self.assertEqual(sum(x.startswith("/git/blobs/") for x in fake.paths), 1)
        return cache, cache._load_existing()

    def test_two_incremental_commits_reuse_prior_content_not_frozen_baseline(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            self.assertEqual(first.claimed_main_sha, HEAD_A)
            new_state = self.state_change(first)
            client, fake = self.fake(first, HEAD_B, {"current_state": new_state})
            report = cache.refresh(client)
            self.assertEqual(report["cache_source"], "previous_verified_commit_snapshot")
            self.assertEqual(report["changed_source_domains"], ["current_state"])
            self.assertEqual(report["regenerated_physical_index_blobs"], 2)
            self.assertEqual(report["reused_physical_index_blobs"], 12)
            self.assertEqual(sum(p.startswith("/git/blobs/") for p in fake.paths), 1)
            second = cache._load_existing()
            self.assertEqual(second.claimed_main_sha, HEAD_B)
            self.assertEqual(
                second.segments["phill_stats"].source_sha,
                first.segments["phill_stats"].source_sha,
            )
            self.assertNotEqual(
                second.segments["current_state"].source_sha,
                first.segments["current_state"].source_sha,
            )
            # A physical index from commit A survives verbatim in commit B.
            self.assertEqual(
                second.segments["phill_stats"].headings,
                first.segments["phill_stats"].headings,
            )
            a = cache.snapshots / HEAD_A / "bundle"
            b = cache.snapshots / HEAD_B / "bundle"
            self.assertTrue((a / "manifest.json").is_file())
            self.assertEqual(
                (a / "headings/phill_stats.json").read_bytes(),
                (b / "headings/phill_stats.json").read_bytes(),
            )
            # Only the current initial seven sources are persisted. Commit B adds
            # one new blob; the frozen baseline is never copied wholesale.
            self.assertEqual(len(list(cache.sources.iterdir())), 8)
            self.assertTrue(all(not p.name.startswith(".source-") for p in cache.sources.iterdir()))

    def test_unchanged_head_makes_zero_downloads_and_no_new_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            client, fake = self.fake(first, HEAD_A)
            result = cache.refresh(client)
            self.assertEqual(result["status"], "DURABLE_PREVIEW_UP_TO_DATE")
            self.assertEqual(result["regenerated_physical_index_blobs"], 0)
            self.assertFalse(any("/git/blobs/" in p for p in fake.paths))
            self.assertEqual(len(list(cache.snapshots.iterdir())), 1)

    def test_unrelated_commit_reuses_all_14_index_parts_but_not_live_route_auth(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            client, fake = self.fake(first, HEAD_C)
            result = cache.refresh(client)
            self.assertEqual(result["changed_source_domains"], [])
            self.assertEqual(result["reused_physical_index_blobs"], 14)
            self.assertEqual(result["regenerated_physical_index_blobs"], 0)
            self.assertEqual(result["invalidated_live_route_cache_domains"], SOURCE_ORDER)
            self.assertFalse(any(p.startswith("/git/blobs/") for p in fake.paths))
            current = cache._load_existing()
            self.assertEqual(current.claimed_main_sha, HEAD_C)
            pointer = json.loads(cache.pointer.read_text(encoding="utf-8"))
            self.assertFalse(pointer["actionable_routes"])
            self.assertFalse(pointer["freshness_verified_for_future_route_uses"])
            self.assertTrue(all(
                current.segments[d].source_sha == first.segments[d].source_sha
                for d in SOURCE_ORDER
            ))

    def test_corrupted_cached_source_refuses_refresh_even_if_remote_head_is_valid(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            pointer_before = cache.pointer.read_bytes()
            sha = first.segments["phill_stats"].source_sha
            (cache.sources / sha).write_bytes(b"tampered, not source")
            client, fake = self.fake(first, HEAD_A)
            with self.assertRaisesRegex(DurableLocatorError, "cached Git source blob SHA mismatch"):
                cache.refresh(client)
            self.assertEqual(pointer_before, cache.pointer.read_bytes())
            self.assertFalse(fake.paths)  # corrupt cache fails before Git requests

    def test_corrupted_index_or_pointer_refuses_refresh(self):
        for target in ("index", "pointer"):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as temp:
                cache, previous = self._initial(Path(temp))
                if target == "index":
                    file = cache.snapshots / HEAD_A / "bundle" / "headings" / "phill_stats.json"
                    file.write_bytes(file.read_bytes() + b"forged")
                else:
                    data = json.loads(cache.pointer.read_text())
                    data["actionable_routes"] = True
                    cache.pointer.write_text(json.dumps(data), encoding="utf-8")
                client, fake = self.fake(previous, HEAD_A)
                with self.assertRaises(DurableLocatorError):
                    cache.refresh(client)
                self.assertFalse(fake.paths)

    def test_writer_lock_is_exclusive_without_publishing_or_fetching(self):
        with tempfile.TemporaryDirectory() as temp:
            cache = DurableLocatorCache(Path(temp) / "private-cache")
            client, fake = self.fake(self.baseline, HEAD_A)
            with cache.writer_lock():
                with self.assertRaisesRegex(DurableLocatorError, "PREVIEW_REFRESH_BUSY"):
                    cache.refresh(client)
                self.assertFalse(cache.pointer.exists())
                self.assertFalse(fake.paths)

    def test_interprocess_writer_lock_rejects_a_second_worker(self):
        with tempfile.TemporaryDirectory() as temp:
            cache = DurableLocatorCache(Path(temp) / "private-cache")
            with cache.writer_lock():
                # Child process uses its own file descriptor. A result of 2
                # proves the flock is held across process boundaries.
                script = (
                    "import fcntl,os,sys\n"
                    "fd=os.open(sys.argv[1],os.O_RDWR)\n"
                    "try:\n"
                    " fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)\n"
                    " sys.exit(3)\n"
                    "except BlockingIOError:\n"
                    " sys.exit(2)\n"
                )
                child = subprocess.run(
                    [sys.executable, "-c", script, str(cache.root / ".preview-refresh.lock")],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(child.returncode, 2, child.stderr)
                self.assertFalse(cache.pointer.exists())

    def test_failure_after_staging_keeps_old_pointer_and_orphan_can_recover(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            old_pointer = cache.pointer.read_bytes()
            updated = self.state_change(first)
            # Two reads in refresh, one after staging, then main moves
            # on the first pointer check. Old pointer must survive.
            client, fake = self.fake(first, HEAD_B, {"current_state": updated},
                                     heads=[HEAD_B, HEAD_B, HEAD_B, HEAD_C])
            with self.assertRaisesRegex(DurableLocatorError, "MAIN_MOVED_BEFORE_DURABLE_POINTER"):
                cache.refresh(client)
            self.assertEqual(cache.pointer.read_bytes(), old_pointer)
            orphan = cache.snapshots / HEAD_B / "bundle"
            self.assertTrue(orphan.is_dir())
            self.assertFalse(json.loads((orphan / "manifest.json").read_text())["actionable_routes"])
            # Retry same candidate: do not overwrite; verify orphan, publish pointer.
            safe_client, safe_fake = self.fake(first, HEAD_B, {"current_state": updated})
            done = cache.refresh(safe_client)
            self.assertEqual(done["status"], "DURABLE_PREVIEW_PUBLISHED")
            self.assertEqual(cache._load_existing().claimed_main_sha, HEAD_B)
            self.assertEqual(sum(p.startswith("/git/blobs/") for p in safe_fake.paths), 1)

    def test_main_moving_during_tree_read_fails_with_no_pointer_change(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            old_pointer = cache.pointer.read_bytes()
            new_state = self.state_change(first)
            client, fake = self.fake(first, HEAD_B, {"current_state": new_state},
                                     heads=[HEAD_B, HEAD_C])
            with self.assertRaisesRegex(GitHubLocatorError, "MAIN_MOVED_DURING_GITHUB_READ"):
                cache.refresh(client)
            self.assertEqual(cache.pointer.read_bytes(), old_pointer)

    def test_files_private_and_writes_not_permitted_inside_repository(self):
        with tempfile.TemporaryDirectory() as temp:
            cache, first = self._initial(Path(temp))
            self.assertEqual(stat.S_IMODE(cache.root.stat().st_mode), 0o700)
            self.assertEqual(stat.S_IMODE(cache.sources.stat().st_mode), 0o700)
            self.assertEqual(stat.S_IMODE(cache.pointer.stat().st_mode), 0o600)
            self.assertTrue(all(
                stat.S_IMODE(file.stat().st_mode) == 0o600
                for file in cache.sources.iterdir()
            ))
        client, fake = self.fake(self.baseline, HEAD_A)
        with self.assertRaises(GitHubLocatorError):
            DurableLocatorCache(ROOT / "canons/ASCENDANT/forbidden").refresh(client)
        self.assertFalse(fake.paths)

    def test_world_readable_existing_cache_directory_is_refused(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "unsafe-cache"
            target.mkdir(mode=0o755)
            os.chmod(target, 0o755)
            cache = DurableLocatorCache(target)
            client, fake = self.fake(self.baseline, HEAD_A)
            with self.assertRaisesRegex(DurableLocatorError, "exposes private canon"):
                cache.refresh(client)
            self.assertFalse(fake.paths)


if __name__ == "__main__":
    unittest.main()
