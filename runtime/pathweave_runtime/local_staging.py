"""Offline, synthetic staging service for lifecycle tests, not a hosted server."""
from contextlib import contextmanager
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import secrets
import sqlite3
import tempfile

from .environment import Environment, IsolationError
from .isolated_host import IsolatedHost


def _fixture_environment(name, sha, resource):
    prefix = name + "-" + resource
    return Environment(name, prefix+"-app", prefix+"-deploy",
                       prefix+"-endpoint", prefix+"-store", prefix+"-signing",
                       prefix+"-credential", "none" if name == "development"
                       else "read-write", sha, sha, "fixture-v1", "fixture-v1")


def _digest(data):
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


class LocalStaging:
    """Owns a fresh workspace and synthetic corpus; no external credentials.

    This is an in-process service harness, not an authentication server.
    No arbitrary repository paths, SQL, file destinations or network routes
    are accepted from requests.
    """
    def __init__(self, workspace, documents, runtime_sha):
        self.workspace = Path(workspace)
        self._runtime_sha = runtime_sha
        self._resource = secrets.token_hex(12)
        self._key = secrets.token_bytes(32)
        self._sessions = set()
        self._db = self.workspace / "staging.sqlite"
        self._closed = False
        self._host = self._build(documents)

    def _build(self, documents):
        if type(documents) is not dict or not documents or any(
                type(k) is not str or type(v) is not str or not k
                for k, v in documents.items()):
            raise IsolationError("synthetic document mapping required")
        payload = json.dumps(documents, sort_keys=True, ensure_ascii=True)
        # Fixture SHA is a content identifier, not a Git commit attestation.
        sha = hashlib.sha1(payload.encode("ascii")).hexdigest()
        config = replace(_fixture_environment("development", self._runtime_sha,
                                              self._resource), canon_sha=sha)
        baseline = _fixture_environment("production", self._runtime_sha, "fixture")
        rows = tuple(sorted(documents.items()))

        def read(query, pin):
            return {"authority": "synthetic_only", "canon_sha": pin,
                    "matches": [k for k, v in rows if query.casefold() in v.casefold()]}

        def evaluate(query, pin):
            result = read(query, pin)
            return {"authority": "synthetic_only", "canon_sha": pin,
                    "match_count": len(result["matches"])}

        return IsolatedHost(config, baseline, self._runtime_sha, sha,
                            self._key, read, evaluate)

    def _ensure_open(self):
        if self._closed:
            raise IsolationError("local service closed")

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
        result = self._host.dispatch(operation, authenticated_session_id=sid,
                                     token=token, request=request)
        # Store only operation, pin and query digest; no secret or raw query.
        with sqlite3.connect(self._db) as db:
            db.execute("CREATE TABLE IF NOT EXISTS audit (operation TEXT, pin TEXT, digest TEXT)")
            db.execute("INSERT INTO audit VALUES (?, ?, ?)",
                       (operation, result["canon_sha"], _digest(request["query"])))
        return result

    def refresh(self, documents):
        self._ensure_open()
        candidate = self._build(documents)
        self._host = candidate

    def close(self):
        self._sessions.clear()
        self._closed = True


@contextmanager
def local_staging(documents, runtime_sha):
    """Create and clean up a private temporary workspace."""
    with tempfile.TemporaryDirectory(prefix="pathweave-offline-") as workspace:
        service = LocalStaging(workspace, documents, runtime_sha)
        try:
            yield service
        finally:
            service.close()
