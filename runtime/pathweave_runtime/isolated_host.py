"""Nonproduction-only dispatch boundary. No production adapter or network client.

The host supplies verified canonical identities, pinned snapshot and build
identities, a candidate key and already authenticated session identifiers.
Handlers are trusted code; this adapter cannot attest their side effects.
"""
from dataclasses import dataclass, field, replace
from typing import Callable

from .environment import Environment, IsolationError, require_operation, validate_isolation
from .session_binding import issue_binding, verify_binding


@dataclass(frozen=True)
class IsolatedHost:
    config: Environment
    production_baseline: Environment
    loaded_runtime_sha: str
    loaded_canon_sha: str
    _key: bytes = field(repr=False)
    _read: Callable = field(repr=False)
    _evaluate: Callable = field(repr=False)

    def __post_init__(self):
        validate_isolation(self.config, self.production_baseline)
        if self.loaded_runtime_sha != self.config.runtime_sha:
            raise IsolationError("loaded runtime differs from configured build")
        if self.loaded_canon_sha != self.config.canon_sha:
            raise IsolationError("loaded canon differs from configured pin")
        if not isinstance(self._key, bytes) or len(self._key) < 32:
            raise IsolationError("invalid candidate binding key")
        if not callable(self._read) or not callable(self._evaluate):
            raise IsolationError("trusted handlers required")

    def open_session(self, authenticated_session_id: str) -> str:
        return issue_binding(self.config, authenticated_session_id, self._key)

    def dispatch(self, operation: str, *, authenticated_session_id: str,
                 token: str, request: dict):
        # Explicit allowlist independent of general production policy.
        if not isinstance(operation, str) or operation not in ("read", "evaluate"):
            raise IsolationError("nonproduction operation denied")
        require_operation(self.config, operation)
        verify_binding(token, self.config, authenticated_session_id, self._key)
        if type(request) is not dict:
            raise IsolationError("request must be a dictionary")
        # No caller-controlled route, environment, ref or handler selection.
        # Only bounded query text is supported by this initial adapter.
        if set(request) != {"query"} or not isinstance(request["query"], str):
            raise IsolationError("unsupported request fields")
        query = request["query"]
        if not query.strip() or len(query) > 8192:
            raise IsolationError("invalid query")
        handler = self._read if operation == "read" else self._evaluate
        return handler(query, self.loaded_canon_sha)

    def refresh(self, *, verified_canon_sha: str,
                read_handler: Callable, evaluate_handler: Callable):
        """Return a new adapter after host verification; old instance unchanged."""
        return replace(self, config=replace(self.config, canon_sha=verified_canon_sha),
                       loaded_canon_sha=verified_canon_sha,
                       _read=read_handler, _evaluate=evaluate_handler)
