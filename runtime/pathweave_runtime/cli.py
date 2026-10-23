"""Local CLI for a pinned Pathweave repository checkout.

This runner does not replace Pathweave's live-GitHub startup gate. It assumes the
host has already obtained/verified the repository state it wants to use, then
pins one local Git commit for all runtime reads.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys

from .canon import CanonAccess, GitSnapshot
from .context_invariants import validate_scene_context
from .diagnostics import diagnose_context
from .generation import GenerationStatus
from .model_adapter import ModelAdapterError
from .session import PathweaveRuntime, RuntimeAssemblyError


class SubprocessModelDispatcher:
    """Invoke an external model bridge with the prompt on stdin.

    The bridge receives `PATHWEAVE_MODEL_PURPOSE=generate|annotate|critic` and
    must write only the role response to stdout. No shell interpolation is used.
    """

    def __init__(
        self,
        command: str,
        *,
        cwd: str | Path | None = None,
        timeout: float = 120.0,
    ):
        argv = shlex.split(command)
        if not argv:
            raise ValueError("model command must not be empty")
        self.argv = argv
        self.cwd = Path(cwd) if cwd is not None else None
        self.timeout = timeout

    def __call__(self, purpose: str, prompt: str) -> str:
        env = os.environ.copy()
        env["PATHWEAVE_MODEL_PURPOSE"] = purpose
        try:
            result = subprocess.run(
                self.argv,
                cwd=self.cwd,
                input=prompt,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                env=env,
                timeout=self.timeout,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ModelAdapterError(
                f"model command failed for purpose {purpose}: {exc}"
            ) from exc
        if result.returncode:
            detail = result.stderr.strip()[-1200:]
            raise ModelAdapterError(
                f"model command exited {result.returncode} for {purpose}"
                + (f": {detail}" if detail else "")
            )
        if not result.stdout.strip():
            raise ModelAdapterError(
                f"model command returned empty output for purpose {purpose}"
            )
        return result.stdout.strip()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m pathweave_runtime.cli",
        description="Compile and optionally run one pinned Pathweave scene.",
    )
    parser.add_argument("--repo", required=True, help="Path to a local Pathweave Git checkout")
    parser.add_argument("--ref", default="HEAD", help="Git ref/commit to pin (default: HEAD)")
    parser.add_argument("--canon", help="Explicit registered story canon; defaults to registry primary")
    inspect_group = parser.add_mutually_exclusive_group()
    inspect_group.add_argument(
        "--context-only",
        action="store_true",
        help="Print the compiled scene packet as JSON and do not call a model",
    )
    inspect_group.add_argument(
        "--context-stats",
        action="store_true",
        help=(
            "Print scene-packet size/source diagnostics as JSON without changing "
            "selection or calling a model"
        ),
    )
    parser.add_argument(
        "--model-command",
        help=(
            "External prompt bridge command. Prompt is sent on stdin; "
            "PATHWEAVE_MODEL_PURPOSE selects generate/annotate/critic."
        ),
    )
    parser.add_argument(
        "--input",
        help="User turn text. If omitted in run mode, read all of stdin.",
    )
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--max-attempts", type=int, default=3)
    parser.add_argument(
        "--receipt",
        help="Optional path for the JSON runtime receipt (never contains draft prose).",
    )
    return parser


def _write_receipt(path: str | None, payload: dict[str, object]) -> None:
    if not path:
        return
    destination = Path(path)
    destination.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _invariant_error(report) -> str:
    return "; ".join(f"{item.code}: {item.message}" for item in report.issues)


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = Path(args.repo)
    try:
        snapshot = GitSnapshot.from_ref(repo, args.ref)
        canon = CanonAccess.resolve(snapshot, args.canon)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave: unable to pin canon: {exc}", file=sys.stderr)
        return 2

    if args.context_only or args.context_stats:
        from .context import SceneContextCompiler

        try:
            compiler = SceneContextCompiler(canon)
            context = compiler.compile()
            report = validate_scene_context(context, compiler.identity_graph())
            if not report.passed:
                raise RuntimeError(
                    "compiled scene context failed structural invariants: "
                    + _invariant_error(report)
                )
        except (OSError, RuntimeError, ValueError) as exc:
            print(f"pathweave: unable to compile context: {exc}", file=sys.stderr)
            return 2
        payload = (
            diagnose_context(context).as_dict()
            if args.context_stats
            else context.as_dict()
        )
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if not args.model_command:
        print(
            "pathweave: --model-command is required outside --context-only/--context-stats",
            file=sys.stderr,
        )
        return 2
    user_input = args.input if args.input is not None else sys.stdin.read()
    if not user_input.strip():
        print("pathweave: user input is empty", file=sys.stderr)
        return 2

    dispatcher = SubprocessModelDispatcher(
        args.model_command,
        cwd=repo,
        timeout=args.timeout,
    )
    try:
        runtime = PathweaveRuntime.build(
            canon,
            dispatcher,
            max_attempts=args.max_attempts,
        )
        outcome = runtime.run(user_input)
    except (RuntimeAssemblyError, ModelAdapterError, OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave: runtime failed: {exc}", file=sys.stderr)
        return 2

    _write_receipt(args.receipt, outcome.receipt.as_dict())
    if outcome.status == GenerationStatus.EMIT and outcome.text is not None:
        print(outcome.text)
        return 0

    print(
        json.dumps(
            {
                "status": outcome.status.value,
                "receipt": outcome.receipt.as_dict(),
                "validation": outcome.validation.as_dict() if outcome.validation else None,
            },
            ensure_ascii=False,
        ),
        file=sys.stderr,
    )
    if outcome.status == GenerationStatus.NEEDS_RETRIEVAL:
        return 3
    return 4


if __name__ == "__main__":
    raise SystemExit(main())
