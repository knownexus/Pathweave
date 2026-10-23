"""Execute and score historical Pathweave continuity drift evaluations."""
from __future__ import annotations

from dataclasses import dataclass
import json
import re
from typing import Iterable

from .canon import CanonAccess
from .critic import SemanticCategory, SemanticCriticReport, SemanticIssue
from .critic_json import parse_semantic_review
from .evals import DriftEvalCase
from .model_adapter import ModelDispatcher


_PATH = re.compile(r"(?P<path>(?:control|canons)/[A-Za-z0-9_./-]+\.md)")
_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "is", "it", "of", "on", "or", "the", "to", "was", "with", "who", "what",
    "this", "that", "current", "canon", "character",
}


def _tokens(value: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9]+", value.casefold())
        if len(token) > 1 and token not in _STOPWORDS
    }


def _best_excerpt(text: str, query: str, *, radius: int = 28, limit: int = 4200) -> str:
    lines = text.splitlines()
    if not lines:
        return ""
    terms = _tokens(query)
    best_index = 0
    best_score = -1
    for index, line in enumerate(lines):
        folded = line.casefold()
        score = sum(1 for token in terms if token in folded)
        if score > best_score:
            best_score = score
            best_index = index
    start = max(0, best_index - radius)
    end = min(len(lines), best_index + radius + 1)
    excerpt = "\n".join(lines[start:end]).strip()
    if len(excerpt) <= limit:
        return excerpt
    return excerpt[: limit - 28].rstrip() + "\n[...runtime clipped...]"


@dataclass(frozen=True)
class EvalAuthorityExcerpt:
    hint: str
    path: str | None
    grounding_sha: str
    resolved: bool
    text: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "hint": self.hint,
            "path": self.path,
            "grounding_sha": self.grounding_sha,
            "resolved": self.resolved,
            "text": self.text,
        }


@dataclass(frozen=True)
class DriftEvalResult:
    case_id: str
    title: str
    expected_categories: tuple[SemanticCategory, ...]
    actual_categories: tuple[SemanticCategory, ...]
    missed_categories: tuple[SemanticCategory, ...]
    unexpected_categories: tuple[SemanticCategory, ...]
    detected: bool
    strict_pass: bool
    critic_failed: bool
    issues: tuple[SemanticIssue, ...]
    authority: tuple[EvalAuthorityExcerpt, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "case_id": self.case_id,
            "title": self.title,
            "expected_categories": [item.value for item in self.expected_categories],
            "actual_categories": [item.value for item in self.actual_categories],
            "missed_categories": [item.value for item in self.missed_categories],
            "unexpected_categories": [item.value for item in self.unexpected_categories],
            "detected": self.detected,
            "strict_pass": self.strict_pass,
            "critic_failed": self.critic_failed,
            "issues": [issue.as_dict() for issue in self.issues],
            "authority": [item.as_dict() for item in self.authority],
        }


@dataclass(frozen=True)
class CategoryMetric:
    category: SemanticCategory
    expected_count: int
    predicted_count: int
    true_positive: int

    @property
    def precision(self) -> float:
        return self.true_positive / self.predicted_count if self.predicted_count else 0.0

    @property
    def recall(self) -> float:
        return self.true_positive / self.expected_count if self.expected_count else 0.0

    def as_dict(self) -> dict[str, object]:
        return {
            "category": self.category.value,
            "expected_count": self.expected_count,
            "predicted_count": self.predicted_count,
            "true_positive": self.true_positive,
            "precision": self.precision,
            "recall": self.recall,
        }


@dataclass(frozen=True)
class DriftEvalReport:
    grounding_sha: str
    canon_id: str
    results: tuple[DriftEvalResult, ...]
    category_metrics: tuple[CategoryMetric, ...]

    @property
    def strict_accuracy(self) -> float:
        return (
            sum(1 for result in self.results if result.strict_pass) / len(self.results)
            if self.results else 0.0
        )

    @property
    def detection_rate(self) -> float:
        return (
            sum(1 for result in self.results if result.detected) / len(self.results)
            if self.results else 0.0
        )

    @property
    def critic_failure_count(self) -> int:
        return sum(1 for result in self.results if result.critic_failed)

    def as_dict(self) -> dict[str, object]:
        return {
            "grounding_sha": self.grounding_sha,
            "canon_id": self.canon_id,
            "case_count": len(self.results),
            "strict_accuracy": self.strict_accuracy,
            "detection_rate": self.detection_rate,
            "critic_failure_count": self.critic_failure_count,
            "category_metrics": [metric.as_dict() for metric in self.category_metrics],
            "results": [result.as_dict() for result in self.results],
        }


