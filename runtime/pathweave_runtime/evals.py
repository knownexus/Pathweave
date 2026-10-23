"""Load machine-readable historical drift regression specifications."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path

from .critic import SemanticCategory


@dataclass(frozen=True)
class DriftEvalCase:
    case_id: str
    title: str
    description: str
    expected_categories: tuple[SemanticCategory, ...]
    authority_hints: tuple[str, ...]
    failure_example: str
    corrected_behavior: str
    corrected_example: str


def parse_drift_cases(text: str) -> tuple[DriftEvalCase, ...]:
    payload = json.loads(text)
    if not isinstance(payload, dict) or not isinstance(payload.get("cases"), list):
        raise ValueError("drift eval file must contain a cases array")
    result: list[DriftEvalCase] = []
    seen: set[str] = set()
    for raw in payload["cases"]:
        if not isinstance(raw, dict):
            raise ValueError("each drift eval case must be an object")
        case_id = raw.get("id")
        if not isinstance(case_id, str) or not case_id:
            raise ValueError("drift eval case requires an id")
        if case_id in seen:
            raise ValueError(f"duplicate drift eval case id: {case_id}")
        seen.add(case_id)
        try:
            categories = tuple(
                SemanticCategory(category)
                for category in raw.get("expected_categories", [])
            )
        except ValueError as exc:
            raise ValueError(f"invalid semantic category in {case_id}") from exc
        if not categories:
            raise ValueError(f"{case_id} must declare at least one expected category")
        if SemanticCategory.CRITIC_FAILURE in categories:
            raise ValueError(f"{case_id} cannot expect CRITIC_FAILURE")
        hints = raw.get("authority_hints", [])
        if not isinstance(hints, list) or not all(isinstance(item, str) for item in hints):
            raise ValueError(f"invalid authority_hints in {case_id}")
        required = (
            "title",
            "description",
            "failure_example",
            "corrected_behavior",
            "corrected_example",
        )
        if any(not isinstance(raw.get(key), str) or not raw[key].strip() for key in required):
            raise ValueError(f"{case_id} is missing required descriptive text")
        result.append(
            DriftEvalCase(
                case_id=case_id,
                title=raw["title"].strip(),
                description=raw["description"].strip(),
                expected_categories=categories,
                authority_hints=tuple(hints),
                failure_example=raw["failure_example"].strip(),
                corrected_behavior=raw["corrected_behavior"].strip(),
                corrected_example=raw["corrected_example"].strip(),
            )
        )
    return tuple(result)


def load_drift_cases(path: str | Path) -> tuple[DriftEvalCase, ...]:
    return parse_drift_cases(Path(path).read_text(encoding="utf-8"))
