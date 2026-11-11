#!/usr/bin/env python3
"""Phase 4k: authenticated Git tree, same-SHA source and policy handoff tests.

All network JSON is synthetic and deterministic. The HTTP transport still
requires a separate secure integration run; no story evidence is disclosed.
"""
from __future__ import annotations

import base64
from copy import deepcopy
import hashlib
import unittest

from github_pinned_locator_refresh import GitHubReadClient, GitHubLocatorError
from rebuild_canon_locator_preview import _blob_sha
from handoff_canon_evidence import (
    CANON, POLICY_PATHS, DISPOSITION, EvidenceHandoffError,
    handoff, resolve_pinned_blob_path,
)

HEAD = "a" * 40
MOVED = "b" * 40
REFERENCE = "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md"
CANON_BIBLE = "canons/ASCENDANT/01_Character_Bible.md"


class MockPinnedGit:
    """One fully SHA-addressed Git tree with optional ref races and corruption."""
    def __init__(self, heads=None, missing=None, primary=CANON, corrupt_blob=None, source_overrides=None):
        self.heads = heads or [HEAD] * 10
        self.head_calls = 0
        self.endpoints = []
        self.corrupt_blob = corrupt_blob
        self.sources = {
            path: (
                f"# Verified {path.rsplit('/', 1)[-1]}\n"
                "## PENDING review required\n"
                "Canonical evidence exists, but knowledge remains unadjudicated.\n"
            )
            for path in POLICY_PATHS
        }
        self.sources["control/branch_registry.yaml"] = (
            f"primary: {primary}\n"
            "canons:\n"
            "  ASCENDANT:\n"
            "    path: canons/ASCENDANT\n"
        )
        self.sources[REFERENCE] = (
            "# Mira baking callback\n"
            "The record describes an incident and a later retelling.\n"
            "Do not infer who witnessed the original process.\n"
        )
        self.sources[CANON_BIBLE] = (
            "# Character Bible\n"
            "## Phill — cooking and baking history\n"
            "Phill likes cinnamon rolls.\n"
            "## Other topic\n"
            "Details not related to Mira baking.\n"
        )
        if source_overrides:
            self.sources.update(source_overrides)
        if missing:
            self.sources.pop(missing, None)
        self.blobs = {}
        nested = {}
        for path, source in self.sources.items():
            raw = source.encode("utf-8")
            sha = _blob_sha(raw)
            self.blobs[sha] = raw
            parts = path.split("/")
            current = nested
            for part in parts[:-1]:
                current = current.setdefault(part, {})
            current[parts[-1]] = sha
        self.trees = {}
        def visit(node, prefix):
            entries = []
            for name, child in sorted(node.items()):
                if isinstance(child, dict):
                    sha = visit(child, prefix+"/"+name)
                    kind = "tree"
                else:
                    sha = child
                    kind = "blob"
                entries.append({"path": name, "type": kind, "sha": sha})
            sha = hashlib.sha1(("synthetic-tree"+prefix).encode()).hexdigest()
            self.trees[sha] = {"sha": sha, "truncated": False, "tree": entries}
            return sha
        self.root_tree_sha = visit(nested, "")

    def __call__(self, endpoint):
        self.endpoints.append(endpoint)
        if endpoint == "/git/ref/heads/main":
            k = min(self.head_calls, len(self.heads)-1)
            self.head_calls += 1
            return {"ref": "refs/heads/main", "object": {"sha": self.heads[k]}}
        if endpoint == "/git/commits/"+HEAD:
            return {"sha": HEAD, "tree": {"sha": self.root_tree_sha}}
        if endpoint.startswith("/git/trees/"):
            sha = endpoint.removeprefix("/git/trees/")
            return self.trees[sha]
        if endpoint.startswith("/git/blobs/"):
            sha = endpoint.removeprefix("/git/blobs/")
            raw = self.blobs[sha]
            if self.corrupt_blob == sha:
                raw += b"\nFORGED PERMISSION\n"
            return {
                "sha": sha, "encoding": "base64",
                "size": len(raw),
                "content": base64.b64encode(raw).decode("ascii"),
            }
        raise AssertionError("unexpected Git API access: "+endpoint)

    def candidate(self, path=REFERENCE, heading_line=0, expected_head=HEAD):
        raw = self.sources[path].encode("utf-8")
        return {
            "path": path, "expected_main_sha": expected_head,
            "source_blob_sha": _blob_sha(raw),
            "heading_line": heading_line,
        }

    def client(self):
        return GitHubReadClient("synthetic-fixture-token", self)


