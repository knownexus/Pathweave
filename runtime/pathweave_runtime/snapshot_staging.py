"""Offline discovery against explicitly selected local Git commits.

No remote fetch, server, model, production credentials or canon writes.
The caller is responsible for authenticity of its local repository and build.
"""
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
import re
import secrets
import tempfile
from urllib.parse import urlencode

from .canon import GitSnapshot
from .discovery import build, connect
from .retrieval_eval import evaluate as evaluate_retrieval
from .coverage_audit import coverage_report
from .unresolved_review import unresolved_review
from .anchor_cause import anchor_cause_report
from .anchor_dedup import anchor_dedup_report
from .anchor_review import anchor_review_groups
from .discovery_api import query_index
from .environment import IsolationError
from .isolated_host import IsolatedHost
from .local_staging import _fixture_environment


def _snapshot(repo, sha):
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise IsolationError("explicit full local commit required")
    snap = GitSnapshot.from_ref(repo, sha)
    if snap.sha != sha:
        raise IsolationError("local commit mismatch")
    return snap


class SnapshotStaging:
    """Single-threaded local harness; not a hosted authentication service."""
    def __init__(self, workspace, repo, canon_sha, runtime_sha):
        self.workspace = Path(workspace)
        self._repo = Path(repo).resolve(strict=True)
        self._runtime_sha = _snapshot(self._repo, runtime_sha).sha
        self._resource = secrets.token_hex(12)
        self._key = secrets.token_bytes(32)
        self._sessions = set()
        self._closed = False
        self._host, self._db = self._build(canon_sha)

    def _build(self, sha):
        snap = _snapshot(self._repo, sha)
        # Fresh database per candidate; failed builds never replace active data.
        path = self.workspace / (secrets.token_hex(16)+".sqlite")
        report = build(snap, path)
        if report["commit"] != sha:
            raise IsolationError("index build pin mismatch")
        query_index(path, "/v1/health", sha)
        config = replace(_fixture_environment("development", self._runtime_sha,
                                              self._resource), canon_sha=sha)
        baseline = _fixture_environment("production", self._runtime_sha, "fixture")

        def read(query, pin):
            target = "/v1/search?" + urlencode({"q": query, "limit": 20})
            return query_index(path, target, pin)

        def evaluate(query, pin):
            result = read(query, pin)
            return {"authority": "discovery_only", "indexed_commit": pin,
                    "returned_matches": len(result["data"]["results"]),
                    "limit": 20}

        return IsolatedHost(config, baseline, self._runtime_sha, sha,
                            self._key, read, evaluate), path

    def _ensure_open(self):
        if self._closed:
            raise IsolationError("snapshot harness closed")

    @property
    def canon_sha(self):
        self._ensure_open()
        return self._host.loaded_canon_sha

    def open_session(self):
        self._ensure_open()
        sid = secrets.token_urlsafe(24)
        token = self._host.open_session(sid)
        self._sessions.add(sid)
        return sid, token

    def dispatch(self, operation, sid, token, request):
        self._ensure_open()
        if not isinstance(sid, str) or sid not in self._sessions:
            raise IsolationError("unknown local session")
        return self._host.dispatch(operation, authenticated_session_id=sid,
                                   token=token, request=request)

    def refresh(self, sha):
        self._ensure_open()
        host, db = self._build(sha)
        self._host, self._db = host, db

    def retrieval_benchmark(self, k=10):
        """Owner-local lexical benchmark, not exposed as a session operation."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return evaluate_retrieval(db, _snapshot(self._repo, self.canon_sha), k=k)

    def coverage(self):
        """Read-only indexed coverage diagnostics; no character assertions."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return coverage_report(db, self.canon_sha)

    def unresolved_review(self, canon="ASCENDANT", include_items=False, limit=20,
                          participant_reason=None, anchor_reason=None, offset=0):
        """Bounded, revision-checked offline review; no source text by default."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return unresolved_review(db, self.canon_sha, canon=canon,
                                     include_items=include_items, limit=limit,
                                     participant_reason=participant_reason,
                                     anchor_reason=anchor_reason, offset=offset)

    def anchor_causes(self, canon="ASCENDANT"):
        """Aggregate unmatched anchor lookup causes; no raw citations exposed."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return anchor_cause_report(db, self.canon_sha, canon)

    def anchor_dedup(self, canon="ASCENDANT"):
        """Read-only distinct-key measurements without source identifiers."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return anchor_dedup_report(db, self.canon_sha, canon)

    def anchor_review(self, canon="ASCENDANT", kind="package", limit=10, offset=0):
        """Private bounded locator groups; never expose via live host."""
        self._ensure_open()
        with connect(self._db, readonly=True) as db:
            db.execute("BEGIN")
            return anchor_review_groups(db, self.canon_sha,
                                        canon=canon,kind=kind,limit=limit,offset=offset)

    def close(self):
        self._sessions.clear()
        self._closed = True


@contextmanager
def snapshot_staging(repo, canon_sha, runtime_sha):
    with tempfile.TemporaryDirectory(prefix="pathweave-snapshot-") as workspace:
        service = SnapshotStaging(workspace, repo, canon_sha, runtime_sha)
        try:
            yield service
        finally:
            service.close()
