"""Owner-local offline Pathweave development CLI. No deployment or remote writes."""
import argparse
import json
from pathlib import Path
import sys

from .runtime_identity import verify_runtime_source
from .snapshot_staging import snapshot_staging
from .environment import IsolationError
from .discovery_api import APIError
from .historical_staging import run_exchange


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--runtime-sha", required=True)
    parser.add_argument("--canon-sha", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")
    commands.add_parser("coverage")
    private_review = commands.add_parser("anchor-review")
    private_review.add_argument("--canon", choices=("ASCENDANT","ROOT"), default="ASCENDANT")
    private_review.add_argument("--kind", choices=("package","message"), required=True)
    private_review.add_argument("--include-identifiers", action="store_true",
                                help="Explicitly print private package IDs and source locators")
    private_review.add_argument("--limit", type=int, default=10)
    private_review.add_argument("--offset", type=int, default=0)
    dedup = commands.add_parser("anchor-dedup")
    dedup.add_argument("--canon", choices=("ASCENDANT","ROOT"), default="ASCENDANT")
    causes = commands.add_parser("anchor-causes")
    causes.add_argument("--canon", choices=("ASCENDANT","ROOT"), default="ASCENDANT")
    review = commands.add_parser("unresolved")
    review.add_argument("--canon", choices=("ASCENDANT", "ROOT"), default="ASCENDANT")
    review.add_argument("--include-items", action="store_true",
                        help="Explicitly print private event and source locators")
    review.add_argument("--limit", type=int, default=20)
    review.add_argument("--offset", type=int, default=0)
    review.add_argument("--participant-reason")
    review.add_argument("--anchor-reason")
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--include-results", action="store_true",
                        help="Explicitly include private source excerpts in stdout")
    bench = commands.add_parser("benchmark")
    bench.add_argument("--k", type=int, default=10)
    history = commands.add_parser("historical")
    history.add_argument("--suite", choices=("regression", "heldout"), required=True)
    mode = history.add_mutually_exclusive_group()
    mode.add_argument("--export", type=Path)
    mode.add_argument("--responses", type=Path)
    args = parser.parse_args(argv)
    if args.command == "anchor-review" and not args.include_identifiers:
        print(json.dumps({"status":"failed","command":"anchor-review",
                          "reason":"explicit_private_identifier_opt_in_required"}),
              file=sys.stderr)
        return 2
    try:
        source = verify_runtime_source(args.repo, args.runtime_sha)
        if args.command == "historical":
            result = run_exchange(args.repo, args.canon_sha, args.suite,
                                  export=args.export, responses=args.responses,
                                  runtime_sha=args.runtime_sha)
            print(json.dumps({"environment": "offline_development",
                              "runtime": source, "historical": result}, sort_keys=True))
            return 0
        with snapshot_staging(args.repo, args.canon_sha, args.runtime_sha) as svc:
            workspace = svc.workspace
            out = {"environment": "offline_development",
                   "authority": "discovery_only", "runtime": source,
                   "canon_sha": svc.canon_sha, "command": args.command}
            if args.command == "search":
                sid, token = svc.open_session()
                result = svc.dispatch("read", sid, token, {"query": args.query})
                hits = result["data"]["results"]
                out["returned_matches"] = len(hits)
                out["limit"] = 20
                if args.include_results:
                    out["results"] = hits
            elif args.command == "unresolved":
                out["review"] = svc.unresolved_review(
                    args.canon, args.include_items, args.limit,
                    args.participant_reason, args.anchor_reason, args.offset)
            elif args.command == "anchor-review":
                out["anchor_review"] = svc.anchor_review(
                    args.canon,args.kind,args.limit,args.offset)
            elif args.command == "anchor-dedup":
                out["anchor_dedup"] = svc.anchor_dedup(args.canon)
            elif args.command == "anchor-causes":
                out["anchor_causes"] = svc.anchor_causes(args.canon)
            elif args.command == "coverage":
                out["coverage"] = svc.coverage()
            elif args.command == "benchmark":
                result = svc.retrieval_benchmark(args.k)
                out["benchmark"] = {key: result[key] for key in
                    ("suite", "suite_digest", "commit", "k", "cases", "summary", "interpretation")}
            else:
                out["index_ready"] = True
                out["remote_write_gateway"] = False
        if workspace.exists():
            raise IsolationError("temporary workspace cleanup failed")
        out["workspace_removed"] = True
        print(json.dumps(out, sort_keys=True))
        return 0
    except (OSError, ValueError, RuntimeError, APIError):
        # Avoid leaking queries, repository paths, tokens or source excerpts.
        print(json.dumps({"status": "failed", "command": args.command}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
