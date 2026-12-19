"""Parse live-ledger state without turning every PENDING item into story canon."""
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable


_ENTRY_HEADING = re.compile(
    r"^(#{2,4})\s+([A-Z][A-Z0-9-]+)\s+—\s+(.+?)\s*$", re.MULTILINE
)
_STATUS = re.compile(r"^\*\*Status:\*\*\s*(.+?)\s*$", re.MULTILINE)


def _plain(value: str) -> str:
    return value.replace("`", "").replace("**", "").strip().rstrip(".")


def _kind(entry_id: str) -> str:
    if "COVERAGE-REPAIR" in entry_id:
        return "coverage_repair"
    if "-CP-" in entry_id:
        return "checkpoint"
    if "-SYNC-" in entry_id:
        return "sync"
    if "-INDEX-" in entry_id:
        return "index"
    return "other"


@dataclass(frozen=True)
class LedgerEntry:
    entry_id: str
    title: str
    status: str
    body: str
    kind: str
    source: str | None = None

    @property
    def is_pending(self) -> bool:
        state = self.status.upper()
        if "MERGED" in state or "COMPLETE" in state:
            return False
        return "PENDING" in state or "PARTIAL" in state

    @property
    def is_story_override_candidate(self) -> bool:
        """Whether the entry may carry an unmerged story-state delta.

        Coverage-repair entries describe evidence gaps, not story truth. PARTIAL
        sync records summarize maintenance transactions and are likewise not
        direct fact overrides. Checkpoints, index discoveries, and explicitly
        classified miscellaneous entries can carry exact unmerged story deltas.
        """
        return self.is_pending and self.kind in {"checkpoint", "index", "other"}

    def mentions_any(self, labels: Iterable[str]) -> bool:
        haystack = f"{self.title}\n{self.body}"
        for label in labels:
            label = label.strip()
            if not label:
                continue
            pattern = rf"(?<![\w]){re.escape(label)}(?![\w])"
            if re.search(pattern, haystack, flags=re.IGNORECASE):
                return True
        return False

    def as_dict(self) -> dict[str, object]:
        # PENDING story entries override stale long-term canon for the exact facts
        # they change. The body therefore has to travel with the runtime packet;
        # metadata alone is not enough for generation/annotation to apply it.
        return {
            "entry_id": self.entry_id,
            "title": self.title,
            "status": self.status,
            "kind": self.kind,
            "story_override_candidate": self.is_story_override_candidate,
            "source": self.source,
            "body": self.body,
        }


def parse_ledger(text: str, *, source: str | None = None) -> tuple[LedgerEntry, ...]:
    headings = list(_ENTRY_HEADING.finditer(text))
    entries: list[LedgerEntry] = []
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        body = text[match.end() : end].strip()
        status_match = _STATUS.search(body)
        status = _plain(status_match.group(1)) if status_match else "UNSPECIFIED"
        entry_id = match.group(2)
        entries.append(
            LedgerEntry(
                entry_id=entry_id,
                title=match.group(3).strip(),
                status=status,
                body=body,
                kind=_kind(entry_id),
                source=source,
            )
        )
    return tuple(entries)


def pending_story_entries(
    text: str, *, source: str | None = None
) -> tuple[LedgerEntry, ...]:
    return tuple(
        entry
        for entry in parse_ledger(text, source=source)
        if entry.is_story_override_candidate
    )
