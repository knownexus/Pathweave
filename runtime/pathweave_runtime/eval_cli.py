"""CLI for running pinned historical continuity drift evaluations."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .canon import CanonAccess, GitSnapshot
from .cli import SubprocessModelDispatcher
from .eval_runner import DriftEvalRunner
from .evals import parse_drift_cases
from .model_adapter import ModelAdapterError


DEFAULT_CASES = "tests/continuity/cases/historical_drift.json"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m pathweave_runtime.eval_cli",
        description="Run pinned Pathweave historical drift evaluations.",
    )
    parser.add_argument("--repo", required=True, help="Path to a local Pathweave Git checkout")
    parser.add_argument("--ref", default="HEAD", help="Git ref/commit to pin (default: HEAD)")
    parser.add_argument("--canon", help="Explicit registered story canon; defaults to registry primary")
    parser.add_argument("--cases", default=DEFAULT_CASES, help="Repo-relative pinned eval case file")
    parser.add_argument("--model-command", required=True, help="External model bridge command")
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--output", help="Optional JSON report path")
    parser.add_argument(
        "--require-strict",
        action="store_true",
        help="Exit nonzero unless every case is an exact category match and no critic call fails.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = Path(args.repo)
    try:
        snapshot = GitSnapshot.from_ref(repo, args.ref)
        canon = CanonAccess.resolve(snapshot, args.canon)
        cases = parse_drift_cases(snapshot.read_text(args.cases))
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave-eval: unable to pin inputs: {exc}", file=sys.stderr)
        return 2

    dispatcher = SubprocessModelDispatcher(
        args.model_command,
        cwd=repo,
        timeout=args.timeout,
    )
    try:
        report = DriftEvalRunner(canon, dispatcher).run(cases)
    except (ModelAdapterError, OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave-eval: evaluation failed: {exc}", file=sys.stderr)
        return 2

    payload = report.as_dict()
    rendered = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    print(rendered, end="")
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")

    if args.require_strict and report.strict_accuracy < 1.0:
        return 5
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
