#!/usr/bin/env python3
"""Strict, read-only validator and section router for the non-canon glossary pilot.

Preview routes are never runtime authority. No network calls or writes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

DEFAULT_MANIFEST = (
    "control/migrations/2026-11-10-canon-sharding/"
    "glossary_preview/manifest.json"
)
EXPECTED_SOURCE = "canons/ASCENDANT/10_World_Glossary.md"


class PreviewRouteError(ValueError):
    pass


def _safe_path(base: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise PreviewRouteError(f"invalid path: {relative!r}")
    parts = relative.split("/")
    if (relative.startswith("/") or any(part in {"", ".", ".."} for part in parts)
            or ":" in relative):
        raise PreviewRouteError(f"unsafe path: {relative!r}")
    resolved_base = base.resolve()
    target = resolved_base.joinpath(*parts).resolve()
    if not target.is_relative_to(resolved_base):
        raise PreviewRouteError(f"path escapes root: {relative!r}")
    return target


def git_blob_sha(payload: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    ).hexdigest()


def validate_preview(repo_root: Path, manifest_rel: str = DEFAULT_MANIFEST) -> dict:
    """Raise PreviewRouteError unless every shard and heading route is source-exact."""
    root = Path(repo_root).resolve()
    mf_path = _safe_path(root, manifest_rel)
    try:
        data = json.loads(mf_path.read_text(encoding="utf-8"))
        if (data.get("schema") != 1 or data.get("routing_schema") != 1
                or data.get("kind") != "NON_AUTHORITY_LOSSLESS_REHEARSAL"
                or data.get("authority_mode") != "preview_only"
                or data.get("canon") != "ASCENDANT"
                or data.get("source_path") != EXPECTED_SOURCE
                or data.get("domain") != "world_glossary"):
            raise PreviewRouteError("wrong version, scope or preview-only status")

        source_bytes = _safe_path(root, data["source_path"]).read_bytes()
        source = source_bytes.decode("utf-8")
        if (git_blob_sha(source_bytes) != data["source_blob_sha"]
                or len(source) != data["source_chars"]):
            raise PreviewRouteError("stale source blob or source length")
        if not re.fullmatch(r"[0-9a-f]{40}", data["source_ref"]):
            raise PreviewRouteError("invalid pinned source ref")

        parts = data["parts"]
        if len(parts) != data["part_count"] or not parts:
            raise PreviewRouteError("wrong number of parts")
        source_pos = 0
        pieces: list[str] = []
        migration_root = mf_path.parent.parent
        for number, item in enumerate(parts):
            if (item["start_char"] != source_pos
                    or item["end_char"] != source_pos + item["chars"]
                    or item["chars"] <= 0):
                raise PreviewRouteError(f"noncontiguous shard {number}")
            if not item["path"].startswith("glossary_preview/parts/"):
                raise PreviewRouteError(f"unexpected shard location {number}")
            content = _safe_path(migration_root, item["path"]).read_text(encoding="utf-8")
            if (len(content) != item["chars"]
                    or content != source[item["start_char"]:item["end_char"]]):
                raise PreviewRouteError(f"shard {number} differs from authoritative source")
            pieces.append(content)
            source_pos = item["end_char"]
        if "".join(pieces) != source:
            raise PreviewRouteError("shards do not reconstruct source exactly")

        routes = data.get("heading_routes")
        if not isinstance(routes, list) or not routes:
            raise PreviewRouteError("no heading routes")
        route_pos, seen_ids = 0, set()
        actual_starts = [0] + [m.start() for m in re.finditer(r"^## ", source, flags=re.M)]
        if len(routes) != len(actual_starts):
            raise PreviewRouteError("heading coverage count mismatch")
        for number, route in enumerate(routes):
            start = route["source_start_char"]
            end = route["source_end_char"]
            part_index = route["part_index"]
            identifier = route["id"]
            expected_end = actual_starts[number + 1] if number + 1 < len(routes) else len(source)
            if (identifier in seen_ids or identifier != f"glossary-section-{number:03d}"
                    or start != route_pos or start != actual_starts[number]
                    or end != expected_end or not start < end):
                raise PreviewRouteError(f"broken heading coverage at {number}")
            seen_ids.add(identifier)
            if not isinstance(part_index, int) or not 0 <= part_index < len(parts):
                raise PreviewRouteError(f"invalid part index at {number}")
            part = parts[part_index]
            if (start < part["start_char"] or end > part["end_char"]
                    or route["part_start_char"] != start - part["start_char"]
                    or route["part_end_char"] != end - part["start_char"]):
                raise PreviewRouteError(f"heading {number} crosses shard boundary")
            heading = "(preamble)" if number == 0 else source[start:end].splitlines()[0]
            if route["heading"] != heading:
                raise PreviewRouteError(f"wrong heading label at {number}")
            route_pos = end
        if route_pos != len(source):
            raise PreviewRouteError("trailing unmatched source text")
        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "source_blob_sha": data["source_blob_sha"],
            "source_chars": len(source),
            "part_count": len(parts),
            "heading_routes": len(routes),
        }
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, IndexError) as exc:
        raise PreviewRouteError(f"invalid or unreadable preview: {exc}") from exc


def lookup(repo_root: Path, term: str, manifest_rel: str = DEFAULT_MANIFEST) -> list[dict]:
    validate_preview(repo_root, manifest_rel)
    root = Path(repo_root).resolve()
    mf_path = _safe_path(root, manifest_rel)
    data = json.loads(mf_path.read_text(encoding="utf-8"))
    needle = term.strip().casefold()
    if not needle:
        raise PreviewRouteError("empty lookup term")
    result = []
    for route in data["heading_routes"]:
        if needle in route["heading"].casefold():
            result.append({
                "section_id": route["id"],
                "heading": route["heading"],
                "preview_path": str(mf_path.parent.parent.relative_to(root) /
                                    data["parts"][route["part_index"]]["path"]),
                "source_path": data["source_path"],
                "source_start_char": route["source_start_char"],
                "source_end_char": route["source_end_char"],
                "part_start_char": route["part_start_char"],
                "part_end_char": route["part_end_char"],
                "authority_mode": "preview_only",
            })
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=("validate", "lookup"))
    ap.add_argument("term", nargs="?")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = ap.parse_args()
    try:
        if args.command == "lookup":
            if args.term is None:
                raise PreviewRouteError("lookup requires a heading phrase")
            result = {"status": "PASS", "authority_mode": "preview_only",
                      "matches": lookup(args.root, args.term)}
        else:
            result = validate_preview(args.root)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except PreviewRouteError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
