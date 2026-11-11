#!/usr/bin/env python3
"""Phase 4e: authenticated, one-commit GitHub reads and atomic *preview* publication.

Only read-only GitHub REST Git API calls are used. All writes are to local
non-repository staging directories. Neither this client nor its preview
pointer authorizes an RP route, establishes knowledge, or modifies live canon.
A HEAD check is a point-in-time observation, NOT a lasting freshness lease.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from rebuild_canon_locator_preview import (
    ROOT, SOURCE_ORDER, Snapshot, IncrementalLocatorError,
    _blob_sha, _canonical_bytes, _valid_sha, preview_manifest,
    rebuild, seed_snapshot, write_preview,
)

REPOSITORY = "knownexus/Pathweave"
API = "https://api.github.com/repos/" + REPOSITORY
CANON_PATH = "canons/ASCENDANT"
MAX_JSON_BYTES = 4_000_000
PATH_COMPONENT = re.compile(r"^[A-Za-z0-9._-]+$")
SOURCE_FILENAMES = {
    "current_state": "00_CURRENT_STATE.md",
    "character_bible": "01_Character_Bible.md",
    "phill_stats": "02_Phill_Stat_Sheet.md",
    "relationship_map": "03_Relationship_Map.md",
    "mechanics_reference": "07b_Mechanics_Reference.md",
    "world_glossary": "10_World_Glossary.md",
    "live_ledger": "11_LIVE_SESSION_LEDGER.md",
}
POINTER_FILENAME = "last_built_preview.json"


class GitHubLocatorError(ValueError):
    pass


class GitHubReadClient:
    """GitHub Git tree/blob API adapter; JSON transport injected in unit tests."""

    def __init__(self, token: str, get_json=None):
        if not isinstance(token, str) or not token.strip():
            raise GitHubLocatorError("an authenticated GitHub token is required")
        self._token = token
        self._get_json = get_json or self._authenticated_get

    def _authenticated_get(self, endpoint: str) -> dict:
        # Endpoints are formed in this module from validated SHA/path constants.
        req = Request(
            API + endpoint,
            headers={
                "Authorization": "Bearer " + self._token,
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "Pathweave-Canon-Locator-Preview",
            },
            method="GET",
        )
        try:
            with urlopen(req, timeout=25) as resp:
                raw = resp.read(MAX_JSON_BYTES + 1)
        except (HTTPError, URLError, TimeoutError) as exc:
            raise GitHubLocatorError("GitHub read failed; no preview publish") from exc
        if len(raw) > MAX_JSON_BYTES:
            raise GitHubLocatorError("GitHub JSON response exceeded safe limit")
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeError) as exc:
            raise GitHubLocatorError("malformed GitHub JSON") from exc
        if not isinstance(payload, dict):
            raise GitHubLocatorError("GitHub JSON object expected")
        return payload

    def _get(self, endpoint: str) -> dict:
        obj = self._get_json(endpoint)
        if not isinstance(obj, dict):
            raise GitHubLocatorError("GitHub response not an object")
        return obj

    def read_main_head(self) -> str:
        doc = self._get("/git/ref/heads/main")
        sha = (doc.get("object") or {}).get("sha")
        if doc.get("ref") != "refs/heads/main" or not _valid_sha(sha):
            raise GitHubLocatorError("could not prove main HEAD ref")
        return sha

    def _tree(self, sha: str) -> dict[str, dict]:
        if not _valid_sha(sha):
            raise GitHubLocatorError("invalid Git tree SHA")
        doc = self._get("/git/trees/" + sha)
        if doc.get("sha") != sha or doc.get("truncated") is not False:
            raise GitHubLocatorError("missing/truncated/mismatched Git tree")
        raw = doc.get("tree")
        if not isinstance(raw, list):
            raise GitHubLocatorError("Git tree list absent")
        entries = {}
        for item in raw:
            if not isinstance(item, dict):
                raise GitHubLocatorError("bad Git tree entry")
            name, typ, entry_sha = item.get("path"), item.get("type"), item.get("sha")
            if (
                not isinstance(name, str) or not PATH_COMPONENT.fullmatch(name)
                or name in entries or typ not in ("tree", "blob")
                or not _valid_sha(entry_sha)
            ):
                raise GitHubLocatorError("duplicate/unsafe Git tree entry")
            entries[name] = item
        return entries

    @staticmethod
    def _require_tree_entry(tree: dict, name: str, expected_type: str) -> str:
        entry = tree.get(name)
        if (
            not isinstance(entry, dict) or entry.get("type") != expected_type
            or not _valid_sha(entry.get("sha"))
        ):
            raise GitHubLocatorError(f"missing/deleted/wrong-type Git tree item: {name}")
        return entry["sha"]

    def pinned_source_tree(self, head_sha: str) -> dict[str, str]:
        """Read 3 nonrecursive trees via the immutable HEAD's commit/tree SHAs."""
        if not _valid_sha(head_sha):
            raise GitHubLocatorError("invalid pinned head")
        commit = self._get("/git/commits/" + head_sha)
        tree_sha = (commit.get("tree") or {}).get("sha")
        if commit.get("sha") != head_sha or not _valid_sha(tree_sha):
            raise GitHubLocatorError("Git commit/tree mismatch")
        root = self._tree(tree_sha)
        canons_sha = self._require_tree_entry(root, "canons", "tree")
        canons = self._tree(canons_sha)
        selected_sha = self._require_tree_entry(canons, "ASCENDANT", "tree")
        canon_files = self._tree(selected_sha)
        return {
            domain: self._require_tree_entry(canon_files, filename, "blob")
            for domain, filename in SOURCE_FILENAMES.items()
        }

    def read_source_blob(self, sha: str) -> str:
        """Immutable blob by SHA; verify Git SHA, size, base64, and strict UTF-8."""
        if not _valid_sha(sha):
            raise GitHubLocatorError("invalid Git blob SHA")
        doc = self._get("/git/blobs/" + sha)
        if (
            doc.get("sha") != sha
            or doc.get("encoding") != "base64"
            or type(doc.get("size")) is not int
            or not 0 <= doc["size"] <= MAX_JSON_BYTES
            or not isinstance(doc.get("content"), str)
        ):
            raise GitHubLocatorError("Git blob response metadata mismatch")
        try:
            # GitHub's base64 content can include newlines.
            raw = base64.b64decode("".join(doc["content"].split()), validate=True)
            text = raw.decode("utf-8", errors="strict")
        except (UnicodeError, binascii.Error, ValueError) as exc:
            raise GitHubLocatorError("invalid blob encoding") from exc
        if len(raw) != doc["size"] or _blob_sha(raw) != sha:
            raise GitHubLocatorError("Git source bytes do not match tree blob SHA")
        return text


