"""Conservative extraction of explicit current mechanical facts."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import re
from typing import TYPE_CHECKING

from .canon import CanonAccess

if TYPE_CHECKING:
    from .characters import CharacterBundle


class MechanicalStatus(str, Enum):
    CURRENT = "CURRENT"
    SNAPSHOT = "SNAPSHOT"
    UNRESOLVED = "UNRESOLVED"


@dataclass(frozen=True)
class MechanicalFact:
    entity_id: str
    field: str
    value: str
    status: MechanicalStatus
    source_path: str
    grounding_sha: str
    note: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "entity_id": self.entity_id,
            "field": self.field,
            "value": self.value,
            "status": self.status.value,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "note": self.note,
        }


def _plain(value: str) -> str:
    value = value.replace("**", "").replace("`", "").strip()
    return re.sub(r"\s+", " ", value)


def normalize_mechanical_value(value: object) -> str:
    text = _plain(str(value)).casefold()
    text = text.replace("[", "").replace("]", "")
    text = text.replace(",", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _field_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def _section_one(text: str) -> str:
    start = re.search(r"^##\s+SECTION 1\b.*$", text, re.MULTILINE | re.IGNORECASE)
    if not start:
        return ""
    end = re.search(
        r"^##\s+SECTION 2\b.*$",
        text[start.end() :],
        re.MULTILINE | re.IGNORECASE,
    )
    stop = start.end() + end.start() if end else len(text)
    return text[start.start() : stop]


def _subsection(text: str, number: str) -> str:
    heading = re.search(
        rf"^###\s+{re.escape(number)}\b.*$", text, re.MULTILINE | re.IGNORECASE
    )
    if not heading:
        return ""
    later = re.search(r"^###\s+", text[heading.end() :], re.MULTILINE)
    stop = heading.end() + later.start() if later else len(text)
    return text[heading.start() : stop]


def _current_status_section(text: str) -> str:
    """Return only a cover record's explicit Current status block."""
    heading = re.search(
        r"^##\s+Current status\b.*$",
        text,
        re.MULTILINE | re.IGNORECASE,
    )
    if not heading:
        return ""
    later = re.search(r"^##\s+", text[heading.end() :], re.MULTILINE)
    stop = heading.end() + later.start() if later else len(text)
    return text[heading.start() : stop]


def _two_column_table(text: str, first_header: str, second_header: str) -> tuple[tuple[str, str], ...]:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        cells = tuple(_plain(cell) for cell in line.strip().strip("|").split("|"))
        if tuple(cell.casefold() for cell in cells[:2]) != (
            first_header.casefold(),
            second_header.casefold(),
        ):
            continue
        rows: list[tuple[str, str]] = []
        for candidate in lines[index + 2 :]:
            stripped = candidate.strip()
            if not stripped.startswith("|"):
                break
            values = tuple(_plain(cell) for cell in stripped.strip("|").split("|"))
            if len(values) >= 2 and values[0] and values[1]:
                rows.append((values[0], values[1]))
        return tuple(rows)
    return ()


def _fact_exists(facts: list[MechanicalFact], field: str) -> bool:
    key = _field_key(field)
    return any(_field_key(fact.field) == key for fact in facts)


class MechanicsRegistry:
    def __init__(self, facts: tuple[MechanicalFact, ...] = ()):
        self.facts = facts
        self._by_key: dict[tuple[str, str], MechanicalFact] = {}
        for fact in facts:
            self._by_key[(fact.entity_id, _field_key(fact.field))] = fact

    def fact(self, entity_id: str, field: str) -> MechanicalFact | None:
        return self._by_key.get((entity_id, _field_key(field)))

    def as_dict(self) -> dict[str, object]:
        return {"facts": [fact.as_dict() for fact in self.facts]}


