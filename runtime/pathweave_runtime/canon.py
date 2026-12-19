"""Pinned canon access primitives.

The runtime deliberately reads one Git commit rather than the working tree so a
scene packet cannot accidentally combine files from different repository
revisions.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
from typing import Mapping


class RegistryError(ValueError):
    """The canon registry is missing or structurally ambiguous."""


@dataclass(frozen=True)
class Registry:
    primary: str
    branches: Mapping[str, str]

    @classmethod
    def parse(cls, text: str) -> "Registry":
        primary_matches = re.findall(
            r"^primary:\s*([A-Za-z0-9_-]+)\s*$", text, flags=re.MULTILINE
        )
        if len(primary_matches) != 1:
            raise RegistryError("registry must contain exactly one primary canon")

        branches_match = re.search(
            r"^branches:\s*\n(.*?)(?=^\S|\Z)",
            text,
            flags=re.MULTILINE | re.DOTALL,
        )
        if not branches_match:
            raise RegistryError("registry is missing branches")

        body = branches_match.group(1)
        starts = list(re.finditer(r"^  ([A-Za-z0-9_-]+):\s*$", body, re.MULTILINE))
        branches: dict[str, str] = {}
        for index, match in enumerate(starts):
            end = starts[index + 1].start() if index + 1 < len(starts) else len(body)
            section = body[match.end() : end]
            paths = re.findall(r"^    path:\s*(\S+)\s*$", section, re.MULTILINE)
            canon_id = match.group(1).upper()
            if len(paths) != 1:
                raise RegistryError(f"canon {canon_id} must have exactly one path")
            path = paths[0]
            if not re.fullmatch(r"canons/[A-Za-z0-9_-]+", path):
                raise RegistryError(f"invalid canon path for {canon_id}: {path}")
            if canon_id in branches:
                raise RegistryError(f"duplicate canon id: {canon_id}")
            branches[canon_id] = path

        primary = primary_matches[0].upper()
        if primary not in branches:
            raise RegistryError(f"primary canon {primary} is not registered")
        return cls(primary=primary, branches=branches)

    def resolve(self, requested: str | None = None) -> tuple[str, str]:
        canon_id = (requested or self.primary).upper()
        try:
            return canon_id, self.branches[canon_id]
        except KeyError as exc:
            raise RegistryError(f"unknown canon: {canon_id}") from exc


class GitSnapshot:
    """Read UTF-8 files from one immutable local Git commit.

    Network verification of live `main` remains the responsibility of the
    Pathweave startup/write gate. Once a SHA is pinned, this class prevents
    runtime reads from drifting to a moving checkout.
    """

    def __init__(self, repo: str | Path, sha: str):
        self.repo = Path(repo)
        self.sha = sha
        if not re.fullmatch(r"[0-9a-fA-F]{40}", sha):
            raise ValueError("sha must be a full 40-character commit id")

    @classmethod
    def from_ref(cls, repo: str | Path, ref: str = "HEAD") -> "GitSnapshot":
        repo_path = Path(repo)
        result = subprocess.run(
            ["git", "rev-parse", f"{ref}^{{commit}}"],
            cwd=repo_path,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        if result.returncode:
            raise RuntimeError(f"unable to resolve git ref {ref!r}")
        return cls(repo_path, result.stdout.strip())

    def read_text(self, path: str) -> str:
        if path.startswith("/") or ".." in Path(path).parts:
            raise ValueError(f"unsafe repository path: {path}")
        result = subprocess.run(
            ["git", "show", f"{self.sha}:{path}"],
            cwd=self.repo,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if result.returncode:
            raise FileNotFoundError(f"{path} is unavailable at {self.sha}")
        try:
            return result.stdout.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError(f"{path} is not valid UTF-8") from exc


@dataclass(frozen=True)
class CanonAccess:
    snapshot: GitSnapshot
    canon_id: str
    canon_path: str

    @classmethod
    def resolve(
        cls, snapshot: GitSnapshot, requested_canon: str | None = None
    ) -> "CanonAccess":
        registry = Registry.parse(snapshot.read_text("control/branch_registry.yaml"))
        canon_id, canon_path = registry.resolve(requested_canon)
        return cls(snapshot=snapshot, canon_id=canon_id, canon_path=canon_path)

    def read(self, relative_path: str) -> str:
        return self.snapshot.read_text(f"{self.canon_path}/{relative_path}")

    def current_state(self) -> str:
        return self.read("00_CURRENT_STATE.md")

    def live_ledger(self) -> str:
        return self.read("11_LIVE_SESSION_LEDGER.md")
