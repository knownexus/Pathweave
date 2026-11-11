#!/usr/bin/env python3
"""Read immutable historical Git objects for non-authoritative retrieval tests.

The optimisation branch intentionally does not contain all newer ASCENDANT
reference/transcript files. Never copy them into branch canon, silently use a
moving HEAD, or interpret their contents as current RP authority.

At the repository root, read a pinned Git commit's exact blob via local git.
This requires that commit to have been fetched beforehand. For tamper tests
a separate temporary fixture root is used and its exact local bytes are
checked against the expected Git blob SHA. This helper makes no network calls.
"""
from __future__ import annotations

from pathlib import Path
import re
import subprocess

from route_canon_heading_locator import ROOT, OBSERVED_MAIN, _blob_sha

_SHA40 = re.compile(r"^[0-9a-f]{40}$")


class PinnedEvidenceError(ValueError):
    pass


def pinned_source_bytes(
    relative: str,
    expected_blob_sha: str,
    fixture_root: Path = ROOT,
) -> bytes:
    if (
        not isinstance(relative, str)
        or not relative.startswith("canons/ASCENDANT/")
        or ".." in Path(relative).parts
        or relative.startswith("/")
        or not isinstance(expected_blob_sha, str)
        or not _SHA40.fullmatch(expected_blob_sha)
    ):
        raise PinnedEvidenceError("invalid historical source path or blob SHA")
    root = fixture_root.resolve()
    if root == ROOT.resolve():
        # No fallback to GitHub main, moving paths, or in-branch files.
        # A missing pinned commit is a hard failure with a recovery step.
        try:
            proc = subprocess.run(
                ["git", "-C", str(ROOT), "show", f"{OBSERVED_MAIN}:{relative}"],
                capture_output=True, check=False, timeout=30,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise PinnedEvidenceError("pinned Git object read failed") from exc
        if proc.returncode != 0:
            raise PinnedEvidenceError(
                "pinned historical Git commit/blob unavailable; "
                "fetch the immutable commit before running offline tests"
            )
        raw = proc.stdout
    else:
        # Strictly local data used by simulated missing/corrupt/symlink tests.
        file = root / relative
        if (
            file.is_symlink()
            or not file.is_file()
            or not file.resolve().is_relative_to(root)
        ):
            raise PinnedEvidenceError("missing, unsafe or symlinked fixture source")
        raw = file.read_bytes()
    if _blob_sha(raw) != expected_blob_sha:
        raise PinnedEvidenceError("historical source does not match pinned Git blob SHA")
    return raw


def pinned_source_text(
    relative: str, expected_blob_sha: str, fixture_root: Path = ROOT,
) -> str:
    raw = pinned_source_bytes(relative, expected_blob_sha, fixture_root)
    try:
        return raw.decode("utf-8", errors="strict")
    except UnicodeError as exc:
        raise PinnedEvidenceError("non-UTF-8 historical source blob") from exc
