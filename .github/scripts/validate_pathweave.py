#!/usr/bin/env python3
"""Read-only structural validator for the Pathweave canon repository.

This validator checks machine-routing, resumability and fast-reference invariants.
It deliberately warns (rather than fails) on migration work that is known to remain
open, such as legacy ALT/MAIN guards in large ASCENDANT authority files.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERRORS: list[str] = []
WARNINGS: list[str] = []


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def error(message: str) -> None:
    ERRORS.append(message)
    print(f"::error::{message}")


def warn(message: str) -> None:
    WARNINGS.append(message)
    print(f"::warning::{message}")


def require_file(path: str) -> Path:
    p = ROOT / path
    if not p.is_file():
        error(f"missing required file: {path}")
    return p


def require_dir(path: str) -> Path:
    p = ROOT / path
    if not p.is_dir():
        error(f"missing required directory: {path}")
    return p


def read(path: str) -> str:
    p = require_file(path)
    if not p.is_file():
        return ""
    return p.read_text(encoding="utf-8")


def extract(pattern: str, text: str, label: str) -> str | None:
    match = re.search(pattern, text, flags=re.MULTILINE)
    if not match:
        error(f"could not parse {label}")
        return None
    return match.group(1)


def parse_registry(text: str) -> tuple[str | None, dict[str, dict[str, object]], list[str]]:
    primary = extract(r"^primary:\s*([^\s#]+)", text, "registry primary")
    branches: dict[str, dict[str, object]] = {}
    global_paths: list[str] = []
    in_branches = False
    current: str | None = None

    for raw in text.splitlines():
        if raw == "branches:":
            in_branches = True
            current = None
            continue
        if in_branches and raw and not raw.startswith(" "):
            in_branches = False
            current = None
        if in_branches:
            branch_match = re.match(r"^  ([A-Z0-9_-]+):\s*$", raw)
            if branch_match:
                current = branch_match.group(1)
                branches[current] = {"path": None, "paths": []}
                continue
            if current:
                path_match = re.match(r"^    path:\s*(\S+)\s*$", raw)
                if path_match:
                    branches[current]["path"] = path_match.group(1)
                value_match = re.search(r":\s*((?:canons|transcripts)/\S+)\s*$", raw)
                if value_match:
                    branches[current]["paths"].append(value_match.group(1))
                list_match = re.match(r"^\s*-\s*((?:canons|transcripts)/\S+)\s*$", raw)
                if list_match:
                    branches[current]["paths"].append(list_match.group(1))
        elif not in_branches:
            value_match = re.search(r":\s*((?:canons|transcripts)/\S+)\s*$", raw)
            if value_match:
                global_paths.append(value_match.group(1))

    return primary, branches, global_paths


def extract_state_ids(text: str, canon: str) -> tuple[str | None, str | None]:
    checkpoint = extract(
        r"Last checkpoint ID:\s*(?:\*\*)?`?([A-Z0-9-]+)`?(?:\*\*)?",
        text,
        f"{canon} current-state checkpoint ID",
    )
    sync_match = re.search(
        r"Last (?:fully merged safe-canon sync|successful safe-canon sync|canon sync) ID:\s*(?:\*\*)?`?([A-Z0-9-]+)`?(?:\*\*)?",
        text,
        flags=re.MULTILINE,
    )
    if not sync_match:
        error(f"could not parse {canon} current-state sync ID")
        sync = None
    else:
        sync = sync_match.group(1)
    return checkpoint, sync


# ---------------------------------------------------------------------------
# Core control plane
# ---------------------------------------------------------------------------
registry_text = read("control/branch_registry.yaml")
primary, branches, global_paths = parse_registry(registry_text)

if "repository: knownexus/Pathweave" not in registry_text:
    error("branch_registry.yaml repository is not knownexus/Pathweave")
if "canonical_ref: main" not in registry_text:
    error("branch_registry.yaml canonical_ref is not main")
if not branches:
    error("branch_registry.yaml contains no parsed story canons")
if primary and primary not in branches:
    error(f"registry primary {primary!r} is not a registered story canon")

for canon, data in branches.items():
    canon_path = data.get("path")
    if not isinstance(canon_path, str) or not canon_path:
        error(f"registry canon {canon} has no path")
        continue
    require_dir(canon_path)
    for filename in (
        "00_CURRENT_STATE.md",
        "11_LIVE_SESSION_LEDGER.md",
        "07_Rules_and_System_Mechanics.md",
    ):
        require_file(f"{canon_path}/{filename}")

    state_text = read(f"{canon_path}/00_CURRENT_STATE.md")
    ledger_text = read(f"{canon_path}/11_LIVE_SESSION_LEDGER.md")
    expected_guard = f"{canon} persistent canon only"
    if expected_guard not in state_text[:600]:
        error(f"{canon_path}/00_CURRENT_STATE.md lacks current {canon} branch guard")
    if expected_guard not in ledger_text[:900]:
        error(f"{canon_path}/11_LIVE_SESSION_LEDGER.md lacks current {canon} branch guard")

    checkpoint, sync = extract_state_ids(state_text, canon)
    if checkpoint and checkpoint not in ledger_text:
        error(f"{canon} current-state checkpoint {checkpoint} is not represented in its live ledger")
    if sync and sync not in ledger_text:
        error(f"{canon} current-state sync {sync} is not represented in its live ledger")

    for registered_path in data.get("paths", []):
        require_file(str(registered_path))

for registered_path in global_paths:
    require_file(registered_path)

# ---------------------------------------------------------------------------
# Live control docs must agree with Phase-0 routing.
# ---------------------------------------------------------------------------
readme = read("control/00_README_INDEX.md")
manual = read("control/00b_Project_Instructions_and_Session_Rules.md")
commands = read("control/00c_Command_Reference.md")
legacy_router = read("control/00_CANON_BRANCHES.md")
override = read("control/00e_GitHub_Runtime_Override.md")

for marker in (
    "Sole story-canon router: `control/branch_registry.yaml`",
    "GROUNDING_SHA",
):
    if marker not in readme:
        error(f"control/00_README_INDEX.md missing runtime marker: {marker}")
for marker in ("GROUNDING_SHA", "WRITE_BASE_SHA", "control/branch_registry.yaml"):
    if marker not in manual:
        error(f"control/00b_Project_Instructions_and_Session_Rules.md missing runtime marker: {marker}")
if "DEPRECATED ROUTER" not in legacy_router or "branch_registry.yaml" not in legacy_router:
    error("control/00_CANON_BRANCHES.md is no longer a clear deprecated-router compatibility note")
if "RETIRED AS AN OVERRIDE" not in override:
    error("control/00e_GitHub_Runtime_Override.md is no longer marked retired")
if "Never route from `00_CANON_BRANCHES.md`" not in commands:
    error("command reference no longer warns against the deprecated router")

for path, text in {
    "control/00_README_INDEX.md": readme,
    "control/00b_Project_Instructions_and_Session_Rules.md": manual,
    "control/00c_Command_Reference.md": commands,
    "control/00_CANON_BRANCHES.md": legacy_router,
    "control/00e_GitHub_Runtime_Override.md": override,
}.items():
    for forbidden in ("canon_branches/ALT", "canon_branches/MAIN"):
        if forbidden in text:
            error(f"{path} reintroduces obsolete live routing token {forbidden!r}")

# Temporary Phase-0 machinery must never come back into the live tree.
for forbidden_path in (
    ".github/scripts/phase0_runtime_normalization.py",
    ".github/scripts/phase0_kick.py",
    ".github/workflows/phase0_runtime_normalization.yml",
    ".github/phase0_runtime_normalization_trigger.txt",
):
    if (ROOT / forbidden_path).exists():
        error(f"temporary Phase-0 runner leaked into live tree: {forbidden_path}")

# ---------------------------------------------------------------------------
# ASCENDANT fast-reference invariants normalized in Phase-1A.
# ---------------------------------------------------------------------------
if "ASCENDANT" in branches:
    skill_index = read("canons/ASCENDANT/skill_sheets/00_SKILL_SHEETS_INDEX.md")
    char_index = read("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md")
    vex_index = read("canons/ASCENDANT/vex_inc/00_VEX_INC_INDEX.md")

    if "BRANCH GUARD:** ASCENDANT persistent canon only" not in skill_index:
        error("ASCENDANT skill-sheet index lacks ASCENDANT branch guard")
    if "canons/ALT/" in skill_index:
        error("ASCENDANT skill-sheet index still routes mechanics through obsolete canons/ALT paths")
    for expected in (
        "canons/ASCENDANT/02_Phill_Stat_Sheet.md",
        "canons/ASCENDANT/02b_Mira_Stat_Sheet.md",
    ):
        if expected not in skill_index:
            error(f"ASCENDANT skill-sheet index missing authority path {expected}")
    if "BRANCH GUARD: ASCENDANT persistent canon only" not in char_index[:300]:
        error("ASCENDANT character-sheet index lacks ASCENDANT branch guard")
    if "BRANCH GUARD:** ASCENDANT persistent canon only" not in vex_index[:400]:
        error("ASCENDANT Vex Inc index lacks ASCENDANT branch guard")

    # Known migration remainder: warn until the large files are normalized losslessly.
    authority_files = [
        "01_Character_Bible.md",
        "02_Phill_Stat_Sheet.md",
        "02b_Mira_Stat_Sheet.md",
        "03_Relationship_Map.md",
        "04_Timeline.md",
        "05_Open_Threads_and_Unfinished_Business.md",
        "06_Resolved_Threads.md",
        "07_Rules_and_System_Mechanics.md",
        "08_Retcons_and_Corrections.md",
        "09_Open_Questions.md",
        "10_World_Glossary.md",
    ]
    asc_state = read("canons/ASCENDANT/00_CURRENT_STATE.md")
    _, asc_sync = extract_state_ids(asc_state, "ASCENDANT")
    for filename in authority_files:
        path = f"canons/ASCENDANT/{filename}"
        text = read(path)
        if "ALT persistent canon only" in text[:700] or "update MAIN" in text[:700]:
            warn(f"legacy branch-label guard remains in {path}; Phase-1B normalization still required")
        if filename in {"02_Phill_Stat_Sheet.md", "02b_Mira_Stat_Sheet.md"} and asc_sync:
            if asc_sync not in text[:5000]:
                warn(f"{path} top currentization metadata does not mention latest safe sync {asc_sync}")

# ---------------------------------------------------------------------------
# Source-import completeness is provenance health, not a blocker for unrelated PRs.
# ---------------------------------------------------------------------------
import_dir = ROOT / "canons/ASCENDANT/transcript_archive/source_imports/2026-10-12"
manifest = import_dir / "README_COMEDIC_DIALOGUE_TRANSCRIPT_SOURCE.md"
if manifest.is_file():
    manifest_text = manifest.read_text(encoding="utf-8")
    expected_match = re.search(r"preserved as\s+(\d+)\s+ordered XZ\+Base64 payload parts", manifest_text)
    if expected_match:
        expected = int(expected_match.group(1))
        actual = len(list(import_dir.glob("Comedic_Dialogue_Scene_2026-10-12_deduplicated.md.xz.b64.part*")))
        if actual != expected:
            warn(f"2026-10-12 ASCENDANT transcript source import is incomplete: {actual}/{expected} payload parts present")

print(f"Pathweave validation complete: {len(ERRORS)} error(s), {len(WARNINGS)} warning(s).")
if ERRORS:
    for item in ERRORS:
        print(f"ERROR: {item}")
    sys.exit(1)
