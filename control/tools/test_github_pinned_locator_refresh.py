#!/usr/bin/env python3
"""Authenticated-tree consistency, Git source-byte checks, and pointer-race tests.

Network is mocked at the strict GitHub JSON boundary, never with a fabricated
canonical answer. Synthetic source changes are held only in memory/temp dirs.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path
import tempfile
import unittest

from github_pinned_locator_refresh import (
    GitHubReadClient, GitHubLocatorError, POINTER_FILENAME,
    SOURCE_FILENAMES, _blob_sha, publish_local_preview,
    refresh_from_github,
)
from rebuild_canon_locator_preview import (
    ROOT, SOURCE_ORDER, OBSERVED_MAIN, seed_snapshot,
)

ROOT_TREE = "1" * 40
CANONS_TREE = "2" * 40
ASCENDANT_TREE = "3" * 40
NEW_HEAD = "a" * 40
NEXT_HEAD = "b" * 40


class FakeGitHub:
    """GitHub Git API fixture with prescribed main-HEAD checks and exact blobs."""

    def __init__(self, baseline, heads=None, change=None, deleted=None,
                 corrupt_blob=False, truncated=False, wrong_type=None):
        self.baseline = baseline
        self.heads = list(heads or [NEW_HEAD] * 10)
        self.head_calls = 0
        self.paths = []
        self.blobs = {}
        self.source_shas = {
            domain: baseline.segments[domain].source_sha for domain in SOURCE_ORDER
        }
        if change:
            for domain, text in change.items():
                sha = _blob_sha(text.encode("utf-8"))
                self.source_shas[domain] = sha
                self.blobs[sha] = text.encode("utf-8")
        self.deleted = deleted
        self.corrupt_blob = corrupt_blob
        self.truncated = truncated
        self.wrong_type = wrong_type

    def __call__(self, endpoint):
        self.paths.append(endpoint)
        if endpoint == "/git/ref/heads/main":
            index = min(self.head_calls, len(self.heads) - 1)
            self.head_calls += 1
            return {"ref": "refs/heads/main", "object": {"sha": self.heads[index]}}
        if endpoint.startswith("/git/commits/"):
            return {
                "sha": endpoint.removeprefix("/git/commits/"),
                "tree": {"sha": ROOT_TREE},
            }
        if endpoint == "/git/trees/" + ROOT_TREE:
            return {"sha": ROOT_TREE, "truncated": False, "tree": [
                {"path": "canons", "type": "tree", "sha": CANONS_TREE},
            ]}
        if endpoint == "/git/trees/" + CANONS_TREE:
            return {"sha": CANONS_TREE, "truncated": False, "tree": [
                {"path": "ASCENDANT", "type": "tree", "sha": ASCENDANT_TREE},
            ]}
        if endpoint == "/git/trees/" + ASCENDANT_TREE:
            entries = []
            for domain, file in SOURCE_FILENAMES.items():
                if domain == self.deleted:
                    continue
                entries.append({
                    "path": file,
                    "type": "tree" if domain == self.wrong_type else "blob",
                    "sha": self.source_shas[domain],
                })
            return {
                "sha": ASCENDANT_TREE,
                "truncated": self.truncated,
                "tree": entries,
            }
        if endpoint.startswith("/git/blobs/"):
            sha = endpoint.removeprefix("/git/blobs/")
            raw = self.blobs.get(sha)
            if raw is None:
                raise AssertionError("requested an unchanged or unknown source blob")
            if self.corrupt_blob:
                raw = raw + b"corruption"
            return {
                "sha": sha,
                "size": len(raw),
                "encoding": "base64",
                "content": base64.b64encode(raw).decode("ascii"),
            }
        raise AssertionError("unexpected API path: " + endpoint)


class AuthenticatedLocatorRefreshTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = seed_snapshot(ROOT)

    def changed_fixture(self):
        old = self.baseline.segments["phill_stats"].text
        needle = "### [The Abyss That Remembers You]"
        self.assertEqual(old.count(needle), 1)
        return old.replace(needle, "## SYNTHETIC REINDEX ONLY\n" + needle, 1)

    def test_token_is_required_and_no_unpinned_read_occurs(self):
        for invalid in ("", None, " "):
            with self.assertRaises(GitHubLocatorError):
                GitHubReadClient(invalid)
        fake = FakeGitHub(self.baseline)
        client = GitHubReadClient("fake-test-token", fake)
        receipt = client.pinned_source_tree(NEW_HEAD)
        self.assertEqual(set(receipt), set(SOURCE_ORDER))
        self.assertEqual(len(fake.paths), 4)
        self.assertTrue(all(path.startswith("/git/") for path in fake.paths))
        self.assertNotIn("/contents/", " ".join(fake.paths))
        self.assertNotIn("/git/blobs/", " ".join(fake.paths))

    def test_pinned_source_tree_reuses_unchanged_blobs(self):
        fake = FakeGitHub(self.baseline, heads=[OBSERVED_MAIN] * 3)
        candidate, report = refresh_from_github(
            self.baseline, GitHubReadClient("fake-test-token", fake)
        )
        self.assertIs(candidate, self.baseline)
        self.assertEqual(report["status"], "ALREADY_PINNED")
        self.assertEqual(report["reused_physical_index_blobs"], 14)
        self.assertEqual(fake.head_calls, 2)
        self.assertFalse(any(p.startswith("/git/blobs/") for p in fake.paths))
        self.assertFalse(report["actionable_routes"])

    def test_changed_real_blob_exactly_rebuilds_one_domain(self):
        text = self.changed_fixture()
        fake = FakeGitHub(self.baseline, change={"phill_stats": text})
        candidate, report = refresh_from_github(
            self.baseline, GitHubReadClient("fake-test-token", fake)
        )
        self.assertEqual(candidate.claimed_main_sha, NEW_HEAD)
        self.assertEqual(report["status"], "PREVIEW_READY_WITH_GITHUB_TREE_EVIDENCE")
        self.assertEqual(report["changed_source_domains"], ["phill_stats"])
        self.assertEqual(report["regenerated_physical_index_blobs"], 2)
        self.assertEqual(report["reused_physical_index_blobs"], 12)
        self.assertTrue(report["source_blob_payloads_verified"])
        self.assertTrue(report["source_tree_from_pinned_commit"])
        self.assertFalse(report["actionable_routes"])
        self.assertFalse(report["freshness_verified_for_future_route_uses"])
        self.assertEqual(sum(x.startswith("/git/blobs/") for x in fake.paths), 1)
        before = json.loads(self.baseline.segments["phill_stats"].headings)["headings"]
        after = json.loads(candidate.segments["phill_stats"].headings)["headings"]
        target = "The Abyss That Remembers You"
        self.assertEqual(next(r[0] for r in before if target in r[2]), 426)
        self.assertEqual(next(r[0] for r in after if target in r[2]), 427)

    def test_unrelated_main_commit_reuses_all_index_data(self):
        fake = FakeGitHub(self.baseline)
        candidate, report = refresh_from_github(
            self.baseline, GitHubReadClient("fake-test-token", fake)
        )
        self.assertEqual(report["changed_source_domains"], [])
        self.assertEqual(report["reused_physical_index_blobs"], 14)
        self.assertEqual(report["regenerated_physical_index_blobs"], 0)
        self.assertEqual(
            report["invalidated_live_route_cache_domains"], SOURCE_ORDER
        )
        self.assertTrue(all(
            candidate.segments[k] is self.baseline.segments[k] for k in SOURCE_ORDER
        ))

    def test_main_moves_during_blob_read_and_no_publish_occurs(self):
        text = self.changed_fixture()
        fake = FakeGitHub(
            self.baseline, heads=[NEW_HEAD, NEXT_HEAD],
            change={"phill_stats": text},
        )
        with self.assertRaisesRegex(GitHubLocatorError, "MAIN_MOVED_DURING_GITHUB_READ"):
            refresh_from_github(
                self.baseline, GitHubReadClient("fake-test-token", fake)
            )

    def test_missing_tree_entry_wrong_type_and_truncated_are_blockers(self):
        for options in (
            {"deleted": "live_ledger"},
            {"wrong_type": "phill_stats"},
            {"truncated": True},
        ):
            fake = FakeGitHub(self.baseline, **options)
            with self.assertRaises(GitHubLocatorError):
                refresh_from_github(
                    self.baseline, GitHubReadClient("fake-test-token", fake)
                )

    def test_forged_or_corrupt_blob_bytes_rejected(self):
        text = self.changed_fixture()
        fake = FakeGitHub(
            self.baseline, change={"phill_stats": text}, corrupt_blob=True,
        )
        with self.assertRaisesRegex(GitHubLocatorError, "do not match tree blob SHA"):
            refresh_from_github(
                self.baseline, GitHubReadClient("fake-test-token", fake)
            )

    def test_local_preview_pointer_is_atomic_non_authoritative_and_read_back(self):
        text = self.changed_fixture()
        fake = FakeGitHub(self.baseline, change={"phill_stats": text})
        client = GitHubReadClient("fake-test-token", fake)
        snapshot, _ = refresh_from_github(self.baseline, client)
        with tempfile.TemporaryDirectory() as temp:
            cache = Path(temp) / "preview-store"
            report = publish_local_preview(snapshot, client, cache)
            self.assertEqual(report["status"], "LOCAL_PREVIEW_ATOMICALLY_PUBLISHED")
            self.assertFalse(report["actionable_routes"])
            pointer = json.loads((cache / POINTER_FILENAME).read_text(encoding="utf-8"))
            self.assertEqual(pointer["claimed_main_sha"], NEW_HEAD)
            self.assertFalse(pointer["actionable_routes"])
            self.assertFalse(pointer["freshness_verified_for_future_route_uses"])
            self.assertEqual(
                pointer["snapshot_relative_path"],
                "snapshots/" + NEW_HEAD + "/bundle",
            )
            bundle = cache / pointer["snapshot_relative_path"]
            manifest = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(manifest["actionable_routes"])
            self.assertFalse(manifest["freshness_verified_by_tool"])
            self.assertEqual(len(manifest["sources"]), 7)
            for src in manifest["sources"]:
                for field, sha_field in (
                    ("heading_path", "heading_blob_sha"),
                    ("body_path", "body_blob_sha"),
                ):
                    self.assertEqual(
                        _blob_sha((bundle / src[field]).read_bytes()), src[sha_field]
                    )
            with self.assertRaises(GitHubLocatorError):
                publish_local_preview(snapshot, client, cache)

    def test_main_moves_after_staging_before_preview_pointer(self):
        text = self.changed_fixture()
        # two HEAD reads in refresh, third after files staged in publish.
        fake = FakeGitHub(
            self.baseline, heads=[NEW_HEAD, NEW_HEAD, NEXT_HEAD],
            change={"phill_stats": text},
        )
        client = GitHubReadClient("fake-test-token", fake)
        snapshot, _ = refresh_from_github(self.baseline, client)
        with tempfile.TemporaryDirectory() as temp:
            cache = Path(temp) / "preview-store"
            with self.assertRaisesRegex(GitHubLocatorError, "MAIN_MOVED_BEFORE_PUBLISH"):
                publish_local_preview(snapshot, client, cache)
            self.assertFalse((cache / POINTER_FILENAME).exists())
            self.assertFalse((cache / "snapshots" / NEW_HEAD).exists())

    def test_head_move_immediately_before_atomic_pointer_swap(self):
        text = self.changed_fixture()
        # two reads in refresh, one after staging, and one just before
        # atomic pointer replacement. The last one detects the newer HEAD.
        fake = FakeGitHub(
            self.baseline,
            heads=[NEW_HEAD, NEW_HEAD, NEW_HEAD, NEXT_HEAD],
            change={"phill_stats": text},
        )
        client = GitHubReadClient("fake-test-token", fake)
        snapshot, _ = refresh_from_github(self.baseline, client)
        with tempfile.TemporaryDirectory() as temp:
            cache = Path(temp) / "preview-store"
            with self.assertRaisesRegex(GitHubLocatorError, "MAIN_MOVED_BEFORE_POINTER"):
                publish_local_preview(snapshot, client, cache)
            self.assertFalse((cache / POINTER_FILENAME).exists())
            # Unpointed, immutable staging data may remain for audit, but
            # no active pointer and no live routing has been published.
            unpointed = cache / "snapshots" / NEW_HEAD / "bundle"
            self.assertTrue(unpointed.exists())
            self.assertFalse(
                json.loads((unpointed / "manifest.json").read_text())["actionable_routes"]
            )

    def test_repository_writes_explicitly_disallowed(self):
        fake = FakeGitHub(self.baseline, heads=[OBSERVED_MAIN] * 4)
        client = GitHubReadClient("fake-test-token", fake)
        with self.assertRaises(GitHubLocatorError):
            publish_local_preview(self.baseline, client, ROOT / "control/cache")
        with self.assertRaises(GitHubLocatorError):
            publish_local_preview(self.baseline, client, ROOT / "canons/ASCENDANT")

    def test_client_refuses_malformed_git_tree_claim(self):
        fake = FakeGitHub(self.baseline)
        def bad_ref(path):
            result = fake(path)
            if path == "/git/ref/heads/main":
                result["ref"] = "refs/heads/work/canon-sharding-2026-11-10"
            return result
        with self.assertRaises(GitHubLocatorError):
            GitHubReadClient("fake-test-token", bad_ref).read_main_head()


if __name__ == "__main__":
    unittest.main()
