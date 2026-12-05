#!/usr/bin/env python3
"""Scene, location and body registry for ASCENDANT.

Files (all in canons/ASCENDANT/registry/):
  locations.yaml   editable lookup of every known place (ID, name, aliases, parent, kind, status)
  characters.yaml  character IDs, names, aliases and sheets
  bodies.yaml      where each body of Phill is, with a location history
  LOCATION_LOOKUP.md  human-readable table generated from the three files (never edit by hand)

Commands:
  scene_registry.py --check            validate everything against 00_CURRENT_STATE.md (exit 1 on errors)
  scene_registry.py --write            regenerate the Scene IDs block in the state and LOCATION_LOOKUP.md
  scene_registry.py --lookup "Name"    resolve a place or character name to its ID
  scene_registry.py --where            print each body's location
  scene_registry.py --move BODY-id LOC-id [--cp CHECKPOINT] [--note TEXT]   move a body and record history
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # CI installs PyYAML; locally the check is skipped with a notice.
    yaml = None

ROOT = Path(__file__).resolve().parents[2]
CANON = ROOT / "canons/ASCENDANT"
REG = CANON / "registry"
STATE = CANON / "00_CURRENT_STATE.md"
LOOKUP = REG / "LOCATION_LOOKUP.md"
BUNDLE = REG / "registry.json"
BLOCK_LABEL = "**Scene IDs**"
MODES = {"focus", "active", "automated", "paused", "independent"}
STATUSES = {"established", "design", "inferred", "unstated"}
THREAD_CAP = 120 * 10**27  # at least 120 octillion comfortable threads (5 Dec 2026, 02 §1.34); was 491,520


def norm(text: str) -> str:
    text = text.replace("’", "'").replace("`", "").strip().lower()
    text = re.sub(r"\s+", " ", text).rstrip(".").strip()
    return re.sub(r"^(the|a|an) ", "", text)


def load(name: str):
    return yaml.safe_load((REG / name).read_text(encoding="utf-8")) or {}


class Registry:
    def __init__(self):
        self.locs = {l["id"]: l for l in load("locations.yaml").get("locations", [])}
        self.chars = {c["id"]: c for c in load("characters.yaml").get("characters", [])}
        self.bodies = {b["id"]: b for b in load("bodies.yaml").get("bodies", [])}
        self.loc_names, self.char_names = {}, {}
        for table, names in ((self.locs, self.loc_names), (self.chars, self.char_names)):
            for item in table.values():
                for n in [item["name"], *item.get("aliases", [])]:
                    names.setdefault(norm(n), set()).add(item["id"])

    def resolve_loc(self, text: str):
        """Return the set of location IDs a text could mean (tries the text, then without a bracketed note)."""
        for candidate in (text, re.sub(r"\s*\(.*?\)", "", text)):
            hit = self.loc_names.get(norm(candidate))
            if hit:
                return hit
        return set()

    def resolve_char(self, text: str):
        return self.char_names.get(norm(text), set())

    def loc_path(self, loc_id: str) -> str:
        parts, seen = [], set()
        while loc_id and loc_id not in seen and loc_id in self.locs:
            seen.add(loc_id)
            parts.append(self.locs[loc_id]["name"])
            loc_id = self.locs[loc_id].get("parent")
        return " > ".join(reversed(parts))


def parse_state():
    text = STATE.read_text(encoding="utf-8")
    g = lambda pat, flags=re.M: (re.search(pat, text, flags) or [None, None])[1]
    info = {
        "checkpoint": g(r"^\*\*Current checkpoint:\*\* `([^`]+)`"),
        "checkpoint_place": g(r"^\*\*Current checkpoint:\*\* `[^`]+` — (.+?) \(the active scene\)"),
        "saved_place": g(r"^\*\*Saved endpoint:\*\* `[^`]+` msg \d+, \*\*(.+?)\*\*"),
        "saved_endpoint": g(r"^\*\*Saved endpoint:\*\* `([^`]+)` msg (\d+)") and
            "%s#%s" % re.search(r"^\*\*Saved endpoint:\*\* `([^`]+)` msg (\d+)", text, re.M).groups(),
        "location": g(r"^\*\*Location:\*\* (.+)$"),
        "present": g(r"^\*\*Present:\*\* (.+)$"),
        "exact_place": g(r"^\*\*Exact endpoint\*\* `[^`]+` msg \d+ \((?:in )?(.+?)\)"),
        "rows": [],
        "block": None,
    }
    if info["location"]:
        info["location"] = re.split(r"\.\s+Private|\.$", info["location"])[0].strip()
    if info["present"]:
        info["present"] = info["present"].rstrip(".")
    for line in text.splitlines():
        if line.startswith("| Phill"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 9:
                info["rows"].append({"label": c[0], "threads": c[1].replace(",", ""), "bodies": c[2],
                                     "where": c[3], "rate": c[4], "with": c[5], "doing": c[6],
                                     "mode": c[7], "last": c[8].replace("`", "")})
    m = re.search(re.escape(BLOCK_LABEL) + r"[^\n]*\n\n```yaml\n(.*?)```", text, re.S)
    if m:
        info["block"] = (yaml.safe_load(m.group(1)) or {}).get("scene", {})
    return info, text


def check() -> list[str]:
    errors: list[str] = []
    e = errors.append
    reg = Registry()

    # --- registry hygiene
    for kind, table, pre in (("location", reg.locs, "LOC-"), ("character", reg.chars, "CHR-"), ("body", reg.bodies, "BODY-")):
        for i in table:
            if not re.fullmatch(pre + r"[a-z0-9][a-z0-9-]*", i):
                e(f"{kind} ID {i!r} must look like {pre}lower-case-words")
    for label, names in (("location", reg.loc_names), ("character", reg.char_names)):
        for n, ids in names.items():
            if len(ids) > 1:
                e(f"{label} name/alias {n!r} is used by more than one ID: {', '.join(sorted(ids))}")
    for lid, loc in reg.locs.items():
        if loc.get("status") not in STATUSES:
            e(f"{lid}: status must be one of {sorted(STATUSES)}")
        parent = loc.get("parent")
        if parent and parent not in reg.locs:
            e(f"{lid}: parent {parent} is not a known location")
        seen, cur = set(), lid
        while cur:
            if cur in seen:
                e(f"{lid}: parent chain loops")
                break
            seen.add(cur)
            cur = reg.locs.get(cur, {}).get("parent")
    for cid, ch in reg.chars.items():
        sheet = ch.get("sheet")
        if sheet and not (CANON / sheet).exists():
            e(f"{cid}: sheet {sheet} does not exist")
    for bid, b in reg.bodies.items():
        if b.get("location") not in reg.locs:
            e(f"{bid}: location {b.get('location')!r} is not a known location ID")
        if b.get("mode") not in MODES:
            e(f"{bid}: mode must be one of {sorted(MODES)}")
        for cid in b.get("with", []):
            if cid not in reg.chars:
                e(f"{bid}: 'with' character {cid} is not in characters.yaml")
        for h in b.get("history", []):
            if h.get("location") not in reg.locs:
                e(f"{bid}: history location {h.get('location')!r} is not a known location ID")
    focus = [b for b in reg.bodies.values() if b.get("mode") == "focus"]
    if len(focus) != 1:
        e(f"bodies.yaml must have exactly one focus body (found {len(focus)})")
        return errors
    fb = focus[0]

    # --- state vs registry
    info, _ = parse_state()
    block = info["block"]
    if not block:
        e("00_CURRENT_STATE.md has no Scene IDs block (run control/tools/scene_registry.py --write)")
        return errors
    scene_loc = block.get("location_id")
    if scene_loc not in reg.locs:
        e(f"scene block location_id {scene_loc!r} is not a known location")
    if block.get("focus_body") != fb["id"]:
        e(f"scene block focus_body {block.get('focus_body')} differs from the focus body in bodies.yaml ({fb['id']})")
    if fb["location"] != scene_loc:
        e(f"focus body {fb['id']} is at {fb['location']} but the scene location is {scene_loc}")
    if block.get("checkpoint") != info["checkpoint"]:
        e(f"scene block checkpoint {block.get('checkpoint')} differs from the state's current checkpoint {info['checkpoint']}")
    if block.get("endpoint") != info["saved_endpoint"]:
        e(f"scene block endpoint {block.get('endpoint')} differs from the Saved endpoint {info['saved_endpoint']}")
    for field, text in (("checkpoint line", info["checkpoint_place"]), ("Saved endpoint", info["saved_place"]),
                        ("Location", info["location"]), ("Exact endpoint", info["exact_place"])):
        if not text:
            e(f"state {field} place is missing or unparsable")
            continue
        ids = reg.resolve_loc(text)
        if ids != {scene_loc}:
            e(f"state {field} place {text!r} resolves to {sorted(ids) or 'nothing'}, not {scene_loc} "
              "(use the registry name or add an alias)")
    # Present line
    names = [n for n in re.split(r",\s*|\s+and\s+", info["present"] or "") if n.strip()]
    present_ids = set()
    for n in names:
        ids = reg.resolve_char(n)
        if len(ids) != 1:
            e(f"Present name {n!r} does not resolve to exactly one character ID")
        present_ids |= ids
    if present_ids != set(block.get("present", [])):
        e(f"Present line IDs {sorted(present_ids)} differ from scene block present {sorted(block.get('present', []))}")
    for cid in block.get("present", []):
        if cid not in reg.chars:
            e(f"scene block present {cid} is not in characters.yaml")
    # roster
    seen_labels = set()
    focus_rows = 0
    total = 0
    for row in info["rows"]:
        body = next((b for b in reg.bodies.values() if b["label"] == row["label"]), None)
        if not body:
            e(f"roster row {row['label']!r} has no body in bodies.yaml")
            continue
        seen_labels.add(row["label"])
        if row["mode"] == "focus":
            focus_rows += 1
        if row["mode"] != body["mode"]:
            e(f"{row['label']}: roster mode {row['mode']} differs from bodies.yaml {body['mode']}")
        if row["threads"] != str(body["threads"]) or row["bodies"] != str(body.get("count", 1)):
            e(f"{row['label']}: roster threads/bodies {row['threads']}/{row['bodies']} differ from bodies.yaml "
              f"{body['threads']}/{body.get('count', 1)}")
        ids = reg.resolve_loc(row["where"])
        if ids != {body["location"]}:
            e(f"{row['label']}: roster place {row['where']!r} resolves to {sorted(ids) or 'nothing'}, "
              f"not {body['location']}")
        if row["last"] != body.get("last_message"):
            e(f"{row['label']}: roster last message {row['last']} differs from bodies.yaml {body.get('last_message')}")
        total += int(row["threads"])
    if focus_rows != 1:
        e(f"the roster must have exactly one focus row (found {focus_rows})")
    for b in reg.bodies.values():
        if b["label"] not in seen_labels:
            e(f"{b['id']} ({b['label']}) is in bodies.yaml but not in the state roster")
    if total > THREAD_CAP:
        e(f"roster threads {total:,} exceed the cap {THREAD_CAP:,}")
    # lookup freshness
    if not LOOKUP.exists() or LOOKUP.read_text(encoding="utf-8") != render_lookup(reg):
        e("registry/LOCATION_LOOKUP.md is stale (run control/tools/scene_registry.py --write)")
    if not BUNDLE.exists() or BUNDLE.read_text(encoding="utf-8") != render_bundle(reg):
        e("registry/registry.json is stale (run control/tools/scene_registry.py --write)")
    return errors


def render_lookup(reg: Registry) -> str:
    here: dict[str, list[str]] = {}
    for b in reg.bodies.values():
        here.setdefault(b["location"], []).append(b["label"])
    out = ["# Location lookup (generated)", "",
           "**Generated** by `control/tools/scene_registry.py --write` from `locations.yaml`, `characters.yaml` and "
           "`bodies.yaml`. Do not edit this file; edit the YAML and regenerate. See `README.md`.", "",
           "## Where each body is", "", "| Body | Label | Location | Path | Mode |", "|---|---|---|---|---|"]
    for b in reg.bodies.values():
        out.append(f"| `{b['id']}` | {b['label']} | `{b['location']}` | {reg.loc_path(b['location'])} | {b['mode']} |")
    out += ["", "## All known locations", "",
            "| ID | Name | Aliases | Path | Kind | Status | Bodies here | Source / note |", "|---|---|---|---|---|---|---|---|"]
    for lid in sorted(reg.locs, key=lambda i: reg.loc_path(i).lower()):
        l = reg.locs[lid]
        alias = "; ".join(l.get("aliases", [])) or "—"
        note = "; ".join(x for x in (l.get("source"), l.get("note")) if x) or "—"
        out.append(f"| `{lid}` | {l['name']} | {alias} | {reg.loc_path(lid)} | {l.get('kind','')} | {l.get('status','')} | "
                   f"{', '.join(here.get(lid, [])) or '—'} | {note} |")
    return "\n".join(out) + "\n"


def render_bundle(reg: Registry) -> str:
    """One JSON file for plugins: every ID with its names, the body locations and the current scene."""
    info, _ = parse_state()
    data = {
        "schema": "pathweave-scene-registry/v1",
        "canon": "ASCENDANT",
        "scene": info["block"],
        "locations": [{**l, "path": reg.loc_path(l["id"])} for l in reg.locs.values()],
        "characters": [{k: c.get(k) for k in ("id", "name", "aliases", "sheet")} for c in reg.chars.values()],
        "bodies": [{k: b.get(k) for k in ("id", "label", "threads", "count", "time_rate", "location", "mode",
                                          "last_message", "with")} for b in reg.bodies.values()],
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def render_block(reg: Registry, info) -> str:
    fb = next(b for b in reg.bodies.values() if b["mode"] == "focus")
    present = fb.get("present") or (["CHR-phill"] + [c for c in fb.get("with", []) if c != "CHR-phill"])
    lines = ["scene:", f"  checkpoint: {info['checkpoint']}", f"  location_id: {fb['location']}",
             f"  focus_body: {fb['id']}", f"  present: [{', '.join(present)}]", f"  endpoint: {info['saved_endpoint']}"]
    return "\n".join(lines) + "\n"


def write():
    reg = Registry()
    info, text = parse_state()
    block = render_block(reg, info)
    new = (f"{BLOCK_LABEL} (generated from `registry/bodies.yaml` by `control/tools/scene_registry.py --write`; "
           f"edit the registry, not this block):\n\n```yaml\n{block}```\n")
    pat = re.compile(re.escape(BLOCK_LABEL) + r"[^\n]*\n\n```yaml\n.*?```\n", re.S)
    if pat.search(text):
        text = pat.sub(lambda m: new, text, count=1)
    else:
        marker = "**Exact endpoint**"
        if marker not in text:
            sys.exit("cannot find the Exact endpoint line to place the block before")
        text = text.replace(marker, new + "\n" + marker, 1)
    STATE.write_text(text, encoding="utf-8")
    LOOKUP.write_text(render_lookup(reg), encoding="utf-8")
    BUNDLE.write_text(render_bundle(Registry()), encoding="utf-8")
    print("wrote the Scene IDs block, registry/LOCATION_LOOKUP.md and registry/registry.json")


def move(body_id: str, loc_id: str, cp: str | None, note: str | None):
    path = REG / "bodies.yaml"
    reg = Registry()
    if body_id not in reg.bodies or loc_id not in reg.locs:
        sys.exit("unknown body or location ID")
    raw = path.read_text(encoding="utf-8")
    i = raw.index(f"  - id: {body_id}\n")
    j = raw.find("\n  - id: ", i + 1)
    j = len(raw) if j < 0 else j + 1
    seg = raw[i:j]
    seg = re.sub(r"(\n    location: )\S+", lambda m: m.group(1) + loc_id, seg, count=1)
    entry = f"      - {{cp: {cp or 'unrecorded'}, location: {loc_id}" + (f", note: \"{note}\"" if note else "") + "}\n"
    seg = seg.rstrip("\n") + "\n" + entry if "    history:" in seg else seg.rstrip("\n") + "\n    history:\n" + entry
    path.write_text(raw[:i] + seg + raw[j:], encoding="utf-8")
    print(f"{body_id} -> {loc_id}; now edit the state roster 'Where' cell and run --write, then --check")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--where", action="store_true")
    ap.add_argument("--lookup")
    ap.add_argument("--move", nargs=2, metavar=("BODY", "LOC"))
    ap.add_argument("--cp")
    ap.add_argument("--note")
    a = ap.parse_args()
    if yaml is None:
        print("PyYAML is not installed; scene registry check skipped (pip install pyyaml)")
        return 0
    if a.write:
        write()
    if a.move:
        move(*a.move, a.cp, a.note)
    if a.lookup:
        reg = Registry()
        for label, ids, table in (("location", reg.resolve_loc(a.lookup), reg.locs), ("character", reg.resolve_char(a.lookup), reg.chars)):
            for i in ids:
                print(f"{label}: {i} — {table[i]['name']}" + (f" ({reg.loc_path(i)})" if label == "location" else ""))
    if a.where:
        reg = Registry()
        for b in reg.bodies.values():
            print(f"{b['label']:<28} {b['mode']:<11} {b['location']:<34} {reg.loc_path(b['location'])}")
    if a.check:
        errs = check()
        for m in errs:
            print("ERROR:", m)
        print(f"scene registry check: {len(errs)} error(s)")
        return 1 if errs else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
