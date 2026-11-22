"""Authenticated session bindings for future isolated host adapters.

Not integrated with the deployed plugin. Keys and session IDs must be supplied
by the trusted host. Tokens bind identity, not authorization or canon facts.
"""
from dataclasses import asdict
import hashlib
import hmac
import json
import re

from .environment import Environment, IsolationError, SessionBinding


_DOMAIN = b"pathweave/session-binding/v1\x00"


def _key(key: bytes) -> None:
    if not isinstance(key, bytes) or len(key) < 32:
        raise IsolationError("binding key must contain at least 32 bytes")


def _session_id(session_id: str) -> None:
    if not isinstance(session_id, str) or not re.fullmatch(
            r"[a-zA-Z0-9_-]{16,128}", session_id):
        raise IsolationError("invalid host session identifier")


def _payload(config: Environment, session_id: str) -> bytes:
    _session_id(session_id)
    binding = SessionBinding.from_environment(config)
    # A canon refresh intentionally does not change this binding.
    # Deployment is excluded to permit a verified identical-build restart.
    return json.dumps({"schema": 1, "session_id": session_id,
                       "binding": asdict(binding)},
                      sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def issue_binding(config: Environment, session_id: str, key: bytes) -> str:
    _key(key)
    payload = _payload(config, session_id)
    signature = hmac.new(key, _DOMAIN + payload, hashlib.sha256).hexdigest()
    return payload.hex() + "." + signature


def verify_binding(token: str, config: Environment, session_id: str,
                   key: bytes) -> SessionBinding:
    _key(key)
    expected = _payload(config, session_id)
    if not isinstance(token, str) or len(token) != len(expected)*2+65:
        raise IsolationError("invalid binding token")
    encoded, separator, signature = token.partition(".")
    if (separator != "." or not re.fullmatch(r"[0-9a-f]+", encoded)
            or not re.fullmatch(r"[0-9a-f]{64}", signature)):
        raise IsolationError("invalid binding token")
    payload = bytes.fromhex(encoded)
    digest = hmac.new(key, _DOMAIN + payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, digest):
        raise IsolationError("binding authentication failed")
    if not hmac.compare_digest(payload, expected):
        raise IsolationError("binding context mismatch")
    return SessionBinding.from_environment(config)


def require_separate_keys(production_key: bytes, candidate_key: bytes) -> None:
    """Compare actual supplied key bytes without logging or serializing them."""
    _key(production_key)
    _key(candidate_key)
    if hmac.compare_digest(production_key, candidate_key):
        raise IsolationError("shared production signing key")