def refresh_from_github(previous: Snapshot, client: GitHubReadClient) -> tuple[Snapshot, dict]:
    """Read pinned tree, fetch only changed blobs, reject HEAD races."""
    first_head = client.read_main_head()
    receipt = client.pinned_source_tree(first_head)
    if set(receipt) != set(SOURCE_ORDER):
        raise GitHubLocatorError("source-tree coverage incomplete")
    current = {domain: previous.segments[domain].source_sha for domain in SOURCE_ORDER}
    changed = {}
    for domain in SOURCE_ORDER:
        if receipt[domain] != current[domain]:
            changed[domain] = client.read_source_blob(receipt[domain])
    if client.read_main_head() != first_head:
        raise GitHubLocatorError("MAIN_MOVED_DURING_GITHUB_READ: discard all candidate routes")

    if first_head == previous.claimed_main_sha:
        if changed:
            raise GitHubLocatorError("same pinned commit has changed Git blobs")
        return previous, {
            "status": "ALREADY_PINNED",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "checked_main_sha": first_head,
            "changed_source_domains": [],
            "regenerated_physical_index_blobs": 0,
            "reused_physical_index_blobs": 14,
            "source_tree_from_pinned_commit": True,
            "freshness_is_only_point_in_time": True,
        }
    try:
        next_snapshot, report = rebuild(previous, first_head, receipt, changed)
    except IncrementalLocatorError as exc:
        raise GitHubLocatorError("candidate rebuild rejected") from exc
    report.update(
        status="PREVIEW_READY_WITH_GITHUB_TREE_EVIDENCE",
        source_tree_from_pinned_commit=True,
        source_blob_payloads_verified=True,
        main_head_observed_before_and_after_read=True,
        freshness_is_only_point_in_time=True,
        freshness_verified_for_future_route_uses=False,
        actionable_routes=False,
    )
    return next_snapshot, report


def _validate_cache_root(cache_root: Path) -> Path:
    root = ROOT.resolve()
    cache = cache_root.expanduser().resolve()
    if cache == root or cache.is_relative_to(root):
        raise GitHubLocatorError("preview cache must be outside the repository")
    if cache == Path(cache.anchor) or not cache.is_absolute():
        raise GitHubLocatorError("unsafe cache root")
    return cache


