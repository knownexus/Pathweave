#!/usr/bin/env python3
"""Reconstruct a pinned newer-main snapshot from untouched frozen canon + exact append-only deltas.

Engineering read-only bridge: not a source of active RP authority. The live
main branch may advance after the observed SHA, so cutover remains blocked.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = "control/migrations/2026-11-10-canon-sharding/main_delta_overlay"
BASE_REF = "8a014271b84085fb27a954bf012f9b9fc0f20807"
OBSERVED_MAIN = "15ee59d84228d381ba65e796758bf12a8d0b0df3"
EXPECTED = {
    "character_bible": {
        "path": "canons/ASCENDANT/01_Character_Bible.md",
        "old_sha": "369652f15c1378023b76f5095cab236a11a97ce9",
        "new_sha": "dddf70abee722651fa6b781c3c7144c3216bb624",
        "added_chars": 10439, "parts": 2, "headings": 5,
    },
    "relationship_map": {
        "path": "canons/ASCENDANT/03_Relationship_Map.md",
        "old_sha": "2c3d9d2093b9d36f99a15538f27164f8eec00414",
        "new_sha": "98811adbec62f96d3dd48f37408e7183205bb2c0",
        "added_chars": 5232, "parts": 1, "headings": 5,
    },
    "world_glossary": {
        "path": "canons/ASCENDANT/10_World_Glossary.md",
        "old_sha": "767c7819b130792ca1294760d7692c163b80cd66",
        "new_sha": "32ae67b9465488fe6f700b27c200d14fe57669d1",
        "added_chars": 1177, "parts": 1, "headings": 1,
    },
    "mechanics_reference": {
        "path": "canons/ASCENDANT/07b_Mechanics_Reference.md",
        "old_sha": "02ea3b90550388683ee6cb38569ed702b3373d0d",
        "new_sha": "49a6d88b45d90d38ed5c0c610d35d4a361a9b99d",
        "added_chars": 6304, "parts": 1, "headings": 3,
    },
}
CRITICAL_BLOCKERS = {
    "canons/ASCENDANT/00_CURRENT_STATE.md",
    "canons/ASCENDANT/02_Phill_Stat_Sheet.md",
    "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md",
}


class MainOverlayError(ValueError):
    pass


def _file(root: Path, rel: str) -> Path:
    root = root.resolve()
    path = (root / rel).resolve()
    if path == root or not path.is_relative_to(root):
        raise MainOverlayError(f"unsafe path: {rel}")
    return path


def _read_json(root: Path, rel: str) -> dict:
    data = json.loads(_file(root, rel).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise MainOverlayError("expected JSON object")
    return data


def _git_hash(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    try:
        manifest = _read_json(root, f"{BASE}/manifest.json")
        if (
            manifest.get("schema") != 1
            or manifest.get("kind") != "NON_AUTHORITY_MAIN_APPEND_ONLY_OVERLAY"
            or manifest.get("authority_mode") != "preview_only"
            or manifest.get("canonical_ref") != "main"
            or manifest.get("frozen_base_ref") != BASE_REF
            or manifest.get("observed_main_sha") != OBSERVED_MAIN
            or manifest.get("scope") != "safe_append_only_sources_only"
            or manifest.get("cutover_status") !=
                "BLOCKED_PENDING_MAIN_REBASE_AND_ALL_AUTHORITATIVE_RECONCILIATION"
            or len(manifest.get("limitations", [])) < 3
        ):
            raise MainOverlayError("unsafe authority or snapshot status")

        inventory = _read_json(root, f"{BASE}/changed_files.json")
        if (
            inventory.get("schema") != 1
            or inventory.get("kind") != "NON_AUTHORITY_OBSERVED_MAIN_CHANGE_INVENTORY"
            or inventory.get("authority_mode") != "preview_only"
            or inventory.get("baseline_ref") != BASE_REF
            or inventory.get("observed_main_sha") != OBSERVED_MAIN
            or inventory.get("scope") != "all_changed_paths_since_frozen_base"
            or inventory.get("commits_ahead") != 11
            or inventory.get("git_compare_count") != 154
            or len(inventory.get("paths", [])) != 154
        ):
            raise MainOverlayError("changed-file inventory is incomplete or activated")

        unique_paths: set[str] = set()
        for row in inventory["paths"]:
            name = row.get("path")
            if (
                not isinstance(name, str)
                or not name or name.startswith("/")
                or ".." in Path(name).parts
                or name in unique_paths
                or row.get("status") not in ("modified", "added", "removed", "renamed")
                or type(row.get("additions")) is not int
                or type(row.get("deletions")) is not int
                or row["additions"] < 0 or row["deletions"] < 0
            ):
                raise MainOverlayError("unsafe or duplicate observed change")
            unique_paths.add(name)
            expected_kind = (
                "append_only_overlay_pinned"
                if name in (s["path"] for s in EXPECTED.values())
                else "critical_nonappend_or_unverified_blocker"
                if name in CRITICAL_BLOCKERS
                else "canon_related_review_required"
                if name.startswith("canons/ASCENDANT/")
                else "other_review_required"
            )
            if row.get("cutover_review") != expected_kind:
                raise MainOverlayError(f"wrong cutover classification: {name}")
        if not CRITICAL_BLOCKERS <= unique_paths:
            raise MainOverlayError("known nonappend/complex source blockers absent")

        sources = manifest.get("sources")
        if (
            not isinstance(sources, list)
            or len(sources) != len(EXPECTED)
            or [s.get("domain") for s in sources] != list(EXPECTED)
        ):
            raise MainOverlayError("append-only document set changed")
        receipts = []
        for src in sources:
            domain = src["domain"]
            expected = EXPECTED[domain]
            old_bytes = _file(root, expected["path"]).read_bytes()
            old_text = old_bytes.decode("utf-8")
            if (
                src.get("source_path") != expected["path"]
                or src.get("old_blob_sha") != expected["old_sha"]
                or src.get("new_blob_sha") != expected["new_sha"]
                or _git_hash(old_bytes) != expected["old_sha"]
                or src.get("old_chars") != len(old_text)
                or len(src.get("parts", [])) != expected["parts"]
                or src.get("added_chars") != expected["added_chars"]
                or src.get("new_chars") != src["old_chars"] + src["added_chars"]
            ):
                raise MainOverlayError(f"{domain}: source or version mismatch")

            raw_deltas = []
            for i, part in enumerate(src["parts"]):
                path = f"{BASE}/{domain}/part-{i:03d}.md"
                if part.get("path") != path:
                    raise MainOverlayError(f"{domain}: wrong part path")
                blob = _file(root, path).read_bytes()
                value = blob.decode("utf-8")
                if (
                    part.get("blob_sha") != _git_hash(blob)
                    or type(part.get("chars")) is not int
                    or not 0 < part["chars"] <= 7800
                    or part["chars"] != len(value)
                ):
                    raise MainOverlayError(f"{domain}: modified, empty, or oversized part")
                raw_deltas.append(blob)
            suffix = b"".join(raw_deltas)
            text_suffix = suffix.decode("utf-8")
            combined = old_bytes + suffix
            if (
                len(text_suffix) != src["added_chars"]
                or len(combined.decode("utf-8")) != src["new_chars"]
                or _git_hash(combined) != expected["new_sha"]
            ):
                raise MainOverlayError(f"{domain}: reconstructed newer main blob changed")

            markers = list(re.finditer(r"^## ", text_suffix, flags=re.MULTILINE))
            headings = []
            for i, mark in enumerate(markers):
                next_line = text_suffix.find("\n", mark.start())
                title = text_suffix[mark.start(): next_line if next_line >= 0 else len(text_suffix)]
                headings.append({
                    "heading": title,
                    "source_start_char": len(old_text) + mark.start(),
                    "source_end_char": (
                        len(old_text) + markers[i + 1].start()
                        if i + 1 < len(markers) else len(old_text) + len(text_suffix)
                    ),
                })
            if (
                len(headings) != expected["headings"]
                or src.get("appended_headings") != headings
            ):
                raise MainOverlayError(f"{domain}: changed or missing appended heading routes")
            receipts.append({
                "domain": domain,
                "original_blob_sha": expected["old_sha"],
                "reconstructed_main_blob_sha": expected["new_sha"],
                "appended_codepoints": len(text_suffix),
                "new_heading_routes": len(headings),
                "preview_parts": len(raw_deltas),
                "authority_mode": "preview_only",
            })
        return {
            "status": "PASS", "authority_mode": "preview_only",
            "observed_main_sha": OBSERVED_MAIN,
            "changed_main_paths": 154,
            "cutover_status": "BLOCKED",
            "appended_total_codepoints": sum(r["appended_codepoints"] for r in receipts),
            "sources": receipts,
        }
    except MainOverlayError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError, IndexError,
            json.JSONDecodeError) as error:
        raise MainOverlayError(f"malformed or stale delta overlay: {error}") from error


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), indent=2))
    except MainOverlayError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
