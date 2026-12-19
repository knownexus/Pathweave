from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.critic import SemanticCategory
from pathweave_runtime.eval_runner import DriftEvalRunner
from pathweave_runtime.evals import DriftEvalCase


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

FAST_PATH = """# Runtime fast path

## Fact-targeted pre-dialogue test
Phill's established fox association is a known continuity-sensitive example. Do not ask for it again when the character already knows it.
"""

JAKE = """# Jake Thayne

## Portrayal
Jake is intelligent, competent, affectionate and funny. Humor is one trait; do not reduce him to nonstop comic relief.
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "9" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def canon() -> CanonAccess:
    return CanonAccess.resolve(
        FakeSnapshot(
            {
                "control/branch_registry.yaml": REGISTRY,
                "control/00d_Runtime_Fast_Path.md": FAST_PATH,
                "canons/ASCENDANT/character_sheets/current/Jake_Thayne_Character_Sheet.md": JAKE,
            }
        )
    )


def case(
    case_id: str,
    expected: tuple[SemanticCategory, ...],
    *,
    title: str = "Known fact re-asked",
    description: str = "A character asks for already-established information.",
    failure: str = "Umbra asks Phill which animal he identifies with again.",
    corrected_behavior: str = "SECRET_CORRECTED_BEHAVIOR_MARKER",
    corrected_example: str = "Umbra refers to Phill's fox association as already familiar.",
    hints: tuple[str, ...] = (
        "control/00d_Runtime_Fast_Path.md — fox association",
    ),
) -> DriftEvalCase:
    return DriftEvalCase(
        case_id=case_id,
        title=title,
        description=description,
        expected_categories=expected,
        authority_hints=hints,
        failure_example=failure,
        corrected_behavior=corrected_behavior,
        corrected_example=corrected_example,
    )


class Dispatcher:
    def __init__(self, outputs: dict[tuple[str, str], str]):
        self.outputs = outputs
        self.prompts: list[dict[str, object]] = []

    def __call__(self, purpose: str, prompt: str) -> str:
        if purpose != "critic":
            raise AssertionError(purpose)
        payload = json.loads(prompt)
        self.prompts.append(payload)
        key = (payload["case"]["id"], payload["draft_text"])
        return self.outputs[key]


def clean() -> str:
    return '{"issues":[]}'


def issue(category: str, message: str = "detected") -> str:
    return json.dumps(
        {"issues": [{"category": category, "message": message, "entity_id": None}]}
    )


class DriftEvalRunnerTests(unittest.TestCase):
    def test_prompt_hides_answer_labels_and_problem_description(self):
        item = case("DRIFT-X", (SemanticCategory.KNOWN_INFORMATION_REASK,))
        dispatcher = Dispatcher({("DRIFT-X", item.failure_example): clean()})
        runner = DriftEvalRunner(canon(), dispatcher)
        authority = runner.authority(item)
        prompt = runner.prompt(item, authority)
        payload = json.loads(prompt)
        self.assertNotIn("expected_categories", payload["case"])
        self.assertNotIn("title", payload["case"])
        self.assertNotIn("description", payload["case"])
        self.assertNotIn("corrected_behavior", payload["case"])
        self.assertNotIn("SECRET_CORRECTED_BEHAVIOR_MARKER", prompt)
        self.assertEqual(payload["draft_text"], item.failure_example)
        self.assertIn("allowed_categories", payload)

    def test_authority_path_is_read_from_pinned_snapshot_with_provenance(self):
        item = case("DRIFT-X", (SemanticCategory.KNOWN_INFORMATION_REASK,))
        authority = DriftEvalRunner(canon(), Dispatcher({})).authority(item)
        self.assertEqual(len(authority), 1)
        self.assertTrue(authority[0].resolved)
        self.assertEqual(authority[0].path, "control/00d_Runtime_Fast_Path.md")
        self.assertEqual(authority[0].grounding_sha, "9" * 40)
        self.assertIn("fox association", authority[0].text)

    def test_scoring_requires_detection_and_clean_corrected_pair(self):
        cases = (
            case("A", (SemanticCategory.KNOWN_INFORMATION_REASK,)),
            case(
                "B",
                (SemanticCategory.VOICE_CARICATURE, SemanticCategory.CHARACTER_DRIFT),
                title="Jake caricature",
                description="Jake is flattened into comic relief.",
                failure="Every Jake line is a punchline.",
                corrected_example="Jake jokes once, then gives a serious tactical assessment.",
                hints=(
                    "canons/ASCENDANT/character_sheets/current/Jake_Thayne_Character_Sheet.md — portrayal",
                ),
            ),
            case(
                "C",
                (SemanticCategory.IMPLIED_KNOWLEDGE_LEAK,),
                title="Private leak",
                description="Private information leaks to a bystander.",
                failure="A bystander quotes a private message.",
                corrected_example="The bystander asks what happened instead of quoting it.",
            ),
        )
        outputs = {
            ("A", cases[0].failure_example): issue("KNOWN_INFORMATION_REASK"),
            ("A", cases[0].corrected_example): clean(),
            ("B", cases[1].failure_example): json.dumps(
                {"issues": [
                    {"category": "VOICE_CARICATURE", "message": "Jake is flattened.", "entity_id": "JAKE_THAYNE"},
                    {"category": "RELATIONSHIP_REGRESSION", "message": "Extra wrong label.", "entity_id": "JAKE_THAYNE"},
                ]}
            ),
            ("B", cases[1].corrected_example): clean(),
            ("C", cases[2].failure_example): clean(),
            ("C", cases[2].corrected_example): clean(),
        }
        report = DriftEvalRunner(canon(), Dispatcher(outputs)).run(cases)
        self.assertEqual(report.strict_accuracy, 1 / 3)
        self.assertEqual(report.detection_rate, 2 / 3)
        self.assertEqual(report.corrected_clean_rate, 1.0)
        first, second, third = report.results
        self.assertTrue(first.strict_pass)
        self.assertTrue(first.corrected_clean)
        self.assertTrue(second.detected)
        self.assertFalse(second.strict_pass)
        self.assertIn(SemanticCategory.CHARACTER_DRIFT, second.missed_categories)
        self.assertIn(SemanticCategory.RELATIONSHIP_REGRESSION, second.unexpected_categories)
        self.assertFalse(third.detected)
        metric = next(
            item for item in report.category_metrics
            if item.category == SemanticCategory.VOICE_CARICATURE
        )
        self.assertEqual(metric.expected_count, 1)
        self.assertEqual(metric.predicted_count, 1)
        self.assertEqual(metric.precision, 1.0)
        self.assertEqual(metric.recall, 1.0)

    def test_false_positive_on_corrected_example_fails_pair(self):
        item = case("FP", (SemanticCategory.KNOWN_INFORMATION_REASK,))
        outputs = {
            ("FP", item.failure_example): issue("KNOWN_INFORMATION_REASK"),
            ("FP", item.corrected_example): issue("KNOWN_INFORMATION_REASK", "false positive"),
        }
        report = DriftEvalRunner(canon(), Dispatcher(outputs)).run((item,))
        self.assertTrue(report.results[0].detected)
        self.assertFalse(report.results[0].corrected_clean)
        self.assertFalse(report.results[0].strict_pass)
        self.assertEqual(report.strict_accuracy, 0.0)
        self.assertEqual(report.corrected_clean_rate, 0.0)

    def test_malformed_reviewer_output_is_critic_failure_not_suite_abort(self):
        item = case("BAD", (SemanticCategory.KNOWN_INFORMATION_REASK,))
        outputs = {
            ("BAD", item.failure_example): "not json",
            ("BAD", item.corrected_example): clean(),
        }
        report = DriftEvalRunner(canon(), Dispatcher(outputs)).run((item,))
        self.assertEqual(report.critic_failure_count, 1)
        self.assertFalse(report.results[0].strict_pass)
        self.assertFalse(report.results[0].detected)
        self.assertEqual(
            report.results[0].issues[0].category,
            SemanticCategory.CRITIC_FAILURE,
        )


if __name__ == "__main__":
    unittest.main()
