#!/usr/bin/env python3
"""Strict, read-only validator and heading router for ASCENDANT authority previews.

IMPORTANT: These are engineering previews, never runtime canon. No network calls or writes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
MIGRATION_ROOT = "control/migrations/2026-11-10-canon-sharding"
DOMAINS = {
    "character_bible": "01_Character_Bible.md",
    "relationship_map": "03_Relationship_Map.md",
}
PART_CHAR_CEILING = 16000


class ShardPreviewError(ValueError):
    """Invalid, incomplete or stale non-authoritative preview."""


def safe_path(base: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative or ":" in relative:
        raise ShardPreviewError("invalid repository-relative path")
    components = relative.split("/")
    if relative.startswith("/") or any(c in ("", ".", "..") for c in components):
        raise ShardPreviewError("unsafe path or traversal")
    root = base.resolve()
    target = root.joinpath(*components).resolve()
    if not target.is_relative_to(root):
        raise ShardPreviewError("path escapes repository root")
    return target


def git_blob_sha(payload: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\x00" + payload
    ).hexdigest()


def manifest_path(root: Path, domain: str) -> Path:
    if domain not in DOMAINS:
        raise ShardPreviewError("unsupported preview domain")
    return safe_path(root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json")


def validate_domain(root: Path, domain: str) -> dict:
    if domain not in DOMAINS:
        raise ShardPreviewError("unsupported preview domain")
    base = Path(root).resolve()
    try:
        data = json.loads(manifest_path(base, domain).read_text(encoding="utf-8"))
        expected_source = f"canons/ASCENDANT/{DOMAINS[domain]}"
        if (
            data.get("schema") != 1
            or data.get("routing_schema") != 1
            or data.get("kind") != "NON_AUTHORITY_LOSSLESS_REHEARSAL"
            or data.get("authority_mode") != "preview_only"
            or data.get("canon") != "ASCENDANT"
            or data.get("domain") != domain
            or data.get("source_path") != expected_source
        ):
            raise ShardPreviewError("manifest is not an approved preview")
        if not re.fullmatch(r"[0-9a-f]{40}", data["source_ref"]):
            raise ShardPreviewError("invalid pinned source commit")
        src_bytes = safe_path(base, data["source_path"]).read_bytes()
        source = src_bytes.decode("utf-8")
        if (
            git_blob_sha(src_bytes) != data["source_blob_sha"]
            or len(source) != data["source_chars"]
        ):
            raise ShardPreviewError("source changed, or source length/hash mismatched")

        parts = data["parts"]
        if not isinstance(parts, list) or not parts or len(parts) != data["part_count"]:
            raise ShardPreviewError("invalid part list/count")
        location = base / MIGRATION_ROOT
        reconstructed = bytearray()
        offset = 0
        seen_parts: set[str] = set()
        for i, part in enumerate(parts):
            path = part["path"]
            if not path.startswith(f"{domain}_preview/parts/") or path in seen_parts:
                raise ShardPreviewError(f"duplicate or unsafe part path {i}")
            seen_parts.add(path)
            payload = safe_path(location, path).read_bytes()
            text = payload.decode("utf-8")
            chars = len(text)
            if (
                chars == 0
                or chars > PART_CHAR_CEILING
                or part["start_char"] != offset
                or part["end_char"] != offset + chars
                or part["chars"] != chars
                or text != source[offset:offset + chars]
            ):
                raise ShardPreviewError(f"broken shard {i}")
            if part["first_section"] > part["last_section"]:
                raise ShardPreviewError(f"invalid source section range in part {i}")
            offset += chars
            reconstructed.extend(payload)
        if bytes(reconstructed) != src_bytes or offset != len(source):
            raise ShardPreviewError("parts do not reproduce source bytes")

        starts = [0] + [
            match.start() for match in re.finditer(r"^## ", source, re.MULTILINE)
        ]
        routes = data["heading_routes"]
        if not isinstance(routes, list) or len(routes) != len(starts):
            raise ShardPreviewError("top-level heading coverage missing")
        for i, route in enumerate(routes):
            start = starts[i]
            end = starts[i + 1] if i + 1 < len(starts) else len(source)
            expected_ids = [
                j for j, part in enumerate(parts)
                if part["start_char"] < end and part["end_char"] > start
            ]
            heading = "(preamble)" if i == 0 else source[start:end].splitlines()[0]
            if (
                route["id"] != f"{domain}-section-{i:03d}"
                or route["heading"] != heading
                or route["source_start_char"] != start
                or route["source_end_char"] != end
                or route["part_indices"] != expected_ids
                or not expected_ids
            ):
                raise ShardPreviewError(f"incorrect heading route {i}")
            for part_index in expected_ids:
                p = parts[part_index]
                if not p["first_section"] <= i <= p["last_section"]:
                    raise ShardPreviewError(f"incorrect section metadata at route {i}")
        return {
            "status": "PASS",
            "domain": domain,
            "authority_mode": "preview_only",
            "source_blob_sha": data["source_blob_sha"],
            "source_codepoints": len(source),
            "parts": len(parts),
            "heading_routes": len(routes),
            "max_part_codepoints": max(part["chars"] for part in parts),
        }
    except ShardPreviewError:
        raise
    except (KeyError, TypeError, IndexError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ShardPreviewError(f"unreadable or malformed {domain} preview: {exc}") from exc


def lookup_heading(root: Path, domain: str, phrase: str) -> list[dict]:
    validate_domain(root, domain)
    needle = phrase.strip().casefold()
    if not needle:
        raise ShardPreviewError("empty heading search")
    data = json.loads(manifest_path(root, domain).read_text(encoding="utf-8"))
    matches = []
    for route in data["heading_routes"]:
        if needle not in route["heading"].casefold():
            continue
        matches.append({
            "id": route["id"],
            "heading": route["heading"],
            "preview_paths": [
                f"{MIGRATION_ROOT}/{data['parts'][i]['path']}"
                for i in route["part_indices"]
            ],
            "source_path": data["source_path"],
            "source_start_char": route["source_start_char"],
            "source_end_char": route["source_end_char"],
            "authority_mode": "preview_only",
        })
    return matches


def search_mentions(root: Path, domain: str, phrase: str,
                    max_results: int = 30) -> list[dict]:
    """Literal source-text search returning exact source routes, never conclusions.

    Matches in an ALT-SYNC section do not themselves establish current truth,
    character knowledge or permission. Check higher authority and PENDING.
    """
    validate_domain(root, domain)
    needle = phrase.strip().casefold()
    if len(needle) < 2 or max_results < 1 or max_results > 100:
        raise ShardPreviewError("query must contain at least 2 characters; limit 1..100")
    data = json.loads(manifest_path(root, domain).read_text(encoding="utf-8"))
    source = safe_path(Path(root).resolve(), data["source_path"]).read_text(encoding="utf-8")
    candidates = []
    for section_index, route in enumerate(data["heading_routes"]):
        passage = source[route["source_start_char"]:route["source_end_char"]]
        matches = passage.casefold().count(needle)
        if not matches:
            continue
        candidates.append({
            "section_id": route["id"],
            "heading": route["heading"],
            "source_path": data["source_path"],
            "source_start_char": route["source_start_char"],
            "source_end_char": route["source_end_char"],
            "preview_paths": [
                f"{MIGRATION_ROOT}/{data['parts'][i]['path']}"
                for i in route["part_indices"]
            ],
            "literal_match_count": matches,
            "heading_match": needle in route["heading"].casefold(),
            "authority_mode": "preview_only",
            "source_order": section_index,
        })
    candidates.sort(key=lambda hit: (
        -int(hit["heading_match"]), -hit["literal_match_count"], hit["source_order"]
    ))
    for item in candidates:
        del item["source_order"]
    return candidates[:max_results]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "lookup", "search"))
    parser.add_argument("domain", choices=sorted(DOMAINS), nargs="?")
    parser.add_argument("phrase", nargs="?")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        domains = (args.domain,) if args.domain else tuple(DOMAINS)
        if args.command in {"lookup", "search"}:
            if not args.domain or not args.phrase:
                raise ShardPreviewError("lookup/search requires a domain and phrase")
            matches = (
                lookup_heading(args.root, args.domain, args.phrase)
                if args.command == "lookup"
                else search_mentions(args.root, args.domain, args.phrase)
            )
            report = {"status": "PASS", "authority_mode": "preview_only",
                      "search_kind": args.command, "matches": matches}
        else:
            report = {
                "status": "PASS",
                "authority_mode": "preview_only",
                "reports": [validate_domain(args.root, name) for name in domains],
            }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except ShardPreviewError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
