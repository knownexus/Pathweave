"""Compile the mandatory live-session operating rules into a compact scene bundle."""
from __future__ import annotations

from dataclasses import dataclass
import re

from .canon import CanonAccess
from .characters import SourceExcerpt


def _section(text: str, heading_fragment: str) -> str | None:
    headings = list(re.finditer(r"^(#{1,4})\s+(.+?)\s*$", text, re.MULTILINE))
    fragment = heading_fragment.casefold()
    for index, heading in enumerate(headings):
        if fragment not in heading.group(2).casefold():
            continue
        level = len(heading.group(1))
        end = len(text)
        for later in headings[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        return text[heading.start() : end].strip()
    return None


def _numbered_item(text: str, number: int, title_fragment: str) -> str | None:
    pattern = re.compile(
        rf"^{number}\.\s+\*\*(.+?)\*\*(.*?)(?=^{number + 1}\.\s+\*\*|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    fragment = title_fragment.casefold()
    for match in pattern.finditer(text):
        if fragment in match.group(1).casefold():
            return match.group(0).strip()
    return None


def _join(items: list[str | None]) -> str:
    return "\n\n---\n\n".join(item for item in items if item)


@dataclass(frozen=True)
class RuntimeRulesBundle:
    sources: tuple[SourceExcerpt, ...] = ()
    complete: bool = False

    def as_dict(self) -> dict[str, object]:
        return {
            "complete": self.complete,
            "sources": [source.as_dict() for source in self.sources],
        }


class RuntimeRulesCompiler:
    """Read only the rule passages needed on ordinary live-generation turns."""

    CONTROL = "control/00b_Project_Instructions_and_Session_Rules.md"
    CORE = "07_Rules_and_System_Mechanics.md"
    COMMUNICATION = "07a_Communication_and_Knowledge_Invariants.md"

    def __init__(self, canon: CanonAccess):
        self.canon = canon

    def _control_rules(self) -> SourceExcerpt | None:
        try:
            text = self.canon.snapshot.read_text(self.CONTROL)
        except FileNotFoundError:
            return None
        excerpt = _join(
            [
                _section(text, "6. Continuity and knowledge discipline"),
                _section(text, "7. Roleplay portrayal and player agency"),
                _section(text, "8. Vex-chat"),
                _section(text, "9. OOC and control syntax"),
            ]
        )
        if not excerpt:
            return None
        return SourceExcerpt(
            path=self.CONTROL,
            grounding_sha=self.canon.snapshot.sha,
            authority="project_session_rules",
            text=excerpt,
        )

    def _core_rules(self) -> SourceExcerpt | None:
        try:
            text = self.canon.read(self.CORE)
        except FileNotFoundError:
            return None
        excerpt = _join(
            [
                _section(text, "ASCENDANT narrative-camera controls"),
                _numbered_item(text, 13, "Script/novel-style output format"),
                _section(text, "Dialogue continuity validation (ASCENDANT)"),
            ]
        )
        if not excerpt:
            return None
        return SourceExcerpt(
            path=f"{self.canon.canon_path}/{self.CORE}",
            grounding_sha=self.canon.snapshot.sha,
            authority="core_roleplay_rules",
            text=excerpt,
        )

    def _communication_rules(self) -> SourceExcerpt | None:
        if self.canon.canon_id != "ASCENDANT":
            return None
        try:
            text = self.canon.read(self.COMMUNICATION)
        except FileNotFoundError:
            return None
        excerpt = _join(
            [
                _section(text, "Core invariant"),
                _section(text, "2. Vex-chat"),
                _section(text, "Knowledge-boundary safeguards"),
                _section(text, "Relationship and consent safeguards"),
                _section(text, "Generation checklist"),
                _section(text, "Rendering reminder"),
            ]
        )
        if not excerpt:
            return None
        return SourceExcerpt(
            path=f"{self.canon.canon_path}/{self.COMMUNICATION}",
            grounding_sha=self.canon.snapshot.sha,
            authority="communication_knowledge_invariants",
            text=excerpt,
        )

    def compile(self) -> RuntimeRulesBundle:
        sources = tuple(
            source
            for source in (
                self._control_rules(),
                self._core_rules(),
                self._communication_rules(),
            )
            if source is not None
        )
        authorities = {source.authority for source in sources}
        required = {"project_session_rules", "core_roleplay_rules"}
        if self.canon.canon_id == "ASCENDANT":
            required.add("communication_knowledge_invariants")
        return RuntimeRulesBundle(
            sources=sources,
            complete=required.issubset(authorities),
        )