class DriftEvalRunner:
    """Run drift cases against a model critic without leaking answer labels."""

    def __init__(self, canon: CanonAccess, dispatcher: ModelDispatcher):
        self.canon = canon
        self.dispatcher = dispatcher

    def authority(self, case: DriftEvalCase) -> tuple[EvalAuthorityExcerpt, ...]:
        items: list[EvalAuthorityExcerpt] = []
        query = " ".join((case.title, case.description, case.failure_example))
        for hint in case.authority_hints:
            match = _PATH.search(hint)
            if not match:
                items.append(
                    EvalAuthorityExcerpt(
                        hint=hint,
                        path=None,
                        grounding_sha=self.canon.snapshot.sha,
                        resolved=False,
                    )
                )
                continue
            path = match.group("path")
            try:
                text = self.canon.snapshot.read_text(path)
            except FileNotFoundError:
                items.append(
                    EvalAuthorityExcerpt(
                        hint=hint,
                        path=path,
                        grounding_sha=self.canon.snapshot.sha,
                        resolved=False,
                    )
                )
                continue
            hint_query = hint.split("—", 1)[-1].strip() if "—" in hint else hint
            items.append(
                EvalAuthorityExcerpt(
                    hint=hint,
                    path=path,
                    grounding_sha=self.canon.snapshot.sha,
                    resolved=True,
                    text=_best_excerpt(text, f"{query} {hint_query}"),
                )
            )
        return tuple(items)

    def prompt(self, case: DriftEvalCase, authority: tuple[EvalAuthorityExcerpt, ...]) -> str:
        # Deliberately excludes expected_categories and corrected_behavior.
        payload = {
            "task": "Classify continuity failures in a historical Pathweave failure example.",
            "rules": [
                "Return strict JSON only using {\"issues\":[{\"category\":...,\"message\":...,\"entity_id\":null|string}]}.",
                "Review the failure example against the supplied authority evidence; do not rewrite it.",
                "Report only meaningful categories justified by the evidence. Do not report extra categories merely because they are allowed.",
                "Do not infer character knowledge from model/reader knowledge.",
                "If authority is unresolved, remain conservative rather than inventing support.",
                "An empty issues array means you found no supported continuity failure.",
            ],
            "allowed_categories": [
                category.value
                for category in SemanticCategory
                if category != SemanticCategory.CRITIC_FAILURE
            ],
            "case": {
                "id": case.case_id,
                "title": case.title,
                "description": case.description,
                "failure_example": case.failure_example,
                "authority_hints": list(case.authority_hints),
            },
            "authority_evidence": [item.as_dict() for item in authority],
            "grounding_sha": self.canon.snapshot.sha,
            "canon_id": self.canon.canon_id,
        }
        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))

    def _review(self, case: DriftEvalCase, authority: tuple[EvalAuthorityExcerpt, ...]) -> SemanticCriticReport:
        try:
            text = self.dispatcher("critic", self.prompt(case, authority))
        except Exception as exc:  # external model failure should not abort the suite
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.CRITIC_FAILURE,
                        f"Eval critic call failed: {exc}",
                    ),
                )
            )
        return parse_semantic_review(text)

    @staticmethod
    def _result(
        case: DriftEvalCase,
        authority: tuple[EvalAuthorityExcerpt, ...],
        report: SemanticCriticReport,
    ) -> DriftEvalResult:
        critic_failed = any(
            issue.category == SemanticCategory.CRITIC_FAILURE for issue in report.issues
        )
        actual_set = {
            issue.category
            for issue in report.issues
            if issue.category != SemanticCategory.CRITIC_FAILURE
        }
        expected_set = set(case.expected_categories)
        actual = tuple(sorted(actual_set, key=lambda item: item.value))
        expected = tuple(sorted(expected_set, key=lambda item: item.value))
        missed = tuple(sorted(expected_set - actual_set, key=lambda item: item.value))
        unexpected = tuple(sorted(actual_set - expected_set, key=lambda item: item.value))
        detected = bool(expected_set & actual_set) and not critic_failed
        strict_pass = actual_set == expected_set and not critic_failed
        return DriftEvalResult(
            case_id=case.case_id,
            title=case.title,
            expected_categories=expected,
            actual_categories=actual,
            missed_categories=missed,
            unexpected_categories=unexpected,
            detected=detected,
            strict_pass=strict_pass,
            critic_failed=critic_failed,
            issues=report.issues,
            authority=authority,
        )

    @staticmethod
    def _metrics(results: Iterable[DriftEvalResult]) -> tuple[CategoryMetric, ...]:
        results = tuple(results)
        categories = sorted(
            {
                category
                for result in results
                for category in (*result.expected_categories, *result.actual_categories)
            },
            key=lambda item: item.value,
        )
        metrics: list[CategoryMetric] = []
        for category in categories:
            expected_count = sum(
                1 for result in results if category in result.expected_categories
            )
            predicted_count = sum(
                1 for result in results if category in result.actual_categories
            )
            true_positive = sum(
                1
                for result in results
                if category in result.expected_categories
                and category in result.actual_categories
            )
            metrics.append(
                CategoryMetric(
                    category=category,
                    expected_count=expected_count,
                    predicted_count=predicted_count,
                    true_positive=true_positive,
                )
            )
        return tuple(metrics)

    def run(self, cases: Iterable[DriftEvalCase]) -> DriftEvalReport:
        results: list[DriftEvalResult] = []
        for case in cases:
            authority = self.authority(case)
            review = self._review(case, authority)
            results.append(self._result(case, authority, review))
        result_tuple = tuple(results)
        return DriftEvalReport(
            grounding_sha=self.canon.snapshot.sha,
            canon_id=self.canon.canon_id,
            results=result_tuple,
            category_metrics=self._metrics(result_tuple),
        )