class MechanicsCompiler:
    """Compile explicit current scalars without recalculating or inferring values."""

    SHEETS = {
        "PHILL": "02_Phill_Stat_Sheet.md",
        "MIRA": "02b_Mira_Stat_Sheet.md",
    }

    def __init__(self, canon: CanonAccess):
        self.canon = canon

    def _compile_sheet(self, entity_id: str, relative_path: str) -> tuple[MechanicalFact, ...]:
        try:
            text = self.canon.read(relative_path)
        except FileNotFoundError:
            return ()
        current = _section_one(text)
        if not current:
            return ()
        source_path = f"{self.canon.canon_path}/{relative_path}"
        facts: list[MechanicalFact] = []
        progression_levels: dict[str, str] = {}

        identity = _subsection(current, "1.1")
        for field, value in _two_column_table(identity, "Field", "Value"):
            facts.append(
                MechanicalFact(
                    entity_id=entity_id,
                    field=field,
                    value=value,
                    status=MechanicalStatus.CURRENT,
                    source_path=source_path,
                    grounding_sha=self.canon.snapshot.sha,
                )
            )

            # Expose only scalar fragments that are literally encoded in the
            # authoritative progression row. This avoids forcing the annotator to
            # reproduce a full class/race string when the draft asserts just a
            # level or grade, while still avoiding arithmetic or progression
            # inference.
            folded_field = field.casefold()
            if folded_field in {"race", "class", "profession"}:
                level = re.search(r"\bLevel\s+([0-9,]+)\b", value, re.IGNORECASE)
                if level:
                    progression_levels[folded_field] = level.group(1).replace(",", "")
                    facts.append(
                        MechanicalFact(
                            entity_id=entity_id,
                            field=f"{field} level",
                            value=level.group(1),
                            status=MechanicalStatus.CURRENT,
                            source_path=source_path,
                            grounding_sha=self.canon.snapshot.sha,
                            note=(
                                "Extracted verbatim from the explicit 'Level N' token "
                                "in the current identity/progression row; no arithmetic "
                                "or progression inference was performed."
                            ),
                        )
                    )

            if folded_field == "class":
                class_grade = re.search(r"\b([A-Z])-grade\b", value, re.IGNORECASE)
                if class_grade:
                    facts.append(
                        MechanicalFact(
                            entity_id=entity_id,
                            field="Class grade",
                            value=f"{class_grade.group(1).upper()}-grade",
                            status=MechanicalStatus.CURRENT,
                            source_path=source_path,
                            grounding_sha=self.canon.snapshot.sha,
                            note=(
                                "Copied from the literal '<letter>-grade' marker in "
                                "the current Class row; no grade inference was performed."
                            ),
                        )
                    )

            if folded_field == "race":
                race_grade = re.search(
                    r"\(([A-Z])\)\]?\s*(?:—|-)\s*Level\b",
                    value,
                    re.IGNORECASE,
                )
                if race_grade:
                    facts.append(
                        MechanicalFact(
                            entity_id=entity_id,
                            field="Race grade",
                            value=f"{race_grade.group(1).upper()}-grade",
                            status=MechanicalStatus.CURRENT,
                            source_path=source_path,
                            grounding_sha=self.canon.snapshot.sha,
                            note=(
                                "Normalized only the explicit '(X)' race-grade marker "
                                "from the current Race row to 'X-grade'; no evolution "
                                "or progression inference was performed."
                            ),
                        )
                    )

        # Some authoritative sheets state one current grade ceiling for all three
        # progression tracks in prose even when the Class/Profession table rows do
        # not repeat the grade marker. Accept that statement only when its literal
        # Race/Class/Profession levels exactly agree with the current table. This
        # avoids inferring grade from a level number or trusting stale prose.
        current_plain = _plain(current)
        shared_grade = re.search(
            r"Current level status:\s*Race/Class/Profession\s+"
            r"([0-9,]+)/([0-9,]+)/([0-9,]+)\s+remains\s+the\s+last\s+and\s+current\s+"
            r"confirmed\b[^.]*\.\s*[^.]*\b([A-Z])-grade ceiling\b",
            current_plain,
            re.IGNORECASE,
        )
        if shared_grade:
            stated_levels = tuple(
                shared_grade.group(index).replace(",", "") for index in (1, 2, 3)
            )
            table_levels = tuple(
                progression_levels.get(name) for name in ("race", "class", "profession")
            )
            if table_levels == stated_levels:
                grade = f"{shared_grade.group(4).upper()}-grade"
                for field in ("Race grade", "Class grade", "Profession grade"):
                    if _fact_exists(facts, field):
                        continue
                    facts.append(
                        MechanicalFact(
                            entity_id=entity_id,
                            field=field,
                            value=grade,
                            status=MechanicalStatus.CURRENT,
                            source_path=source_path,
                            grounding_sha=self.canon.snapshot.sha,
                            note=(
                                "Copied from the explicit current-level-status statement "
                                "that Race/Class/Profession remain at the stated grade "
                                "ceiling, after verifying its three literal levels match "
                                "the current table; no grade inference from level numbers "
                                "was performed."
                            ),
                        )
                    )

        attributes = _subsection(current, "1.2")
        attributes_plain = _plain(attributes)

        # Represent explicit known-unknowns as current *state* facts rather than
        # fabricating the absent values themselves. This lets a draft correctly
        # say that a value is unreconciled while a concrete invented value remains
        # unresolved and therefore fail-closed in deterministic validation.
        if re.search(
            r"resulting native attribute totals, resource pools and unspent Free Points "
            r"were not numerically reconciled",
            attributes_plain,
            re.IGNORECASE,
        ):
            for field in (
                "Native attribute totals reconciliation state",
                "Resource pools reconciliation state",
                "Unspent Free Points reconciliation state",
            ):
                facts.append(
                    MechanicalFact(
                        entity_id=entity_id,
                        field=field,
                        value="not numerically reconciled",
                        status=MechanicalStatus.CURRENT,
                        source_path=source_path,
                        grounding_sha=self.canon.snapshot.sha,
                        note=(
                            "Copied from the explicit currentization statement; this "
                            "records the current uncertainty state, not a derived value."
                        ),
                    )
                )

        # Section 1 labels this block as the active percentage stack. Copy the
        # literal multipliers only; do not derive percentages or apply them to any
        # attribute/resource value.
        active_stack = re.search(
            r"\*\*Active percentage stack after the Aeon True Blessing:\*\*"
            r"(?P<body>.*?)(?=\n\*\*Per-level progression|\Z)",
            attributes,
            re.IGNORECASE | re.DOTALL,
        )
        if active_stack:
            multiplier_fields = {
                "normal attributes": "Normal attribute multiplier",
                "vitality": "Vitality multiplier",
                "wisdom": "Wisdom multiplier",
                "willpower": "Willpower multiplier",
            }
            for label, value in re.findall(
                r"^\s*-\s*(Normal attributes|Vitality|Wisdom|Willpower)\s+×\s*([0-9]+(?:\.[0-9]+)?)\b",
                active_stack.group("body"),
                re.IGNORECASE | re.MULTILINE,
            ):
                facts.append(
                    MechanicalFact(
                        entity_id=entity_id,
                        field=multiplier_fields[label.casefold()],
                        value=value,
                        status=MechanicalStatus.CURRENT,
                        source_path=source_path,
                        grounding_sha=self.canon.snapshot.sha,
                        note=(
                            "Copied verbatim from the explicitly labelled active "
                            "percentage stack in Section 1; no percentage conversion "
                            "or stat arithmetic was performed."
                        ),
                    )
                )

        if re.search(
            r"per-level bonuses of the B-grade\s+\[[^\]]+\]\s*\([^)]*\)\s*are not established",
            attributes_plain,
            re.IGNORECASE,
        ):
            facts.append(
                MechanicalFact(
                    entity_id=entity_id,
                    field="B-grade Class per-level bonuses state",
                    value="not established",
                    status=MechanicalStatus.CURRENT,
                    source_path=source_path,
                    grounding_sha=self.canon.snapshot.sha,
                    note=(
                        "Copied from the explicit Section 1 statement that the current "
                        "B-grade Class per-level bonuses are not established; no bonus "
                        "values were inferred from the pre-B-grade Class."
                    ),
                )
            )

        if re.search(r"last exact.*snapshot", attributes, re.IGNORECASE | re.DOTALL):
            for field, value in _two_column_table(attributes, "Attribute", "Current value"):
                facts.append(
                    MechanicalFact(
                        entity_id=entity_id,
                        field=field,
                        value=value,
                        status=MechanicalStatus.SNAPSHOT,
                        source_path=source_path,
                        grounding_sha=self.canon.snapshot.sha,
                        note=(
                            "Explicitly retained as the last exact pre-timeskip snapshot; "
                            "the stat sheet says not to treat it as the current total."
                        ),
                    )
                )

        # This value is safe to expose as current only because the authoritative
        # Section 1 text literally labels it "the current System equipment cap".
        # The compiler does not sum the individual equipment bonuses itself.
        equipment_cap = re.search(
            r"\+([0-9,]+)\s+total,\s+the current System equipment cap",
            attributes_plain,
            re.IGNORECASE,
        )
        if equipment_cap:
            facts.append(
                MechanicalFact(
                    entity_id=entity_id,
                    field="System equipment attribute cap",
                    value=equipment_cap.group(1),
                    status=MechanicalStatus.CURRENT,
                    source_path=source_path,
                    grounding_sha=self.canon.snapshot.sha,
                    note=(
                        "Copied from the explicit 'current System equipment cap' "
                        "statement in Section 1; no arithmetic was performed."
                    ),
                )
            )

        count = re.search(
            r"Transcendent abilities\s*\(confirmed count:\s*([0-9]+)",
            current,
            re.IGNORECASE,
        )
        if count:
            facts.append(
                MechanicalFact(
                    entity_id=entity_id,
                    field="Transcendence count",
                    value=count.group(1),
                    status=MechanicalStatus.CURRENT,
                    source_path=source_path,
                    grounding_sha=self.canon.snapshot.sha,
                )
            )

        cognition = re.search(
            r"stable demonstrated cognition remains\s+([0-9,]+)\s+concurrent threads",
            current,
            re.IGNORECASE,
        )
        if cognition:
            facts.append(
                MechanicalFact(
                    entity_id=entity_id,
                    field="Stable demonstrated cognition threads",
                    value=cognition.group(1),
                    status=MechanicalStatus.CURRENT,
                    source_path=source_path,
                    grounding_sha=self.canon.snapshot.sha,
                )
            )
        return tuple(facts)

    def _compile_active_cover(
        self,
        bundle: "CharacterBundle",
    ) -> tuple[MechanicalFact, ...]:
        """Compile exact current restriction state from an already-active cover layer."""
        facts: list[MechanicalFact] = []
        for source in bundle.source_excerpts:
            if source.authority != "active_cover_record":
                continue
            current = _current_status_section(source.text)
            if not current:
                continue
            if re.search(
                r"\bcombat memories,\s*instincts and techniques remain sealed\b",
                _plain(current),
                re.IGNORECASE,
            ):
                for field in (
                    "Combat memories state",
                    "Combat instincts state",
                    "Combat techniques state",
                ):
                    facts.append(
                        MechanicalFact(
                            entity_id=bundle.entity_id,
                            field=field,
                            value="sealed",
                            status=MechanicalStatus.CURRENT,
                            source_path=source.path,
                            grounding_sha=source.grounding_sha,
                            note=(
                                "Copied from the explicit Current status sentence in "
                                "the active cover record; this fact exists only while "
                                "that cover layer is active."
                            ),
                        )
                    )
        return tuple(facts)

    def compile(
        self,
        entity_ids: tuple[str, ...] | None = None,
        *,
        character_bundles: tuple["CharacterBundle", ...] = (),
    ) -> MechanicsRegistry:
        wanted = set(entity_ids) if entity_ids is not None else set(self.SHEETS)
        facts: list[MechanicalFact] = []
        for entity_id, path in self.SHEETS.items():
            if entity_id in wanted:
                facts.extend(self._compile_sheet(entity_id, path))
        for bundle in character_bundles:
            if bundle.entity_id in wanted:
                facts.extend(self._compile_active_cover(bundle))
        return MechanicsRegistry(tuple(facts))