def publish_local_preview(
    snapshot: Snapshot, client: GitHubReadClient, cache_root: Path,
) -> dict:
    """Atomic immutable snapshot directory + pointer; no GitHub writes.

    A GitHub HEAD read occurs immediately before pointer replacement. The
    pointer is historical, non-actionable and MUST be rechecked at every use.
    """
    cache = _validate_cache_root(cache_root)
    manifest = preview_manifest(snapshot)
    if manifest.get("actionable_routes") is not False:
        raise GitHubLocatorError("unsafe preview")
    target_sha = snapshot.claimed_main_sha
    if not _valid_sha(target_sha):
        raise GitHubLocatorError("invalid target SHA")
    cache.mkdir(parents=True, exist_ok=True)
    snapshots = cache / "snapshots"
    snapshots.mkdir(exist_ok=True)
    target = snapshots / target_sha
    if target.exists():
        raise GitHubLocatorError("snapshot output exists; no overwrites")
    temp_path = Path(tempfile.mkdtemp(prefix=".staging-" + target_sha[:12] + "-", dir=cache))
    pointer_tmp = None
    try:
        output = write_preview(snapshot, temp_path / "bundle")
        if output["files_written"] != 15:
            raise GitHubLocatorError("index bundle output incomplete")
        # Recheck *after staging*, not only after Git blob downloads.
        if client.read_main_head() != target_sha:
            raise GitHubLocatorError("MAIN_MOVED_BEFORE_PUBLISH: no current pointer updated")
        # Rename on same filesystem is atomic; publish data before pointer.
        temp_path.rename(target)
        pointer = {
            "schema": 1,
            "kind": "LAST_STAGED_LOCATOR_PREVIEW_NOT_AN_ACTIVE_ROUTER",
            "claimed_main_sha": target_sha,
            "snapshot_relative_path": "snapshots/" + target_sha + "/bundle",
            "manifest_sha": _blob_sha(_canonical_bytes(manifest)),
            "authority_mode": "preview_only",
            "cutover_status": "BLOCKED",
            "actionable_routes": False,
            "freshness_verified_for_future_route_uses": False,
            "head_seen_at_last_publish_check": True,
        }
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=".preview-pointer-", suffix=".tmp",
            dir=cache, delete=False,
        ) as writer:
            pointer_tmp = Path(writer.name)
            writer.write(_canonical_bytes(pointer))
            writer.flush()
            os.fsync(writer.fileno())
        # A second post-staging HEAD check narrows the publish race window.
        # The pointer remains non-actionable because no check is a perpetual lease.
        if client.read_main_head() != target_sha:
            raise GitHubLocatorError("MAIN_MOVED_BEFORE_POINTER: no current pointer updated")
        os.replace(pointer_tmp, cache / POINTER_FILENAME)
        pointer_tmp = None
        if json.loads((cache / POINTER_FILENAME).read_text(encoding="utf-8")) != pointer:
            raise GitHubLocatorError("published preview-pointer verification failed")
        return {
            "status": "LOCAL_PREVIEW_ATOMICALLY_PUBLISHED",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "claimed_main_sha": target_sha,
            "directory": str(target),
            "files_written": output["files_written"] + 1,
            "source_commit_does_not_become_live_authority": True,
            "must_recheck_head_before_any_future_use": True,
        }
    finally:
        if pointer_tmp is not None:
            pointer_tmp.unlink(missing_ok=True)
        if temp_path.exists():
            shutil.rmtree(temp_path)


def _cli() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("inspect", "stage"))
    parser.add_argument("--cache-root", help="Local cache path outside repository (stage only)")
    parser.add_argument("--expected-main-sha",
                        help="Optional expected main SHA; mismatch aborts")
    args = parser.parse_args()
    try:
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        client = GitHubReadClient(token)
        seed = seed_snapshot()
        candidate, result = refresh_from_github(seed, client)
        if args.expected_main_sha and args.expected_main_sha != candidate.claimed_main_sha:
            raise GitHubLocatorError("current GitHub main differs from expected SHA")
        if args.command == "stage":
            if not args.cache_root:
                raise GitHubLocatorError("--cache-root required for local staging")
            if result["status"] == "ALREADY_PINNED":
                result["local_staging"] = "not_needed"
            else:
                result["local_staging"] = publish_local_preview(
                    candidate, client, Path(args.cache_root)
                )
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (GitHubLocatorError, IncrementalLocatorError, OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(_cli())
