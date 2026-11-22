"""Standalone environment policy checks; no network, secrets or writes.

Inputs must come from trusted deployment configuration, not request metadata.
Passing this check does not attest actual host or credential isolation.
"""
from dataclasses import dataclass, fields
import re
from typing import Mapping


class IsolationError(ValueError):
    pass


@dataclass(frozen=True)
class Environment:
    name: str
    application_id: str
    deployment_id: str
    endpoint_identity: str
    storage_identity: str
    signing_identity: str
    credential_identity: str
    credential_mode: str
    runtime_sha: str
    canon_sha: str
    tool_contract: str
    receipt_schema: str

    @classmethod
    def parse(cls, raw: Mapping[str, object]) -> "Environment":
        if not isinstance(raw, Mapping) or set(raw) != {f.name for f in fields(cls)}:
            raise IsolationError("missing or unexpected configuration fields")
        for value in raw.values():
            if not isinstance(value, str) or not value or value != value.strip():
                raise IsolationError("configuration values must be nonempty canonical strings")
        config = cls(**raw)
        config.validate()
        return config

    def validate(self) -> None:
        for f in fields(self):
            v = getattr(self, f.name)
            if not isinstance(v, str) or not v or v != v.strip():
                raise IsolationError("invalid configuration field: " + f.name)
        for key in ("application_id", "deployment_id", "endpoint_identity",
                    "storage_identity", "signing_identity", "credential_identity"):
            if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,127}", getattr(self, key)):
                raise IsolationError("canonical resource identifier required: " + key)
        if self.name not in {"production", "staging", "development"}:
            raise IsolationError("unknown environment")
        for sha in (self.runtime_sha, self.canon_sha):
            if not re.fullmatch(r"[0-9a-f]{40}", sha) or sha == "0" * 40:
                raise IsolationError("immutable commit SHA required")
        allowed = {"production": {"read-only", "read-write"},
                   "staging": {"read-only"}, "development": {"none"}}
        if self.credential_mode not in allowed[self.name]:
            raise IsolationError("credential mode not permitted")


def validate_isolation(candidate: Environment, production: Environment) -> None:
    """Compare trusted, canonical resource identifiers; not a host attestation."""
    production.validate()
    candidate.validate()
    if production.name != "production" or candidate.name == "production":
        raise IsolationError("production baseline and nonproduction candidate required")
    for key in ("application_id", "deployment_id", "endpoint_identity",
                "storage_identity", "signing_identity", "credential_identity"):
        if getattr(candidate, key).casefold() == getattr(production, key).casefold():
            raise IsolationError("shared production resource: " + key)


def require_operation(config: Environment, operation: str) -> None:
    """Default-deny gate for a future host adapter; no operation executed here."""
    config.validate()
    if operation in {"read", "evaluate"}:
        return
    if (operation in {"capture", "checkpoint", "sync"}
            and config.name == "production"
            and config.credential_mode == "read-write"):
        # Existing authorization and canon checks remain mandatory.
        return
    raise IsolationError("operation not permitted")


@dataclass(frozen=True)
class SessionBinding:
    environment: str
    application_id: str
    runtime_sha: str
    tool_contract: str
    receipt_schema: str
    signing_identity: str

    @classmethod
    def from_environment(cls, config: Environment) -> "SessionBinding":
        config.validate()
        return cls(config.name, config.application_id, config.runtime_sha,
                   config.tool_contract, config.receipt_schema, config.signing_identity)

    def require_compatible(self, config: Environment) -> None:
        """Compare an already authenticated binding; this is not signature verification."""
        if self != self.from_environment(config):
            raise IsolationError("session binding mismatch; explicit migration required")
