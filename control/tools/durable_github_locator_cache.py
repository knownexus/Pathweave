#!/usr/bin/env python3
"""Phase 4f: durable, single-writer, non-authoritative locator preview cache.

All GitHub operations are read-only. A local flock protects preview staging and
pointer replacement; source content is private, sha-verified, outside the repo.
The cache NEVER proves current HEAD, source truth, character knowledge, or RP
permissions. Only a freshly pinned GitHub read transaction can establish those.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile

from github_pinned_locator_refresh import (
    GitHubReadClient, GitHubLocatorError, SOURCE_FILENAMES,
    _validate_cache_root, refresh_from_github,
)
from rebuild_canon_locator_preview import (
    ROOT, SOURCE_ORDER, Snapshot, Segment, IncrementalLocatorError,
    _blob_sha, _canonical_bytes, _make_segment, _valid_sha,
    preview_manifest, seed_snapshot, write_preview,
)

LOCK_NAME = ".preview-refresh.lock"
POINTER_NAME = "durable_last_staged_preview.json"
POINTER_KIND = "DURABLE_LOCATOR_PREVIEW_NOT_AN_ACTIVE_ROUTER"


class DurableLocatorError(ValueError):
    pass


def _read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise DurableLocatorError("expected JSON object in preview cache")
    return value


def _read_verified_source(path: Path, sha: str) -> str:
    if not _valid_sha(sha) or path.is_symlink() or not path.is_file():
        raise DurableLocatorError("missing/unsafe cached source blob")
    raw = path.read_bytes()
    if _blob_sha(raw) != sha:
        raise DurableLocatorError("cached Git source blob SHA mismatch")
    return raw.decode("utf-8", "strict")


def _fsync_dir(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


class DurableLocatorCache:
    """Exclusive, private, durable *preview* store on one local filesystem."""

    def __init__(self, root: Path):
        self.root = _validate_cache_root(root)
        self.pointer = self.root / POINTER_NAME
        self.sources = self.root / "source_blobs"
        self.snapshots = self.root / "snapshots"

    @contextmanager
    def writer_lock(self):
        if self.root.exists() and (self.root.is_symlink() or not self.root.is_dir()):
            raise DurableLocatorError("unsafe existing cache root")
        self.root.mkdir(mode=0o700, parents=True, exist_ok=True)
        if stat.S_IMODE(self.root.stat().st_mode) & 0o077:
            raise DurableLocatorError("cache root exposes private canon source data")
        flags = os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(self.root / LOCK_NAME, flags, 0o600)
        try:
            if os.fstat(fd).st_mode & 0o077:
                raise DurableLocatorError("unsafe preview lock permissions")
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise DurableLocatorError("PREVIEW_REFRESH_BUSY: another worker holds the lock") from exc
            try:
                for folder in (self.sources, self.snapshots):
                    if folder.exists() and (folder.is_symlink() or not folder.is_dir()):
                        raise DurableLocatorError("unsafe cached subdirectory")
                    folder.mkdir(mode=0o700, exist_ok=True)
                    if stat.S_IMODE(folder.stat().st_mode) & 0o077:
                        raise DurableLocatorError("cached private source directory too permissive")
                yield
            finally:
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    def _load_existing(self) -> Snapshot | None:
        if not self.pointer.exists():
            return None
        if self.pointer.is_symlink():
            raise DurableLocatorError("symlinked preview pointer is unsafe")
        pointer = _read_json(self.pointer)
        sha = pointer.get("claimed_main_sha")
        expected_path = f"snapshots/{sha}/bundle"
        if (
            pointer.get("schema") != 1 or pointer.get("kind") != POINTER_KIND
            or pointer.get("authority_mode") != "preview_only"
            or pointer.get("actionable_routes") is not False
            or pointer.get("freshness_verified_for_future_route_uses") is not False
            or not _valid_sha(sha)
            or pointer.get("snapshot_relative_path") != expected_path
            or not _valid_sha(pointer.get("manifest_sha"))
        ):
            raise DurableLocatorError("invalid/unsafe durable preview pointer")
        bundle = self.snapshots / sha / "bundle"
        if bundle.is_symlink() or not bundle.is_dir():
            raise DurableLocatorError("missing immutable preview snapshot")
        manifest_path = bundle / "manifest.json"
        raw = manifest_path.read_bytes()
        if _blob_sha(raw) != pointer["manifest_sha"]:
            raise DurableLocatorError("durable manifest blob SHA changed")
        manifest = _read_json(manifest_path)
        if (
            manifest.get("kind") != "INCREMENTAL_CANON_LOCATOR_STAGING_ONLY"
            or manifest.get("claimed_main_sha") != sha
            or manifest.get("authority_mode") != "preview_only"
            or manifest.get("actionable_routes") is not False
            or manifest.get("freshness_verified_by_tool") is not False
            or manifest.get("cutover_status") != "BLOCKED"
            or not isinstance(manifest.get("sources"), list)
            or len(manifest["sources"]) != len(SOURCE_ORDER)
        ):
            raise DurableLocatorError("invalid cached manifest scope/authority")
        segments = {}
        for domain, row in zip(SOURCE_ORDER, manifest["sources"]):
            source_path = "canons/ASCENDANT/" + SOURCE_FILENAMES[domain]
            source_sha = row.get("source_blob_sha")
            heading_path = f"headings/{domain}.json"
            body_path = f"body/{domain}.json"
            if (
                row.get("domain") != domain
                or row.get("source_path") != source_path
                or row.get("heading_path") != heading_path
                or row.get("body_path") != body_path
                or not _valid_sha(source_sha)
                or not _valid_sha(row.get("heading_blob_sha"))
                or not _valid_sha(row.get("body_blob_sha"))
            ):
                raise DurableLocatorError(f"{domain}: invalid source locator manifest")
            source = _read_verified_source(self.sources / source_sha, source_sha)
            computed = _make_segment(domain, source_path, source, source_sha)
            for rel, checksum, expected in (
                (heading_path, row["heading_blob_sha"], computed.headings),
                (body_path, row["body_blob_sha"], computed.body),
            ):
                target = bundle / rel
                if target.is_symlink() or not target.is_file():
                    raise DurableLocatorError("unsafe/missing cached index file")
                raw_part = target.read_bytes()
                if _blob_sha(raw_part) != checksum or raw_part != expected:
                    raise DurableLocatorError(f"{domain}: cached locator source correspondence failed")
            if row.get("indexed_lines") != len(source.splitlines(keepends=True)):
                raise DurableLocatorError(f"{domain}: cached line count does not match source")
            segments[domain] = Segment(domain, source_path, source_sha, source,
                                       computed.headings, computed.body)
        return Snapshot(sha, segments)

    def _store_source_blob(self, sha: str, text: str) -> None:
        raw = text.encode("utf-8")
        if _blob_sha(raw) != sha:
            raise DurableLocatorError("attempted to store unverified source content")
        target = self.sources / sha
        if target.exists():
            if _read_verified_source(target, sha) != text:
                raise DurableLocatorError("source cache SHA collision / tampering")
            return
        fd, temporary = tempfile.mkstemp(prefix=".source-", dir=self.sources)
        temp = Path(temporary)
        try:
            os.fchmod(fd, 0o600)
            with os.fdopen(fd, "wb") as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
            try:
                os.link(temp, target)
            except FileExistsError:
                # Another local writer outside the lock must not overwrite data.
                if _read_verified_source(target, sha) != text:
                    raise DurableLocatorError("existing source content failed verification")
            if _read_verified_source(target, sha) != text:
                raise DurableLocatorError("stored source reread differs")
            _fsync_dir(self.sources)
        finally:
            temp.unlink(missing_ok=True)

    def _check_existing_bundle(self, dest: Path, expected_manifest: dict, snapshot: Snapshot) -> None:
        """Permit recovery of an orphaned, *identical* snapshot after a crash."""
        if dest.is_symlink() or not dest.is_dir():
            raise DurableLocatorError("conflicting immutable snapshot path")
        bundle = dest / "bundle"
        manifest_path = bundle / "manifest.json"
        if not bundle.is_dir() or manifest_path.is_symlink():
            raise DurableLocatorError("incomplete existing snapshot")
        if _read_json(manifest_path) != expected_manifest:
            raise DurableLocatorError("existing immutable snapshot manifest differs")
        for row in expected_manifest["sources"]:
            seg = snapshot.segments[row["domain"]]
            for rel, expected in (
                (row["heading_path"], seg.headings), (row["body_path"], seg.body),
            ):
                path = bundle / rel
                if path.is_symlink() or not path.is_file() or path.read_bytes() != expected:
                    raise DurableLocatorError("existing immutable index content differs")

    def _publish(self, snapshot: Snapshot, client: GitHubReadClient) -> dict:
        manifest = preview_manifest(snapshot)
        sha = snapshot.claimed_main_sha
        target = self.snapshots / sha
        for segment in snapshot.segments.values():
            self._store_source_blob(segment.source_sha, segment.text)
        if not target.exists():
            temp_path = Path(tempfile.mkdtemp(prefix=".staging-", dir=self.snapshots))
            try:
                write_preview(snapshot, temp_path / "bundle")
                if client.read_main_head() != sha:
                    raise DurableLocatorError("MAIN_MOVED_BEFORE_DURABLE_STAGING")
                temp_path.rename(target)
                _fsync_dir(self.snapshots)
            finally:
                if temp_path.exists():
                    shutil.rmtree(temp_path)
        else:
            self._check_existing_bundle(target, manifest, snapshot)
        # A pointer cannot become live authority; even a successful update
        # is a historical marker, and readers must independently recheck main.
        if client.read_main_head() != sha:
            raise DurableLocatorError("MAIN_MOVED_BEFORE_DURABLE_POINTER")
        pointer = {
            "schema": 1, "kind": POINTER_KIND,
            "claimed_main_sha": sha,
            "snapshot_relative_path": f"snapshots/{sha}/bundle",
            "manifest_sha": _blob_sha(_canonical_bytes(manifest)),
            "authority_mode": "preview_only", "actionable_routes": False,
            "freshness_verified_for_future_route_uses": False,
        }
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=".pointer-", suffix=".tmp", dir=self.root, delete=False,
        ) as w:
            temporary = Path(w.name)
            try:
                os.fchmod(w.fileno(), 0o600)
                w.write(_canonical_bytes(pointer))
                w.flush()
                os.fsync(w.fileno())
            except Exception:
                temporary.unlink(missing_ok=True)
                raise
        try:
            if client.read_main_head() != sha:
                raise DurableLocatorError("MAIN_MOVED_BEFORE_ATOMIC_POINTER_SWAP")
            os.replace(temporary, self.pointer)
            _fsync_dir(self.root)
        finally:
            temporary.unlink(missing_ok=True)
        if _read_json(self.pointer) != pointer:
            raise DurableLocatorError("durable pointer reread mismatch")
        return {
            "status": "DURABLE_PREVIEW_PUBLISHED",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "claimed_main_sha": sha,
            "sources_persisted": len(SOURCE_ORDER),
            "indexed_files_in_snapshot": 15,
            "freshness_verified_for_future_route_uses": False,
        }

    def refresh(self, client: GitHubReadClient) -> dict:
        """Single-writer lock covers load, GitHub fetch, rebuild, and publish."""
        with self.writer_lock():
            previous = self._load_existing()
            had_pointer = previous is not None
            if previous is None:
                previous = seed_snapshot(ROOT)
            candidate, report = refresh_from_github(previous, client)
            if report["status"] == "ALREADY_PINNED" and had_pointer:
                # No new staging. Check head once more; still not a lasting lease.
                if client.read_main_head() != candidate.claimed_main_sha:
                    raise DurableLocatorError("MAIN_MOVED_DURING_CACHED_REFRESH")
                return {
                    **report, "status": "DURABLE_PREVIEW_UP_TO_DATE",
                    "cache_source": "previous_verified_commit_snapshot",
                    "actionable_routes": False,
                }
            result = self._publish(candidate, client)
            return {
                **report, "status": result["status"],
                "cache_source": "previous_verified_commit_snapshot" if had_pointer
                else "pinned_phase4_baseline",
                "publication": result,
                "actionable_routes": False,
                "freshness_verified_for_future_route_uses": False,
            }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-root", required=True,
                        help="New or existing private local directory outside repository")
    args = parser.parse_args()
    try:
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        client = GitHubReadClient(token)
        report = DurableLocatorCache(Path(args.cache_root)).refresh(client)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (DurableLocatorError, GitHubLocatorError, IncrementalLocatorError,
            OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
