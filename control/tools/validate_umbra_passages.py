#!/usr/bin/env python3
"""Validate and query source-exact, non-authoritative Umbra paragraph excerpts.

NOT a story-canon router. This only indexes passages from the frozen numbered
source files. Unselected passages remain locatable by exact source offsets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from validate_canon_shard_previews import MIGRATION_ROOT, safe_path, validate_domain
from validate_subject_route_previews import validate_subject_routes

ROOT = Path(__file__).resolve().parents[2]
DOMAINS = ("character_bible", "relationship_map")
SUBDIR = MIGRATION_ROOT + "/umbra_passages"
CAP = 12000
ALIAS_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])(?:Umbra|Mistress of Shadows)(?![A-Za-z0-9_])"
)


class UmbraPassageError(ValueError):
    pass


def _json(root: Path, path: str) -> dict:
    obj = json.loads(safe_path(root, path).read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise UmbraPassageError("expected JSON object")
    return obj


def _blob(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def load(root: Path, domain: str) -> tuple[dict, dict, dict, str]:
    if domain not in DOMAINS:
        raise UmbraPassageError("unsupported source domain")
    root = Path(root).resolve()
    mf = _json(root, f"{SUBDIR}/{domain}/manifest.json")
    pv = _json(root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json")
    idx = _json(root, f"{MIGRATION_ROOT}/subject_routes/{domain}.json")
    if (
        mf.get("schema") != 1
        or mf.get("kind") != "NON_AUTHORITY_UMBRA_PARAGRAPH_EXCERPTS"
        or mf.get("authority_mode") != "preview_only"
        or mf.get("canon") != "ASCENDANT"
        or mf.get("subject_id") != "umbra"
        or mf.get("domain") != domain
        or mf.get("selector") != "literal_alias_or_umbra_heading_context"
        or mf.get("file_char_limit") != CAP
        or mf.get("source_ref") != pv["source_ref"]
        or mf.get("source_path") != pv["source_path"]
        or mf.get("source_blob_sha") != pv["source_blob_sha"]
        or mf.get("source_chars") != pv["source_chars"]
        or mf.get("heading_route_manifest") !=
            f"{MIGRATION_ROOT}/{domain}_preview/manifest.json"
        or mf.get("subject_route_index") !=
            f"{MIGRATION_ROOT}/subject_routes/{domain}.json"
    ):
        raise UmbraPassageError(f"{domain}: inactive-source scope mismatch")
    source = safe_path(root, mf["source_path"]).read_text(encoding="utf-8")
    return mf, pv, idx, source


def validate(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    try:
        for domain in DOMAINS:
            validate_domain(root, domain)
        validate_subject_routes(root)
        reports = []
        for domain in DOMAINS:
            mf, pv, idx, source = load(root, domain)
            selected_sections = idx["subject_routes"]["umbra"]
            expected = []
            for sec_no, (_num, _mentions, _head_hit) in enumerate(selected_sections):
                section_index = selected_sections[sec_no][0]
                section = pv["heading_routes"][section_index]
                start = section["source_start_char"]
                stop = section["source_end_char"]
                passage = source[start:stop]
                breaks = [0] + [m.end() for m in re.finditer(r"\n{2,}", passage)] + [len(passage)]
                heading_context = bool(ALIAS_PATTERN.search(section["heading"]))
                for j in range(len(breaks)-1):
                    lo, hi = breaks[j], breaks[j+1]
                    if hi <= lo:
                        continue
                    para_text = passage[lo:hi]
                    direct = bool(ALIAS_PATTERN.search(para_text))
                    selected = direct or heading_context
                    expected.append({
                        "id": f"{domain}-paragraph-{len(expected):04d}",
                        "section_id": section["id"],
                        "section_index": section_index,
                        "source_start_char": start+lo,
                        "source_end_char": start+hi,
                        "selected": selected,
                        "selection_reason": (
                            "literal_alias" if direct else
                            "heading_context" if heading_context else "not_selected"
                        ),
                    })
            stored = mf.get("paragraphs")
            if not isinstance(stored, list) or len(stored) != len(expected):
                raise UmbraPassageError(f"{domain}: paragraph coverage incomplete")
            runlist = mf.get("runs")
            partlist = mf.get("parts")
            if (not isinstance(runlist, list) or not isinstance(partlist, list)
                    or not partlist or not runlist):
                raise UmbraPassageError(f"{domain}: missing source runs/parts")
            by_id = {}
            for i, run in enumerate(runlist):
                rid = f"{domain}-run-{i:04d}"
                if run.get("id") != rid or rid in by_id:
                    raise UmbraPassageError(f"{domain}: wrong or duplicated run ID")
                by_id[rid] = run
            seen_runs = []
            selected_cp = 0
            for i, (record, expect) in enumerate(zip(stored, expected)):
                if any(record.get(k) != v for k, v in expect.items()):
                    raise UmbraPassageError(f"{domain}: wrong paragraph classification or offset {i}")
                ids = record.get("run_ids")
                if not isinstance(ids, list):
                    raise UmbraPassageError(f"{domain}: missing paragraph run IDs")
                if not expect["selected"]:
                    if ids:
                        raise UmbraPassageError(f"{domain}: excluded paragraph copied into an excerpt")
                    continue
                if not ids:
                    raise UmbraPassageError(f"{domain}: selected paragraph has no copy")
                cursor = expect["source_start_char"]
                for rid in ids:
                    run = by_id.get(rid)
                    if (run is None or run.get("paragraph_id") != expect["id"]
                            or run.get("section_id") != expect["section_id"]
                            or run.get("source_start_char") != cursor
                            or type(run.get("source_end_char")) is not int
                            or run["source_end_char"] > expect["source_end_char"]
                            or run["source_end_char"] <= cursor):
                        raise UmbraPassageError(f"{domain}: gap/overlap or forged source span")
                    cursor = run["source_end_char"]
                    seen_runs.append(rid)
                if cursor != expect["source_end_char"]:
                    raise UmbraPassageError(f"{domain}: incomplete selected paragraph")
                selected_cp += cursor - expect["source_start_char"]
            if seen_runs != [r["id"] for r in runlist]:
                raise UmbraPassageError(f"{domain}: extra/unordered source runs")

            file_cp = 0
            seen_part_paths = set()
            for pno, part in enumerate(partlist):
                relative = part.get("path")
                if (not isinstance(relative, str)
                        or not relative.startswith(f"umbra_passages/{domain}/parts/")
                        or relative in seen_part_paths
                        or relative != f"umbra_passages/{domain}/parts/part-{pno:03d}.md"):
                    raise UmbraPassageError(f"{domain}: part path unsafe or out of order")
                seen_part_paths.add(relative)
                raw = safe_path(root, f"{MIGRATION_ROOT}/{relative}").read_bytes()
                txt = raw.decode("utf-8")
                if (_blob(raw) != part.get("source_blob_sha")
                        or not 0 < len(txt) <= CAP
                        or len(txt) != part.get("chars")):
                    raise UmbraPassageError(f"{domain}: changed/oversized excerpt file")
                ids = [r["id"] for r in runlist if r["part_index"] == pno]
                if ids != part.get("run_ids") or not ids:
                    raise UmbraPassageError(f"{domain}: missing/added part-run link")
                offset = 0
                for rid in ids:
                    run = by_id[rid]
                    begin, end = run.get("part_start_char"), run.get("part_end_char")
                    source_start, source_end = run["source_start_char"], run["source_end_char"]
                    if (type(begin) is not int or type(end) is not int
                            or begin != offset or end <= begin or end > len(txt)
                            or txt[begin:end] != source[source_start:source_end]):
                        raise UmbraPassageError(f"{domain}: excerpt not byte/source exact")
                    offset = end
                if offset != len(txt):
                    raise UmbraPassageError(f"{domain}: unexplained excerpt tail")
                file_cp += len(txt)
            if file_cp != selected_cp:
                raise UmbraPassageError(f"{domain}: extraction length mismatch")
            reports.append({
                "domain": domain, "status": "PASS", "authority_mode": "preview_only",
                "source_blob_sha": mf["source_blob_sha"],
                "tracked_sections": len(selected_sections),
                "tracked_paragraphs": len(stored),
                "selected_paragraphs": sum(x["selected"] for x in stored),
                "unselected_paragraphs": sum(not x["selected"] for x in stored),
                "excerpt_runs": len(runlist), "excerpt_parts": len(partlist),
                "excerpt_codepoints": file_cp,
                "max_part_codepoints": max(p["chars"] for p in partlist),
                "all_paragraphs_source_locatable": True,
            })
        return {"status": "PASS", "authority_mode": "preview_only", "reports": reports}
    except UmbraPassageError:
        raise
    except (OSError, UnicodeError, TypeError, KeyError, ValueError, IndexError,
            json.JSONDecodeError) as exc:
        raise UmbraPassageError(f"stale, malformed or unsafe excerpt map: {exc}") from exc


def find(root: Path, phrase: str, domain: str | None, limit: int) -> dict:
    validate(root)
    if not isinstance(phrase, str) or len(phrase.strip()) < 2 or not 1 <= limit <= 100:
        raise UmbraPassageError("search needs 2+ characters and limit 1..100")
    hits = []
    for d in ([domain] if domain else DOMAINS):
        mf, pv, _idx, source = load(root, d)
        run_by_id = {r["id"]: r for r in mf["runs"]}
        needle = phrase.casefold()
        for para in mf["paragraphs"]:
            if not para["selected"]:
                continue  # always search original file for exhaustive answers
            snippet = source[para["source_start_char"]:para["source_end_char"]]
            if needle not in snippet.casefold():
                continue
            run_paths = list(dict.fromkeys(
                f"{MIGRATION_ROOT}/{mf['parts'][run_by_id[rid]['part_index']]['path']}"
                for rid in para["run_ids"]
            ))
            hits.append({
                "domain": d, "paragraph_id": para["id"],
                "section_id": para["section_id"],
                "source_path": mf["source_path"],
                "source_start_char": para["source_start_char"],
                "source_end_char": para["source_end_char"],
                "preview_paths": run_paths,
                "selection_reason": para["selection_reason"],
                "authority_mode": "preview_only",
            })
    return {
        "status": "PASS", "authority_mode": "preview_only",
        "incomplete_by_design": True,
        "notice": "Literal hits in candidate Umbra excerpts only. No current-fact, knowledge, privacy or identity inference. Unselected paragraphs remain in the numbered source.",
        "total_matches": len(hits), "truncated": len(hits) > limit,
        "results": hits[:limit],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "find"))
    parser.add_argument("phrase", nargs="?")
    parser.add_argument("--domain", choices=DOMAINS)
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        answer = (validate(args.root) if args.command == "validate"
                  else find(args.root, args.phrase, args.domain, args.limit))
        print(json.dumps(answer, ensure_ascii=False, indent=2))
        return 0
    except UmbraPassageError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