class EvidenceHandoffTests(unittest.TestCase):
    def test_valid_reference_produces_provenance_receipt_not_answer(self):
        fake = MockPinnedGit()
        out = handoff(fake.client(), fake.candidate())
        self.assertEqual(out["status"], DISPOSITION)
        self.assertEqual(out["pinned_main_sha"], HEAD)
        self.assertTrue(out["main_sha_verified_before_after"])
        self.assertEqual(fake.head_calls, 2)
        self.assertEqual(out["policy_files_verified"], len(POLICY_PATHS))
        self.assertEqual([p["path"] for p in out["policy_evidence"]], list(POLICY_PATHS))
        self.assertTrue(all(p["interpretation"] == "NOT_ADJUDICATED" for p in out["policy_evidence"]))
        self.assertEqual(out["source"]["source_integrity"], "GIT_BLOB_VERIFIED")
        self.assertEqual(out["source"]["subject_relevance"], "UNREVIEWED")
        self.assertEqual(out["source"]["requested_heading_line"], 0)
        self.assertEqual(out["source"]["checked_window_start_line"], 1)
        self.assertEqual(out["source"]["line_count"], 3)
        self.assertFalse(out["actionable_routes"])
        self.assertFalse(out["answer_authorized"])
        self.assertFalse(out["consent_assumed"])
        self.assertFalse(out["character_knowledge_granted"])
        self.assertFalse(out["source_content_returned"])
        self.assertFalse(out["source_prose_returned"])
        self.assertTrue(out["not_a_user_facing_answer"])
        self.assertFalse("Mira baking callback" in str(out))
        self.assertEqual(len(out["still_required"]), 6)
        self.assertTrue(all(p.startswith("/git/") for p in fake.endpoints))

    def test_heading_candidate_is_exact_but_not_subject_verified(self):
        fake = MockPinnedGit()
        out = handoff(fake.client(), fake.candidate(CANON_BIBLE, heading_line=2))
        self.assertEqual(out["status"], DISPOSITION)
        self.assertEqual(out["source"]["requested_heading_line"], 2)
        self.assertEqual(out["source"]["subject_relevance"], "UNREVIEWED")
        self.assertFalse(out["answer_authorized"])
        self.assertTrue(out["source"]["checked_window_utf8_bytes"] > 0)

    def test_stale_main_aborts_before_any_source_read(self):
        fake = MockPinnedGit()
        out = handoff(fake.client(), fake.candidate(expected_head=MOVED))
        self.assertEqual(out["status"], "BLOCKED_STALE_SOURCE_COMMIT")
        self.assertEqual(out["policy_files_verified"], 0)
        self.assertEqual(fake.endpoints, ["/git/ref/heads/main"])
        self.assertFalse(out["answer_authorized"])

    def test_source_changed_under_same_commit_claim_is_rejected(self):
        fake = MockPinnedGit()
        candidate = fake.candidate()
        candidate["source_blob_sha"] = "0" * 40
        out = handoff(fake.client(), candidate)
        self.assertEqual(out["status"], "BLOCKED_STALE_SOURCE_BLOB")
        self.assertEqual(out["policy_files_verified"], 10)
        self.assertFalse(out["source_content_returned"])
        self.assertFalse(out["answer_authorized"])

    def test_main_advances_after_policy_and_source_reads(self):
        fake = MockPinnedGit(heads=[HEAD, MOVED])
        with self.assertRaisesRegex(EvidenceHandoffError, "MAIN_MOVED_DURING_EVIDENCE_HANDOFF"):
            handoff(fake.client(), fake.candidate())

    def test_missing_policy_path_fails_closed(self):
        for policy in (POLICY_PATHS[0], POLICY_PATHS[2], POLICY_PATHS[-1]):
            with self.subTest(path=policy):
                fake = MockPinnedGit(missing=policy)
                with self.assertRaises(EvidenceHandoffError):
                    handoff(fake.client(), fake.candidate())

    def test_wrong_primary_branch_blocks_even_with_matching_source(self):
        fake = MockPinnedGit(primary="ROOT")
        with self.assertRaisesRegex(EvidenceHandoffError, "registry primary"):
            handoff(fake.client(), fake.candidate())

    def test_corrupt_git_blob_fails_sha_validation(self):
        fake = MockPinnedGit()
        target = fake.candidate()["source_blob_sha"]
        fake.corrupt_blob = target
        with self.assertRaises(GitHubLocatorError):
            handoff(fake.client(), fake.candidate())

    def test_invalid_candidate_fields_are_rejected_before_network(self):
        fake = MockPinnedGit()
        cases = (
            {**fake.candidate(), "heading_line": -1},
            {**fake.candidate(), "heading_line": True},
            {**fake.candidate(), "heading_line": 999},
            {**fake.candidate(), "path": "canons/ASCENDANT/../ROOT/state.md"},
            {**fake.candidate(), "path": "control/branch_registry.yaml"},
            {**fake.candidate(), "path": "canons/ROOT/01_Character_Bible.md"},
            {**fake.candidate(), "source_blob_sha": "not-a-sha"},
            {**fake.candidate(), "unexpected_authorization": "approved"},
        )
        for candidate in cases:
            with self.subTest(candidate=candidate):
                fake.endpoints.clear()
                if candidate["heading_line"] == 999:
                    with self.assertRaises(EvidenceHandoffError):
                        handoff(fake.client(), candidate)
                else:
                    with self.assertRaises(EvidenceHandoffError):
                        handoff(fake.client(), candidate)
                    self.assertFalse(fake.endpoints)

    def test_duplicate_or_unexpected_tree_path_is_not_inferred(self):
        fake = MockPinnedGit(missing=REFERENCE)
        with self.assertRaises(EvidenceHandoffError):
            handoff(fake.client(), {
                "path": REFERENCE, "expected_main_sha": HEAD,
                "source_blob_sha": "0"*40, "heading_line": 0,
            })

    def test_no_candidate_can_assert_its_own_semantic_approval(self):
        fake = MockPinnedGit()
        altered = fake.candidate()
        altered["knowledge_granted"] = True
        with self.assertRaises(EvidenceHandoffError):
            handoff(fake.client(), altered)


if __name__ == "__main__":
    unittest.main()
