#!/usr/bin/env python3
"""Validate and route exact non-append edits without making them live canon.

Unicode source offsets count code points. This preview rebuilds observed main
using frozen numbered source files plus pinned replacement text; current truth,
knowledge, permissions and PENDING status are never derived from a diff.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = "control/migrations/2026-11-10-canon-sharding/nonappend_delta_preview"
FROZEN = "8a014271b84085fb27a954bf012f9b9fc0f20807"
OBSERVED = "15ee59d84228d381ba65e796758bf12a8d0b0df3"
REVIEW = "requires_fact_level_reconciliation"
EXPECTED = {
    "current_state": {
        "filename": "00_CURRENT_STATE.md", "old_sha": "e0effc18008a75078adf497d9790133c1b30a17c",
        "new_sha": "60db204d827b9861785136a958e18ac60c2eda77",
        "old_chars": 14588, "new_chars": 15061, "old_lines": 86, "new_lines": 93,
        "hunks": 7, "inserted": 3384, "removed": 2911, "patch_name": "current_state.json",
        "patch_sha": "04652b218503ae7ae962f0b60ca3224a57ba1c94",
    },
    "phill_stats": {
        "filename": "02_Phill_Stat_Sheet.md", "old_sha": "58515df8aff174d44af1426fb38aba420bbd743a",
        "new_sha": "f06a4731fb674225e5a5e263329c405a09305149",
        "old_chars": 111475, "new_chars": 118234, "old_lines": 740, "new_lines": 783,
        "hunks": 5, "inserted": 6961, "removed": 202, "patch_name": "phill_stats.json",
        "patch_sha": "cb8d90fa4cb804458fbfad4bba7e0e613fdb001b",
    },
    "live_ledger": {
        "filename": "11_LIVE_SESSION_LEDGER.md", "old_sha": "603e590efe6e54bbe1814c8d6de71e55e6395142",
        "new_sha": "b79432ced10ea78d482d639c5e41ba9a8633ef5a",
        "old_chars": 13003, "new_chars": 13547, "old_lines": 137, "new_lines": 143,
        "hunks": 14, "inserted": 6176, "removed": 5632, "patch_name": "live_ledger.json",
        "patch_sha": "d16c4b6bd7a43fb5b205f6ca40308a016686e7b7",
    },
}


class NonappendPreviewError(ValueError):
    pass


def _path(root: Path, rel: str) -> Path:
    if not isinstance(rel, str) or not rel:
        raise NonappendPreviewError("invalid path")
    root = root.resolve()
    path = (root / rel).resolve()
    if path == root or not path.is_relative_to(root):
        raise NonappendPreviewError(f"unsafe path: {rel}")
    return path


def _git_blob(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def _lines(value: str) -> int:
    return len(value.splitlines(keepends=True))


def _load(root: Path, rel: str) -> dict:
    data = json.loads(_path(root, rel).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise NonappendPreviewError("expected JSON object")
    return data


def _apply(old: str, hunks: list, sid: str) -> tuple[str, list[dict]]:
    if not isinstance(hunks, list) or len(hunks) != EXPECTED[sid]["hunks"]:
        raise NonappendPreviewError(f"{sid}: missing/extra edit hunks")
    cursor = delta = 0
    out: list[str] = []
    routes = []
    for index, h in enumerate(hunks, 1):
        if not isinstance(h, dict):
            raise NonappendPreviewError("invalid hunk type")
        begin, end, insert = h.get("old_start_char"), h.get("old_end_char"), h.get("replacement_text")
        if (
            h.get("id") != f"{sid}:h{index:02d}"
            or type(begin) is not int or type(end) is not int
            or not cursor <= begin <= end <= len(old)
            or not isinstance(insert, str) or (begin == end and not insert)
            or h.get("authority_mode") != "preview_only"
            or h.get("review_status") != REVIEW
            or h.get("can_activate_without_review") is not False
        ):
            raise NonappendPreviewError(f"{sid}: unsafe edit {index}")
        old_part = old[begin:end]
        new_begin = begin + delta
        new_end = new_begin + len(insert)
        new_prefix = "".join(out) + old[cursor:begin]
        if (
            h.get("removed_chars") != len(old_part)
            or h.get("inserted_chars") != len(insert)
            or h.get("new_start_char") != new_begin
            or h.get("new_end_char") != new_end
            or h.get("old_start_line") != old[:begin].count("\n") + 1
            or h.get("old_end_line") != h["old_start_line"] + _lines(old_part)
            or h.get("new_start_line") != new_prefix.count("\n") + 1
            or h.get("new_end_line") != h["new_start_line"] + _lines(insert)
            or h.get("old_removed_lines") != _lines(old_part)
            or h.get("new_inserted_lines") != _lines(insert)
        ):
            raise NonappendPreviewError(f"{sid}: incorrect line/codepoint offsets {index}")
        if (begin and old[begin-1] != "\n") or (end < len(old) and end and old[end-1] != "\n"):
            raise NonappendPreviewError(f"{sid}: partial-line hunk {index}")
        if insert and not insert.endswith("\n") and new_end != EXPECTED[sid]["new_chars"]:
            raise NonappendPreviewError(f"{sid}: partial replacement line {index}")
        out.extend((old[cursor:begin], insert))
        routes.append({
            "id": h["id"], "source_id": sid,
            "old_start_char": begin, "old_end_char": end,
            "new_start_char": new_begin, "new_end_char": new_end,
            "old_start_line": h["old_start_line"], "new_start_line": h["new_start_line"],
            "removed_chars": len(old_part), "inserted_chars": len(insert),
            "old_text": old_part, "new_text": insert,
            "authority_mode": "preview_only",
            "review_status": REVIEW, "can_activate_without_review": False,
        })
        cursor = end
        delta += len(insert) - len(old_part)
    out.append(old[cursor:])
    return "".join(out), routes


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    try:
        manifest = _load(root, f"{BASE}/manifest.json")
        if (
            manifest.get("schema") != 1
            or manifest.get("kind") != "NON_AUTHORITY_NONAPPEND_EXACT_EDIT_OVERLAY"
            or manifest.get("authority_mode") != "preview_only"
            or manifest.get("canonical_ref") != "main"
            or manifest.get("canon") != "ASCENDANT"
            or manifest.get("frozen_base_ref") != FROZEN
            or manifest.get("observed_main_sha") != OBSERVED
            or manifest.get("cutover_status") != "BLOCKED_PENDING_FACT_RECONCILIATION"
            or len(manifest.get("limitations", [])) < 3
        ):
            raise NonappendPreviewError("unsafe status or snapshot metadata")
        sources = manifest.get("sources")
        if (
            not isinstance(sources, list) or len(sources) != len(EXPECTED)
            or [s.get("source_id") for s in sources] != list(EXPECTED)
        ):
            raise NonappendPreviewError("incomplete or reordered source set")
        receipts = []
        routes = []
        for source in sources:
            sid = source["source_id"]
            expected = EXPECTED[sid]
            source_path = "canons/ASCENDANT/" + expected["filename"]
            patch_path = f"{BASE}/patches/{expected['patch_name']}"
            if (
                source.get("source_path") != source_path
                or source.get("patch_path") != patch_path
                or source.get("old_blob_sha") != expected["old_sha"]
                or source.get("new_blob_sha") != expected["new_sha"]
                or source.get("old_chars") != expected["old_chars"]
                or source.get("new_chars") != expected["new_chars"]
                or source.get("old_lines") != expected["old_lines"]
                or source.get("new_lines") != expected["new_lines"]
                or source.get("hunk_count") != expected["hunks"]
                or source.get("removed_chars") != expected["removed"]
                or source.get("inserted_chars") != expected["inserted"]
                or source.get("patch_blob_sha") != expected["patch_sha"]
                or source.get("authority_mode") != "preview_only"
                or source.get("can_activate_without_review") is not False
            ):
                raise NonappendPreviewError(f"{sid}: source guard failed")
            raw_old = _path(root, source_path).read_bytes()
            if _git_blob(raw_old) != expected["old_sha"]:
                raise NonappendPreviewError(f"{sid}: frozen source SHA changed")
            old = raw_old.decode("utf-8")
            if len(old) != expected["old_chars"] or _lines(old) != expected["old_lines"]:
                raise NonappendPreviewError(f"{sid}: frozen source size changed")
            raw_patch = _path(root, patch_path).read_bytes()
            if _git_blob(raw_patch) != expected["patch_sha"]:
                raise NonappendPreviewError(f"{sid}: exact patch blob changed")
            patch = json.loads(raw_patch.decode("utf-8"))
            if (
                patch.get("schema") != 1
                or patch.get("kind") != "NON_AUTHORITY_EXACT_EDIT_HUNKS"
                or patch.get("authority_mode") != "preview_only"
                or patch.get("source_id") != sid
                or patch.get("source_path") != source_path
                or patch.get("old_blob_sha") != expected["old_sha"]
                or patch.get("new_blob_sha") != expected["new_sha"]
                or patch.get("patch_strategy") != "line_lcs_no_context"
                or patch.get("review_status") != REVIEW
            ):
                raise NonappendPreviewError(f"{sid}: unsafe patch metadata")
            rebuilt, rows = _apply(old, patch.get("hunks"), sid)
            if (
                _git_blob(rebuilt.encode("utf-8")) != expected["new_sha"]
                or len(rebuilt) != expected["new_chars"]
                or _lines(rebuilt) != expected["new_lines"]
                or sum(h["removed_chars"] for h in rows) != expected["removed"]
                or sum(h["inserted_chars"] for h in rows) != expected["inserted"]
            ):
                raise NonappendPreviewError(f"{sid}: reconstructed current-source SHA changed")
            for row in rows:
                row["source_path"] = source_path
            routes.extend(rows)
            receipts.append({
                "source_id": sid, "source_path": source_path, "hunks": len(rows),
                "old_blob_sha": expected["old_sha"], "reconstructed_main_blob_sha": expected["new_sha"],
                "old_chars": len(old), "reconstructed_chars": len(rebuilt),
                "removed_chars": expected["removed"], "inserted_chars": expected["inserted"],
                "authority_mode": "preview_only",
            })
        return {
            "status": "PASS", "authority_mode": "preview_only",
            "cutover_status": "BLOCKED", "observed_main_sha": OBSERVED,
            "review_hunks": len(routes), "sources": receipts, "_routes": routes,
        }
    except NonappendPreviewError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError, IndexError) as exc:
        raise NonappendPreviewError(f"invalid or outdated nonappend preview: {exc}") from exc


def public(row: dict) -> dict:
    return {key: value for key, value in row.items() if key not in {"old_text", "new_text"}}


def literal_find(receipt: dict, term: str, domain: str | None = None,
                 side: str = "both") -> list[dict]:
    if not term.strip() or side not in {"both", "removed", "inserted"}:
        raise NonappendPreviewError("invalid literal query")
    if domain is not None and domain not in EXPECTED:
        raise NonappendPreviewError("unknown domain")
    result = []
    for row in receipt["_routes"]:
        if domain is not None and row["source_id"] != domain:
            continue
        sides = []
        if side in ("both", "removed") and term.casefold() in row["old_text"].casefold():
            sides.append("removed")
        if side in ("both", "inserted") and term.casefold() in row["new_text"].casefold():
            sides.append("inserted")
        if sides:
            result.append({**public(row), "literal_match_sides": sides})
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate")
    commands.add_parser("stats")
    finder = commands.add_parser("find")
    finder.add_argument("literal")
    finder.add_argument("--domain", choices=list(EXPECTED))
    finder.add_argument("--side", choices=["both", "removed", "inserted"], default="both")
    finder.add_argument("--limit", type=int, default=20)
    show = commands.add_parser("show")
    show.add_argument("hunk_id")
    args = parser.parse_args()
    try:
        receipt = validate()
        if args.command in {"validate", "stats"}:
            receipt.pop("_routes")
        elif args.command == "find":
            if not 1 <= args.limit <= 100:
                raise NonappendPreviewError("limit must be 1..100")
            found = literal_find(receipt, args.literal, args.domain, args.side)
            receipt = {
                "authority_mode": "preview_only", "cutover_status": "BLOCKED",
                "search_kind": "literal_only_not_current_canon",
                "matches": len(found), "results": found[:args.limit],
                "truncated": len(found) > args.limit,
            }
        else:
            matches = [x for x in receipt["_routes"] if x["id"] == args.hunk_id]
            if len(matches) != 1:
                raise NonappendPreviewError("missing or ambiguous hunk ID")
            receipt = matches[0]
        print(json.dumps(receipt, indent=2, ensure_ascii=False))
        return 0
    except NonappendPreviewError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
