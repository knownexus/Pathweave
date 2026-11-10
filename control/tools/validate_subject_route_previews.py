#!/usr/bin/env python3
"""Read-only integrity check and retrieval for non-authoritative ASCENDANT subject maps.

Every index is derived from the exact numbered canon source and must regenerate
identically. Neither co-mention nor source order establishes current truth.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from validate_canon_shard_previews import (
    DOMAINS, MIGRATION_ROOT, ShardPreviewError, manifest_path,
    safe_path, validate_domain,
)

ROOT = Path(__file__).resolve().parents[2]
SUBJECT_INDEX_DIR = MIGRATION_ROOT + "/subject_routes"
EXPECTED_SUBJECTS = {
    "phill", "mira", "umbra", "art", "artemis", "jake_thayne",
    "caleb_thayne", "eve", "villy", "blue", "sylphie", "morenaga",
}
EXPECTED_RELATIONSHIPS = {
    "phill_umbra", "phill_mira", "phill_art", "phill_eve",
    "phill_jake", "jake_villy", "mira_art", "mira_eve",
}


EXPECTED_ALIASES = {
    "phill": ("Phill",),
    "mira": ("Mira", "Mirael Fen"),
    "umbra": ("Umbra", "Mistress of Shadows"),
    "art": ("Art",),
    "artemis": ("Artemis", "Godqueen"),
    "jake_thayne": ("Jake Thayne", "Jake"),
    "caleb_thayne": ("Caleb Thayne", "Caleb"),
    "eve": ("Eve",),
    "villy": ("Villy", "Vilastramoz"),
    "blue": ("Blue",),
    "sylphie": ("Sylphie",),
    "morenaga": ("Morenaga",),
}
EXPECTED_PAIR_ACTORS = {
    "phill_umbra": ("phill", "umbra"),
    "phill_mira": ("phill", "mira"),
    "phill_art": ("phill", "art"),
    "phill_eve": ("phill", "eve"),
    "phill_jake": ("phill", "jake_thayne"),
    "jake_villy": ("jake_thayne", "villy"),
    "mira_art": ("mira", "art"),
    "mira_eve": ("mira", "eve"),
}


def _load_json(root: Path, relative: str) -> dict:
    try:
        data = json.loads(safe_path(root, relative).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ShardPreviewError("route data must be an object")
        return data
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError) as exc:
        raise ShardPreviewError(f"invalid subject-route JSON: {exc}") from exc


def _pattern(aliases: list[str]) -> re.Pattern[str]:
    # ASCII names only in this preview; prevent Mira matching inside Meira.
    if not aliases or not all(isinstance(a, str) and a for a in aliases):
        raise ShardPreviewError("invalid aliases")
    sorted_aliases = sorted(aliases, key=lambda x: -len(x))
    return re.compile(
        r"(?<![A-Za-z0-9_])(?:" + "|".join(re.escape(a) for a in sorted_aliases)
        + r")(?![A-Za-z0-9_])"
    )


def _catalog(root: Path) -> dict:
    c = _load_json(root, f"{SUBJECT_INDEX_DIR}/catalog.json")
    if (c.get("schema") != 1 or c.get("kind") != "NON_AUTHORITY_SUBJECT_ROUTES"
            or c.get("canon") != "ASCENDANT"
            or c.get("authority_mode") != "preview_only"
            or set(x["id"] for x in c.get("subjects", [])) != EXPECTED_SUBJECTS
            or set(x["id"] for x in c.get("relationships", [])) != EXPECTED_RELATIONSHIPS
            or set(d["id"] for d in c.get("domains", [])) != set(DOMAINS)):
        raise ShardPreviewError("wrong scope, subject set or preview-only status")
    if (len(c["subjects"]) != len(EXPECTED_SUBJECTS)
            or len(c["relationships"]) != len(EXPECTED_RELATIONSHIPS)
            or len(c["domains"]) != len(DOMAINS)):
        raise ShardPreviewError("duplicate subject/relationship/domain IDs")
    for sub in c["subjects"]:
        if not sub.get("label") or not sub.get("caveat") or not sub.get("aliases"):
            raise ShardPreviewError("missing ambiguity guards")
        if tuple(sub["aliases"]) != EXPECTED_ALIASES[sub["id"]]:
            raise ShardPreviewError("subject alias set changed or unsafe")
        _pattern(sub["aliases"])
    for rel in c["relationships"]:
        if (len(rel.get("actors", [])) != 2
                or tuple(rel["actors"]) != EXPECTED_PAIR_ACTORS[rel["id"]]
                or rel.get("match_rule") !=
                "both actors literally mentioned in the same blank-line-separated source paragraph; candidate only"):
            raise ShardPreviewError("invalid relationship candidate semantics")
    return c


def validate_subject_routes(root: Path) -> dict:
    root = Path(root).resolve()
    catalog = _catalog(root)
    patterns = {s["id"]: _pattern(s["aliases"]) for s in catalog["subjects"]}
    reports: list[dict] = []
    for domain in DOMAINS:
        validate_domain(root, domain)  # validates exact original source and all preview fragments
        preview = _load_json(root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json")
        idx = _load_json(root, f"{SUBJECT_INDEX_DIR}/{domain}.json")
        config = next(x for x in catalog["domains"] if x["id"] == domain)
        if (catalog["source_ref"] != preview["source_ref"]
                or config.get("source_path") != preview["source_path"]
                or config.get("source_blob_sha") != preview["source_blob_sha"]
                or config.get("section_count") != len(preview["heading_routes"])
                or config.get("preview_manifest") !=
                f"{MIGRATION_ROOT}/{domain}_preview/manifest.json"
                or config.get("route_index") != f"{SUBJECT_INDEX_DIR}/{domain}.json"):
            raise ShardPreviewError(f"stale domain routing catalog for {domain}")
        if (idx.get("schema") != 1
                or idx.get("kind") != "NON_AUTHORITY_SUBJECT_ROUTE_INDEX"
                or idx.get("canon") != "ASCENDANT"
                or idx.get("authority_mode") != "preview_only"
                or idx.get("domain") != domain
                or idx.get("source_path") != preview["source_path"]
                or idx.get("source_blob_sha") != preview["source_blob_sha"]
                or idx.get("source_chars") != preview["source_chars"]
                or idx.get("section_count") != len(preview["heading_routes"])
                or set(idx.get("subject_routes", {})) != EXPECTED_SUBJECTS
                or set(idx.get("relationship_routes", {})) != EXPECTED_RELATIONSHIPS):
            raise ShardPreviewError(f"mismatched route index scope for {domain}")
        source = safe_path(root, preview["source_path"]).read_text(encoding="utf-8")
        sections = [
            source[r["source_start_char"]:r["source_end_char"]]
            for r in preview["heading_routes"]
        ]
        for subject in catalog["subjects"]:
            key = subject["id"]
            pattern = patterns[key]
            expected = []
            for section_i, section in enumerate(sections):
                occurrences = len(pattern.findall(section))
                if occurrences:
                    heading = preview["heading_routes"][section_i]["heading"]
                    expected.append([section_i, occurrences, int(bool(pattern.search(heading)))])
            if idx["subject_routes"][key] != expected:
                raise ShardPreviewError(f"missing or incorrect subject {key} in {domain}")
        for relationship in catalog["relationships"]:
            a, b = (patterns[actor] for actor in relationship["actors"])
            expected = []
            for section_i, section in enumerate(sections):
                pairs = sum(
                    bool(a.search(para)) and bool(b.search(para))
                    for para in re.split(r"\n{2,}", section)
                )
                if pairs:
                    expected.append([section_i, pairs])
            if idx["relationship_routes"][relationship["id"]] != expected:
                raise ShardPreviewError(
                    f"missing or incorrect pair {relationship['id']} in {domain}"
                )
        reports.append({
            "domain": domain, "source_blob_sha": preview["source_blob_sha"],
            "subjects": len(catalog["subjects"]),
            "relationship_candidates": len(catalog["relationships"]),
            "source_sections": len(sections),
            "subject_section_links": sum(len(v) for v in idx["subject_routes"].values()),
            "pair_section_links": sum(len(v) for v in idx["relationship_routes"].values()),
            "authority_mode": "preview_only",
        })
    return {"status": "PASS", "authority_mode": "preview_only", "domains": reports}


def retrieve_routes(root: Path, kind: str, identifier: str, limit: int = 12) -> dict:
    receipt = validate_subject_routes(root)
    catalog = _catalog(root)
    if not 1 <= limit <= 100:
        raise ShardPreviewError("limit must be from 1 to 100")
    if kind not in ("subject", "relationship"):
        raise ShardPreviewError("invalid lookup kind")
    definition = next((x for x in catalog[
        "subjects" if kind == "subject" else "relationships"
    ] if x["id"] == identifier), None)
    if definition is None:
        raise ShardPreviewError("unregistered subject/relationship ID")
    hits = []
    for domain in DOMAINS:
        preview = _load_json(root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json")
        routes = _load_json(root, f"{SUBJECT_INDEX_DIR}/{domain}.json")
        entries = routes[
            "subject_routes" if kind == "subject" else "relationship_routes"
        ][identifier]
        for entry in entries:
            sec_i, count = entry[:2]
            sec = preview["heading_routes"][sec_i]
            # Heading matches are ranked first. Remaining records are in source
            # order, NOT verified chronological or factual precedence.
            hits.append({
                "domain": domain,
                "source_path": preview["source_path"],
                "source_blob_sha": preview["source_blob_sha"],
                "section_id": sec["id"],
                "heading": sec["heading"],
                "source_start_char": sec["source_start_char"],
                "source_end_char": sec["source_end_char"],
                "preview_paths": [
                    f"{MIGRATION_ROOT}/{preview['parts'][i]['path']}"
                    for i in sec["part_indices"]
                ],
                "literal_occurrences" if kind == "subject"
                else "matching_paragraphs": count,
                "heading_match": bool(entry[2]) if kind == "subject" else False,
                "authority_mode": "preview_only",
            })
    hits.sort(key=lambda h: (
        0 if h["heading_match"] else 1, h["domain"], h["source_start_char"]
    ))
    return {
        "status": receipt["status"], "authority_mode": "preview_only",
        "kind": kind, "id": identifier,
        "caveat": definition.get("caveat", definition.get("match_rule")),
        "total_section_hits": len(hits), "returned": min(limit, len(hits)),
        "truncated": len(hits) > limit, "routes": hits[:limit],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "subject", "relationship"))
    parser.add_argument("id", nargs="?")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        report = (validate_subject_routes(args.root) if args.command == "validate"
                  else retrieve_routes(args.root, args.command, args.id, args.limit))
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ShardPreviewError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
