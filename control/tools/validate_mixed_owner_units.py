#!/usr/bin/env python3
"""Source-exact, review-only ownership routing for mixed-topic canon sections.

Source units are not canonical shards and proposed hints are NOT authoritative
owners. Every original character/bond source section remains owned by the
numbered document until the atomic cutover and source conflict review.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from validate_authority_ownership_preview import validate_ownership
from validate_canon_shard_previews import MIGRATION_ROOT, ShardPreviewError, safe_path

ROOT = Path(__file__).resolve().parents[2]
OWNER_ROOT = MIGRATION_ROOT + "/normalization/owner_units"
DOMAINS = ("character_bible", "relationship_map")
EXPECTED_UNIT_COUNTS = {"character_bible": 863, "relationship_map": 804}
EXPECTED_PART_COUNTS = {"character_bible": 11, "relationship_map": 10}
HINTS = {
    "Umbra": "characters/umbra",
    "Umbra (as Vi)": "characters/umbra",
    "Umbra / Mistress of Shadows": "characters/umbra",
    "Phill": "characters/phill",
    "Phill (as Jake)": "characters/phill",
    "Jake (Phill)": "characters/phill",
    "Mira": "characters/mira",
    "Art": "characters/art",
    "Goddess Artemis": "characters/goddess_artemis",
    "Jake Thayne": "characters/jake_thayne",
    "Caleb Thayne": "characters/caleb_thayne",
    "Caleb": "characters/caleb_thayne",
    "Eve": "characters/eve",
    "Villy": "characters/villy",
    "Novi": "characters/novi",
    "Sylphie": "characters/sylphie",
    "Phill & Umbra": "relationships/phill_umbra",
    "Phill and Umbra": "relationships/phill_umbra",
    "Umbra and Phill": "relationships/phill_umbra",
    "Phill ↔ Umbra": "relationships/phill_umbra",
    "Phill & Mira": "relationships/phill_mira",
    "Phill ↔ Mira": "relationships/phill_mira",
    "Phill & Eve": "relationships/phill_eve",
    "Phill ↔ Eve": "relationships/phill_eve",
    "Phill and Jake Thayne": "relationships/phill_jake_thayne",
    "Phill & Jake Thayne": "relationships/phill_jake_thayne",
}
INLINE_BULLET = re.compile(r" - \*\*(?=[^*]{1,110}\*\*[:.])")
LABEL = re.compile(r"^(?:- )?\*\*([^*]{2,90})\*\*")
SOURCE_GAP = re.compile(r"GAP-ASC-|source gap|missing (?:literal|turn|export)", re.I)
KNOWLEDGE = re.compile(r"privat|secret|knowledge|consent|restricted|cover identit|disclos", re.I)
MECHANICS = re.compile(r"chosen|blessing|transcenden|class |skill |authority|item|stat sheet", re.I)
CONDITIONAL = re.compile(r"propos|trial|contract|approval|appoint|plan to|unresolved|pending", re.I)


class OwnerUnitRouteError(ValueError):
    pass


def _json(root: Path, path: str) -> dict:
    v = json.loads(safe_path(root, path).read_text(encoding="utf-8"))
    if not isinstance(v, dict):
        raise OwnerUnitRouteError("route data is not a JSON object")
    return v


def _unit(section_id: str, start: int, end: int, content: str) -> dict:
    m = LABEL.match(content.lstrip())
    label = m.group(1) if m else None
    normalized = label.rstrip(".:").strip() if label is not None else None
    hint = HINTS.get(normalized)
    kind = (
        "blank" if not content.strip() else
        "heading" if content.lstrip().startswith("## ") else
        "explicit_label" if label else "source_line"
    )
    risks = []
    if SOURCE_GAP.search(content):
        risks.append("source_gap")
    if KNOWLEDGE.search(content):
        risks.append("knowledge_privacy")
    if MECHANICS.search(content):
        risks.append("mechanics_authority")
    if CONDITIONAL.search(content):
        risks.append("conditional")
    return {
        "sid": section_id, "s": start, "e": end, "k": kind,
        "l": label, "h": hint, "r": risks,
    }


def _expected(source: str, review_sections: list[dict]) -> tuple[list[dict], list[dict]]:
    units = []
    summaries = []
    for section in review_sections:
        a, z = section["source_start_char"], section["source_end_char"]
        text = source[a:z]
        cuts = {0, len(text)}
        cuts.update(m.end() for m in re.finditer("\n", text))
        cuts.update(m.start() + 1 for m in INLINE_BULLET.finditer(text))
        cut = sorted(cuts)
        start_index = len(units)
        for p, q in zip(cut, cut[1:]):
            if q > p:
                units.append(_unit(section["section_id"], a+p, a+q, text[p:q]))
        chunk = units[start_index:]
        summaries.append({
            "sid": section["section_id"],
            "start": a,
            "end": z,
            "units": len(chunk),
            "labels": sum(u["l"] is not None for u in chunk),
            "hints": sum(u["h"] is not None for u in chunk),
        })
    return units, summaries


def validate(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    try:
        validate_ownership(root)
        owner = _json(root, MIGRATION_ROOT + "/normalization/ownership.json")
        reports = []
        for domain in DOMAINS:
            d = next(x for x in owner["domains"] if x["domain"] == domain)
            original = safe_path(root, d["source_path"]).read_text(encoding="utf-8")
            mf = _json(root, f"{OWNER_ROOT}/{domain}/manifest.json")
            if (
                mf.get("schema") != 1
                or mf.get("kind") != "NON_AUTHORITY_MIXED_SECTION_SOURCE_UNITS"
                or mf.get("authority_mode") != "preview_only"
                or mf.get("status") != "review_only_no_owners_activated"
                or mf.get("canon") != "ASCENDANT"
                or mf.get("domain") != domain
                or mf.get("source_ref") != owner["source_ref"]
                or mf.get("source_path") != d["source_path"]
                or mf.get("source_blob_sha") != d["source_blob_sha"]
                or mf.get("owner_preview_manifest") !=
                    MIGRATION_ROOT + "/normalization/ownership.json"
                or mf.get("boundaries") != "newline_and_explicit_bold_inline_bullet"
                or mf.get("rules") != {
                    "hint_policy": "exact_explicit_leading_labels_only",
                    "candidate_labels": HINTS,
                    "flags": "literal_keywords_not_current_fact_claims",
                }
            ):
                raise OwnerUnitRouteError(f"{domain}: unsafe or outdated source scope")
            sections = [
                x for x in d["sections"] if x["decision"] == "reconciliation_required"
            ]
            expected, summaries = _expected(original, sections)
            if (
                len(expected) != EXPECTED_UNIT_COUNTS[domain]
                or mf.get("review_sections") != summaries
                or mf.get("total_units") != len(expected)
                or mf.get("candidate_hint_units") != sum(u["h"] is not None for u in expected)
                or mf.get("unassigned_units") != sum(u["h"] is None for u in expected)
                or mf.get("explicitly_labeled_units") != sum(u["l"] is not None for u in expected)
            ):
                raise OwnerUnitRouteError(f"{domain}: incomplete source or unit coverage")
            part_list = mf.get("parts")
            if not isinstance(part_list, list) or len(part_list) != EXPECTED_PART_COUNTS[domain]:
                raise OwnerUnitRouteError(f"{domain}: missing or extra batch files")
            actual = []
            for batch_i, part in enumerate(part_list):
                path = f"{OWNER_ROOT}/{domain}/part-{batch_i:03d}.json"
                if (part != {"path": path, "unit_count": part.get("unit_count")}
                        or type(part.get("unit_count")) is not int):
                    raise OwnerUnitRouteError(f"{domain}: unsafe route batch path")
                bundle = _json(root, path)
                if (bundle.get("schema") != 1
                        or bundle.get("domain") != domain
                        or bundle.get("authority_mode") != "preview_only"
                        or not isinstance(bundle.get("units"), list)
                        or len(bundle["units"]) != part["unit_count"]
                        or not bundle["units"]):
                    raise OwnerUnitRouteError(f"{domain}: invalid inactive batch {batch_i}")
                for record in bundle["units"]:
                    if (not isinstance(record, dict)
                            or set(record) != {"sid", "s", "e", "k", "l", "h", "r"}):
                        raise OwnerUnitRouteError(f"{domain}: unsafe unit fields")
                actual.extend(bundle["units"])
            if actual != expected:
                raise OwnerUnitRouteError(
                    f"{domain}: changed source text, missing unit, forged hint or wrong offsets"
                )
            if sum(u["e"]-u["s"] for u in actual) != sum(
                sec["source_end_char"]-sec["source_start_char"] for sec in sections
            ):
                raise OwnerUnitRouteError(f"{domain}: source characters not fully preserved")
            reports.append({
                "domain": domain,
                "sections": len(sections),
                "source_units": len(actual),
                "explicitly_labeled_units": mf["explicitly_labeled_units"],
                "candidate_hint_units": mf["candidate_hint_units"],
                "unassigned_units": mf["unassigned_units"],
                "routing_parts": len(part_list),
                "authority_mode": "preview_only",
                "fully_reconciled_sections": 0,
            })
        return {"status": "PASS", "authority_mode": "preview_only", "reports": reports}
    except OwnerUnitRouteError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError,
            IndexError, json.JSONDecodeError, ShardPreviewError) as e:
        raise OwnerUnitRouteError(f"invalid/stale mixed-section routing: {e}") from e


def route(root: Path, domain: str, hint: str | None, limit: int) -> dict:
    validate(root)
    if domain not in DOMAINS or not 1 <= limit <= 100:
        raise OwnerUnitRouteError("choose a source domain and limit 1..100")
    if hint is not None and hint not in HINTS.values():
        raise OwnerUnitRouteError("unregistered ownership hint")
    mf = _json(root, f"{OWNER_ROOT}/{domain}/manifest.json")
    hits = []
    for part in mf["parts"]:
        records = _json(root, part["path"])["units"]
        for u in records:
            if u["h"] is not None and (hint is None or u["h"] == hint):
                hits.append({
                    "source_path": mf["source_path"],
                    "section_id": u["sid"], "start_char": u["s"], "end_char": u["e"],
                    "label": u["l"], "proposed_hint": u["h"],
                    "risks": u["r"], "authority_mode": "preview_only",
                })
    return {
        "status": "PASS", "authority_mode": "preview_only",
        "notice": "Candidate hints from explicit labels only; no canon ownership, knowledge or current status granted.",
        "matches": len(hits), "returned": min(limit, len(hits)),
        "results": hits[:limit],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "route"))
    parser.add_argument("--domain", choices=DOMAINS)
    parser.add_argument("--hint")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        if args.command == "validate":
            data = validate(args.root)
        else:
            if args.domain is None:
                raise OwnerUnitRouteError("route requires --domain")
            data = route(args.root, args.domain, args.hint, args.limit)
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    except OwnerUnitRouteError as e:
        print(json.dumps({"status": "FAIL", "error": str(e)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
