#!/usr/bin/env python3
"""Read-only structural validator for the Pathweave canon repository.

Checks machine routing, resumability, branch isolation, currentization metadata,
automation safety, fast-reference invariants, and indexed transcript-source
integrity. Structural/canon-routing regressions are errors.
"""

from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERRORS: list[str] = []
WARNINGS: list[str] = []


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


def require_exists(path: str) -> Path:
    p = ROOT / path
    if not p.exists():
        error(f"missing registered path: {path}")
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
        else:
            value_match = re.search(r":\s*((?:canons|transcripts)/\S+)\s*$", raw)
            if value_match:
                global_paths.append(value_match.group(1))

    return primary, branches, global_paths


def extract_state_ids(text: str, canon: str) -> tuple[str | None, str | None]:
    # 00b §11 pins "**Current checkpoint:**" / "**Last complete safe-canon sync:**";
    # the older "Last checkpoint ID:" / "Last ... sync ID:" wording is still accepted.
    checkpoint = extract(
        r"(?:Last checkpoint ID|Current checkpoint):[ \t*`]*([A-Z0-9-]+)",
        text,
        f"{canon} current-state checkpoint ID",
    )
    sync_match = re.search(
        r"(?:Last (?:fully merged safe-canon sync|successful safe-canon sync|canon sync) ID|Last complete safe-canon sync):[ \t*`]*([A-Z0-9-]+)",
        text,
        flags=re.MULTILINE,
    )
    if not sync_match:
        error(f"could not parse {canon} current-state sync ID")
        sync = None
    else:
        sync = sync_match.group(1)
    return checkpoint, sync


# Core control plane ---------------------------------------------------------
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
    for filename in ("00_CURRENT_STATE.md", "11_LIVE_SESSION_LEDGER.md", "07_Rules_and_System_Mechanics.md"):
        require_file(f"{canon_path}/{filename}")

    state_text = read(f"{canon_path}/00_CURRENT_STATE.md")
    ledger_text = read(f"{canon_path}/11_LIVE_SESSION_LEDGER.md")
    expected_guard = f"{canon} persistent canon only"
    if expected_guard not in state_text[:700]:
        error(f"{canon_path}/00_CURRENT_STATE.md lacks current {canon} branch guard")
    if expected_guard not in ledger_text[:900]:
        error(f"{canon_path}/11_LIVE_SESSION_LEDGER.md lacks current {canon} branch guard")

    checkpoint, sync = extract_state_ids(state_text, canon)
    if checkpoint and checkpoint not in ledger_text:
        error(f"{canon} current-state checkpoint {checkpoint} is not represented in its live ledger")
    if sync and sync not in ledger_text:
        error(f"{canon} current-state sync {sync} is not represented in its live ledger")

    for registered_path in data.get("paths", []):
        require_exists(str(registered_path))

for registered_path in global_paths:
    require_exists(registered_path)

# Live control docs ----------------------------------------------------------
readme = read("control/00_README_INDEX.md")
manual = read("control/00b_Project_Instructions_and_Session_Rules.md")
commands = read("control/00c_Command_Reference.md")
legacy_router = read("control/00_CANON_BRANCHES.md")
override = read("control/00e_GitHub_Runtime_Override.md")

for marker in ("Sole story-canon router: `control/branch_registry.yaml`", "GROUNDING_SHA"):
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

# Automation safety ----------------------------------------------------------
active_workflows = sorted(p.name for p in (ROOT / ".github/workflows").glob("*.yml"))
# The permanent, tested transcript importer is the only allowed automation beside the validator.
if active_workflows != ["import_transcripts.yml", "validate_pathweave.yml"]:
    error(f"active workflow surface must be validator + transcript importer only; found {active_workflows}")

active_scripts = sorted(p.name for p in (ROOT / ".github/scripts").glob("*.py"))
if active_scripts != ["validate_pathweave.py"]:
    error(f"active GitHub script surface must be validator-only; found {active_scripts}")

active_triggers = sorted(p.name for p in (ROOT / ".github").glob("*trigger*.txt"))
if active_triggers:
    error(f"legacy active trigger files must remain retired; found {active_triggers}")

for forbidden_path in (
    ".github/scripts/phase0_runtime_normalization.py",
    ".github/scripts/phase0_kick.py",
    ".github/workflows/phase0_runtime_normalization.yml",
    ".github/phase0_runtime_normalization_trigger.txt",
    ".github/maintenance/phase1b_normalize.py",
    ".github/maintenance/phase1b-trigger.txt",
    ".github/workflows/phase1b_authority_normalization.yml",
    ".github/maintenance/phase3_retire_oneoff.py",
):
    if (ROOT / forbidden_path).exists():
        error(f"temporary maintenance runner leaked into live tree: {forbidden_path}")

archive_root = ROOT / ".github/archive/one_off_maintenance/2026-10-11"
require_dir(".github/archive/one_off_maintenance/2026-10-11")
require_file(".github/archive/one_off_maintenance/2026-10-11/README.md")
retired_workflows = [
    "ascendant_checkpoint_cp013.yml",
    "ascendant_sync_20261011.yml",
    "ascendant_sync_20261011_v2.yml",
    "ascendant_sync_cp013.yml",
    "ascendant_sync_cp013_v2.yml",
]
retired_scripts = [
    "ascendant_checkpoint_cp013.py",
    "ascendant_sync_20261011.py",
    "ascendant_sync_20261011_v2.py",
    "ascendant_sync_cp013.py",
    "ascendant_sync_cp013_v2.py",
]
retired_triggers = [
    "checkpoint_trigger_cp013.txt",
    "sync_trigger_20261011.txt",
    "sync_trigger_20261011_v2.txt",
    "sync_trigger_cp013.txt",
    "sync_trigger_cp013_v2.txt",
]
for name in retired_workflows:
    require_file(f".github/archive/one_off_maintenance/2026-10-11/workflows/{name}")
for name in retired_scripts:
    require_file(f".github/archive/one_off_maintenance/2026-10-11/scripts/{name}")
for name in retired_triggers:
    require_file(f".github/archive/one_off_maintenance/2026-10-11/triggers/{name}")

# ASCENDANT authority/currentization invariants ------------------------------
if "ASCENDANT" in branches:
    asc_state = read("canons/ASCENDANT/00_CURRENT_STATE.md")
    _, asc_sync = extract_state_ids(asc_state, "ASCENDANT")

    authority_files = [
        "01_Character_Bible.md", "02_Phill_Stat_Sheet.md", "02b_Mira_Stat_Sheet.md",
        "03_Relationship_Map.md", "04_Timeline.md", "05_Open_Threads_and_Unfinished_Business.md",
        "06_Resolved_Threads.md", "07_Rules_and_System_Mechanics.md", "07b_Mechanics_Reference.md",
        "08_Retcons_and_Corrections.md",
        "09_Open_Questions.md", "10_World_Glossary.md",
    ]
    for filename in authority_files:
        path = f"canons/ASCENDANT/{filename}"
        text = read(path)
        head = text[:800]
        if "ASCENDANT persistent canon only" not in head:
            error(f"{path} lacks current ASCENDANT branch guard")
        if "ALT persistent canon only" in head or "update MAIN" in head:
            error(f"{path} reintroduced legacy ALT/MAIN branch-guard wording")
        if filename in {"02_Phill_Stat_Sheet.md", "02b_Mira_Stat_Sheet.md"} and asc_sync:
            if asc_sync not in text[:5000]:
                error(f"{path} top currentization metadata does not mention latest safe sync {asc_sync}")

    # Fast-reference routing/index invariants from Phase-1A/Phase-3.
    skill_index = read("canons/ASCENDANT/skill_sheets/00_SKILL_SHEETS_INDEX.md")
    char_index = read("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md")
    vex_index = read("canons/ASCENDANT/vex_inc/00_VEX_INC_INDEX.md")

    if "BRANCH GUARD:** ASCENDANT persistent canon only" not in skill_index:
        error("ASCENDANT skill-sheet index lacks ASCENDANT branch guard")
    if "canons/ALT/" in skill_index:
        error("ASCENDANT skill-sheet index still routes mechanics through obsolete canons/ALT paths")
    for expected in ("canons/ASCENDANT/02_Phill_Stat_Sheet.md", "canons/ASCENDANT/02b_Mira_Stat_Sheet.md"):
        if expected not in skill_index:
            error(f"ASCENDANT skill-sheet index missing authority path {expected}")
    if "BRANCH GUARD: ASCENDANT persistent canon only" not in char_index[:300]:
        error("ASCENDANT character-sheet index lacks ASCENDANT branch guard")
    if "BRANCH GUARD:** ASCENDANT persistent canon only" not in vex_index[:400]:
        error("ASCENDANT Vex Inc index lacks ASCENDANT branch guard")

    mirror_dirs = [
        ROOT / "canons/ASCENDANT/character_sheets",
        ROOT / "canons/ASCENDANT/skill_sheets",
        ROOT / "canons/ASCENDANT/vex_inc",
        ROOT / "canons/ASCENDANT/reference",
    ]
    for directory in mirror_dirs:
        for md in directory.rglob("*.md"):
            text = md.read_text(encoding="utf-8")
            head = text[:1200]
            if "BRANCH GUARD" not in head:
                continue
            relative = md.relative_to(ROOT).as_posix()
            if "ALT persistent canon only" in head or "ALT only" in head or "update MAIN" in head:
                error(f"{relative} reintroduced legacy ALT/MAIN branch-guard wording")
            if "ASCENDANT persistent canon only" not in head:
                error(f"{relative} has a branch guard that does not identify current ASCENDANT canon")

# Live legacy-label/routing hygiene -----------------------------------------
asc_rules = read("canons/ASCENDANT/07_Rules_and_System_Mechanics.md")
asc_rules_head = asc_rules[:8000]
for forbidden in (
    r"\#\# ALT narrative-camera controls",
    "persistent ALT operating rule",
    "does not switch ALT into first-person prose",
    "grounded from ALT canon or the active conversation",
    "A fresh ALT chat defaults",
    r"inside ALT \`/noncanon\`",
):
    if forbidden in asc_rules_head:
        error(f"ASCENDANT rules reintroduced current-layer legacy ALT wording: {forbidden!r}")
for required in (
    "## ASCENDANT narrative-camera controls — `/pov`",
    "persistent ASCENDANT operating rule",
    "legacy-ALT source export",
):
    if required not in asc_rules_head:
        error(f"ASCENDANT rules missing normalized POV marker {required!r}")

for forbidden in (
    "live Google Drive versions",
    "read-only Drive refresh",
):
    if forbidden in asc_rules:
        error(f"ASCENDANT rules reintroduced stale live backend wording: {forbidden!r}")
for required in (
    "GROUNDING_SHA",
    "main:control/00_README_INDEX.md",
    "read-only GitHub refresh",
):
    if required not in asc_rules:
        error(f"ASCENDANT rules missing current GitHub runtime marker {required!r}")

vex_source_map = read("canons/ASCENDANT/vex_inc/09_SOURCE_MAP.md")
for forbidden in (
    "canons/ALT/00_CURRENT_STATE.md",
    "current ALT scene boundary",
    "The ALT deviation-safeguard record",
):
    if forbidden in vex_source_map:
        error(f"ASCENDANT Vex source map reintroduced stale live label/route {forbidden!r}")
if "canons/ASCENDANT/00_CURRENT_STATE.md" not in vex_source_map:
    error("ASCENDANT Vex source map does not route current-state authority to canons/ASCENDANT")

root_hist_index = read("canons/ROOT/transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md")
for forbidden in (
    "# MAIN Historical Source-Transcript Supplement",
    "canons/MAIN/12_TRANSCRIPT_INDEX.md",
    "canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/",
    "MAIN and ALT both use this single common-ancestry source.",
):
    if forbidden in root_hist_index:
        error(f"ROOT historical-source index reintroduced stale current routing/label {forbidden!r}")
for required in (
    "# ROOT Historical Source-Transcript Supplement",
    "canons/ROOT/12_TRANSCRIPT_INDEX.md",
    "canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/",
):
    if required not in root_hist_index:
        error(f"ROOT historical-source index missing normalized route {required!r}")

mira_recovery = read("reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md")
for forbidden in (
    "canons/MAIN/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md",
    "canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/",
    "MAIN and ALT both use this single common-ancestry source.",
):
    if forbidden in mira_recovery:
        error(f"Mira source-recovery receipt reintroduced stale repository route/label {forbidden!r}")
for required in (
    "canons/ROOT/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md",
    "canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/",
):
    if required not in mira_recovery:
        error(f"Mira source-recovery receipt missing normalized ROOT route {required!r}")

# Indexed transcript-source integrity ---------------------------------------
# The 2026-10-12 Comedic Dialogue source is now stored as one exact clean file.
transcript_index = read("canons/ASCENDANT/12_TRANSCRIPT_INDEX.md")
source_dir = ROOT / "canons/ASCENDANT/transcript_archive/source_imports/2026-10-12"
clean_rel = "canons/ASCENDANT/transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_Clean_Transcript.md"
manifest_rel = "canons/ASCENDANT/transcript_archive/source_imports/2026-10-12/README_COMEDIC_DIALOGUE_SCENE_TRANSCRIPT_SOURCE.md"
clean_path = require_file(clean_rel)
manifest_text = read(manifest_rel)

if "Comedic_Dialogue_Scene_Clean_Transcript.md" not in transcript_index:
    error("ASCENDANT transcript index does not route to the complete 2026-10-12 Comedic Dialogue source")
if "README_COMEDIC_DIALOGUE_SCENE_TRANSCRIPT_SOURCE.md" not in transcript_index:
    error("ASCENDANT transcript index does not route to the 2026-10-12 Comedic Dialogue integrity manifest")
if "Storage:** one file; no split was necessary." not in manifest_text:
    error("2026-10-12 Comedic Dialogue manifest no longer identifies the one-file complete source")

sha_match = re.search(
    r"Comedic_Dialogue_Scene_Clean_Transcript\.md.*?`([0-9a-f]{64})`",
    manifest_text,
    flags=re.DOTALL,
)
if not sha_match:
    error("could not parse SHA-256 for complete 2026-10-12 Comedic Dialogue source")
elif clean_path.is_file():
    actual_sha = hashlib.sha256(clean_path.read_bytes()).hexdigest()
    if actual_sha != sha_match.group(1):
        error(
            "2026-10-12 Comedic Dialogue clean transcript SHA-256 mismatch: "
            f"expected {sha_match.group(1)}, got {actual_sha}"
        )

# A legacy split-package attempt may remain as historical intermediate evidence.
# It is not treated as an incomplete live source once the exact one-file source
# above is present, indexed, and integrity-verified.

# Experimental preview-only sharding safety gate ------------------------------
# This is *not* a runtime authority router. It fails closed if a development
# preview is present but no longer reconstructs its original Git source.
preview_manifest = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/"
    "glossary_preview/manifest.json"
)
if preview_manifest.is_file():
    preview_script = ROOT / "control/tools/preview_shard_routes.py"
    if not preview_script.is_file():
        error("canon shard preview manifest exists but its verifier is missing")
    else:
        try:
            preview_spec = importlib.util.spec_from_file_location(
                "preview_shard_routes", preview_script
            )
            if preview_spec is None or preview_spec.loader is None:
                raise ValueError("cannot import preview verifier")
            preview_checker = importlib.util.module_from_spec(preview_spec)
            preview_spec.loader.exec_module(preview_checker)
            receipt = preview_checker.validate_preview(ROOT)
            print(
                f"ASCENDANT preview shard integrity: {receipt['part_count']} exact fragments, "
                f"{receipt['heading_routes']} section routes; preview only"
            )
        except Exception as exc:
            error(f"ASCENDANT preview sharding validation failed: {exc}")

# Lossless Character Bible / Relationship Map preview gate --------------------
# These are strictly preview-only and cannot replace numbered canon authority.
domain_preview_root = ROOT / "control/migrations/2026-11-10-canon-sharding"
preview_domains = ("character_bible", "relationship_map")
if any((domain_preview_root / f"{domain}_preview/manifest.json").is_file()
       for domain in preview_domains):
    verifier_script = ROOT / "control/tools/validate_canon_shard_previews.py"
    if not verifier_script.is_file():
        error("canon domain previews present but generic verifier missing")
    else:
        try:
            verifier_spec = importlib.util.spec_from_file_location(
                "validate_canon_shard_previews", verifier_script
            )
            if verifier_spec is None or verifier_spec.loader is None:
                raise ValueError("cannot import canon preview verifier")
            domain_validator = importlib.util.module_from_spec(verifier_spec)
            verifier_spec.loader.exec_module(domain_validator)
            for preview_domain in preview_domains:
                result = domain_validator.validate_domain(ROOT, preview_domain)
                print(
                    f"ASCENDANT {preview_domain} preview: {result['parts']} lossless fragments, "
                    f"{result['heading_routes']} exact source sections; non-authoritative"
                )
        except Exception as exc:
            error(f"ASCENDANT domain preview validation failed: {exc}")

# Subject/pair route preview integrity -----------------------------------------
# Read-only candidate index, not a canon source or a character-knowledge grant.
subject_catalog = ROOT / "control/migrations/2026-11-10-canon-sharding/subject_routes/catalog.json"
if subject_catalog.is_file():
    subject_tool = ROOT / "control/tools/validate_subject_route_previews.py"
    if not subject_tool.is_file():
        error("subject route preview exists without its integrity validator")
    else:
        try:
            subject_spec = importlib.util.spec_from_file_location(
                "validate_subject_route_previews", subject_tool
            )
            if subject_spec is None or subject_spec.loader is None:
                raise ValueError("cannot import subject route validator")
            # The validator imports the neighboring preview shard checker.
            if str(subject_tool.parent) not in sys.path:
                sys.path.insert(0, str(subject_tool.parent))
            subject_mod = importlib.util.module_from_spec(subject_spec)
            subject_spec.loader.exec_module(subject_mod)
            subject_receipt = subject_mod.validate_subject_routes(ROOT)
            print("ASCENDANT subject route preview: "
                  f"{len(subject_receipt['domains'])} indexed source domains; preview only")
        except Exception as exc:
            error(f"ASCENDANT subject-route preview validation failed: {exc}")

# Candidate canon ownership map -----------------------------------------------
# Every section has an exact source route; no proposed destination is active.
candidate_ownership = ROOT / "control/migrations/2026-11-10-canon-sharding/normalization/ownership.json"
if candidate_ownership.is_file():
    ownership_verifier = ROOT / "control/tools/validate_authority_ownership_preview.py"
    if not ownership_verifier.is_file():
        error("canon ownership preview exists without verifier")
    else:
        try:
            ownership_spec = importlib.util.spec_from_file_location(
                "validate_authority_ownership_preview", ownership_verifier
            )
            if ownership_spec is None or ownership_spec.loader is None:
                raise ValueError("cannot import canon ownership verifier")
            if str(ownership_verifier.parent) not in sys.path:
                sys.path.insert(0, str(ownership_verifier.parent))
            ownership_module = importlib.util.module_from_spec(ownership_spec)
            ownership_spec.loader.exec_module(ownership_module)
            result = ownership_module.validate_ownership(ROOT)
            print("ASCENDANT candidate ownership: "
                  f"{sum(d['source_sections'] for d in result['domains'])} sections checked, "
                  "no authority cutover")
        except Exception as exc:
            error(f"ASCENDANT candidate ownership verification failed: {exc}")

# High-priority Umbra portrayal/relationship reconciliation pilot -------------
# Explicitly non-authoritative; verify quotes, pinned Git blob IDs and no activation.
reconciliation_claims = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/"
    "normalization/pilots/umbra/claims.json"
)
if reconciliation_claims.is_file():
    reconciliation_script = ROOT / "control/tools/validate_reconciliation_pilot.py"
    if not reconciliation_script.is_file():
        error("Umbra reconciliation draft exists without validator")
    else:
        try:
            reconciliation_spec = importlib.util.spec_from_file_location(
                "validate_reconciliation_pilot", reconciliation_script
            )
            if reconciliation_spec is None or reconciliation_spec.loader is None:
                raise ValueError("cannot load reconciliation validator")
            reconciliation_mod = importlib.util.module_from_spec(reconciliation_spec)
            reconciliation_spec.loader.exec_module(reconciliation_mod)
            pilot_receipt = reconciliation_mod.validate(ROOT)
            print(
                "ASCENDANT Umbra reconciliation draft: "
                f"{pilot_receipt['claims']} source-crosschecked claims, "
                f"{pilot_receipt['source_anchors']} exact anchors; NOT CANON"
            )
        except Exception as exc:
            error(f"Umbra candidate reconciliation draft invalid: {exc}")

# Umbra historical fact-transition and unresolved-coverage integrity -----------
# Transition interpretations are provisional; every original source section
# remains queued for review and can never silently become active authority.
historical_review_file = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/"
    "normalization/pilots/umbra/HISTORY_TRANSITIONS.json"
)
if historical_review_file.is_file():
    historical_review_script = ROOT / "control/tools/validate_umbra_history_review.py"
    if not historical_review_script.is_file():
        error("Umbra history review exists without its integrity validator")
    else:
        try:
            review_spec = importlib.util.spec_from_file_location(
                "validate_umbra_history_review", historical_review_script
            )
            if review_spec is None or review_spec.loader is None:
                raise ValueError("cannot import Umbra history validator")
            if str(historical_review_script.parent) not in sys.path:
                sys.path.insert(0, str(historical_review_script.parent))
            review_mod = importlib.util.module_from_spec(review_spec)
            review_spec.loader.exec_module(review_mod)
            review_receipt = review_mod.validate_history(ROOT)
            print(
                "ASCENDANT Umbra history: "
                f"{review_receipt['fact_transitions']} fact transitions, "
                f"{review_receipt['source_sections_indexed']} source sections, "
                "all full-section reviews still pending"
            )
        except Exception as exc:
            error(f"Umbra historical reconciliation validation failed: {exc}")

# Umbra paragraph excerpt-source integrity gate --------------------------------
# Exact source fragments and skipped-paragraph locators only; NOT active canon.
umbra_passage_root = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/umbra_passages"
)
if umbra_passage_root.is_dir():
    passage_domains = ("character_bible", "relationship_map")
    present = [
        (umbra_passage_root / domain / "manifest.json").is_file()
        for domain in passage_domains
    ]
    if not all(present):
        error("Umbra paragraph preview is incomplete (both domain manifests required)")
    else:
        passage_script = ROOT / "control/tools/validate_umbra_passages.py"
        if not passage_script.is_file():
            error("Umbra paragraph excerpts lack a validator")
        else:
            try:
                passage_spec = importlib.util.spec_from_file_location(
                    "validate_umbra_passages", passage_script
                )
                if passage_spec is None or passage_spec.loader is None:
                    raise ValueError("cannot load Umbra paragraph validator")
                if str(passage_script.parent) not in sys.path:
                    sys.path.insert(0, str(passage_script.parent))
                passage_mod = importlib.util.module_from_spec(passage_spec)
                passage_spec.loader.exec_module(passage_mod)
                passage_receipt = passage_mod.validate(ROOT)
                print(
                    "ASCENDANT Umbra paragraph preview: "
                    f"{sum(x['tracked_paragraphs'] for x in passage_receipt['reports'])} "
                    "original paragraphs accounted for; preview only"
                )
            except Exception as exc:
                error(f"Umbra paragraph excerpt validation failed: {exc}")

# Umbra follow-up historical review candidate scope ---------------------------
# Validate 61-section queue, exact quotes and mandatory non-activation.
umbra_followup = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/"
    "normalization/pilots/umbra/FOLLOWUP_REVIEW.json"
)
if umbra_followup.is_file():
    followup_checker = ROOT / "control/tools/validate_umbra_followup_review.py"
    if not followup_checker.is_file():
        error("Umbra historical follow-up exists without validator")
    else:
        try:
            followup_spec = importlib.util.spec_from_file_location(
                "validate_umbra_followup_review", followup_checker
            )
            if followup_spec is None or followup_spec.loader is None:
                raise ValueError("could not load follow-up validator")
            if str(followup_checker.parent) not in sys.path:
                sys.path.insert(0, str(followup_checker.parent))
            followup_module = importlib.util.module_from_spec(followup_spec)
            followup_spec.loader.exec_module(followup_module)
            receipt = followup_module.validate(ROOT)
            print(
                "ASCENDANT Umbra follow-up: "
                f"{receipt['new_claim_level_cases']} candidate reviews, "
                f"{receipt['still_without_targeted_review']} sections still untargeted; "
                "preview only"
            )
        except Exception as exc:
            error(f"Umbra historical follow-up validation failed: {exc}")

# First-pass Umbra source triage integrity (42 still-pending sections) ----------
umbra_triage_file = ROOT / (
    "control/migrations/2026-11-10-canon-sharding/"
    "normalization/pilots/umbra/REMAINING_SECTIONS_TRIAGE.json"
)
if umbra_triage_file.is_file():
    triage_tool = ROOT / "control/tools/validate_umbra_remaining_triage.py"
    if not triage_tool.is_file():
        error("Umbra first-pass source triage is missing its validator")
    else:
        try:
            triage_spec = importlib.util.spec_from_file_location(
                "validate_umbra_remaining_triage", triage_tool
            )
            if triage_spec is None or triage_spec.loader is None:
                raise ValueError("cannot import first-pass triage validator")
            if str(triage_tool.parent) not in sys.path:
                sys.path.insert(0, str(triage_tool.parent))
            triage_mod = importlib.util.module_from_spec(triage_spec)
            triage_spec.loader.exec_module(triage_mod)
            receipt = triage_mod.validate(ROOT)
            print(
                "ASCENDANT Umbra first pass: "
                f"{receipt['total_sections_with_at_least_one_scoped_finding']} sections "
                "with scoped evidence; no fully reconciled sections"
            )
        except Exception as exc:
            error(f"Umbra first-pass review validation failed: {exc}")

# Frozen mixed-section source-unit ownership preview; never active canon.
mixed_owner_manifest = ROOT / "control/migrations/2026-11-10-canon-sharding/normalization/owner_units/character_bible/manifest.json"
if mixed_owner_manifest.is_file():
    mixed_owner_tool = ROOT / "control/tools/validate_mixed_owner_units.py"
    if not mixed_owner_tool.is_file():
        error("mixed-section owner-unit indexes have no verifier")
    else:
        try:
            units_spec = importlib.util.spec_from_file_location(
                "validate_mixed_owner_units", mixed_owner_tool
            )
            if units_spec is None or units_spec.loader is None:
                raise ValueError("cannot load mixed-section unit validator")
            if str(mixed_owner_tool.parent) not in sys.path:
                sys.path.insert(0, str(mixed_owner_tool.parent))
            units_mod = importlib.util.module_from_spec(units_spec)
            units_spec.loader.exec_module(units_mod)
            units_receipt = units_mod.validate(ROOT)
            print(
                "ASCENDANT mixed-section preview: "
                f"{sum(x['source_units'] for x in units_receipt['reports'])} "
                "original source units, no active owners"
            )
        except Exception as exc:
            error(f"mixed-section owner-unit validation failed: {exc}")

# Pinned newer-main append-only delta overlay integrity (not active authority).
delta_root = ROOT / "control/migrations/2026-11-10-canon-sharding/main_delta_overlay"
if delta_root.is_dir():
    delta_manifest = delta_root / "manifest.json"
    delta_script = ROOT / "control/tools/validate_main_delta_overlay.py"
    if not delta_manifest.is_file() or not delta_script.is_file():
        error("newer-main delta overlay is missing manifest or verifier")
    else:
        try:
            delta_spec = importlib.util.spec_from_file_location(
                "validate_main_delta_overlay", delta_script
            )
            if delta_spec is None or delta_spec.loader is None:
                raise ValueError("cannot import newer-main delta verifier")
            delta_module = importlib.util.module_from_spec(delta_spec)
            delta_spec.loader.exec_module(delta_module)
            delta_receipt = delta_module.validate(ROOT)
            print(
                "ASCENDANT frozen-main bridge: "
                f"{delta_receipt['appended_total_codepoints']} appended source characters; "
                "cutover BLOCKED"
            )
        except Exception as exc:
            error(f"newer-main appendix bridge validation failed: {exc}")

# Startup budget -------------------------------------------------------------
# The core set startup_check.py emits must stay small enough for a fast,
# reliable [[start]]. Over budget means it is time to rotate the ledger/state.
STARTUP_BUDGET_BYTES = 150_000
checker_spec = importlib.util.spec_from_file_location("startup_check", ROOT / "control/tools/startup_check.py")
startup_check = importlib.util.module_from_spec(checker_spec)
checker_spec.loader.exec_module(startup_check)
for canon, data in branches.items():
    canon_path = data.get("path")
    if not isinstance(canon_path, str):
        continue
    core = startup_check.required_paths(canon, canon_path)
    size = sum((ROOT / path).stat().st_size for path in core if (ROOT / path).is_file())
    print(f"{canon} startup core set: {size:,} bytes (budget {STARTUP_BUDGET_BYTES:,})")
    if size > STARTUP_BUDGET_BYTES:
        error(
            f"{canon} startup core set is {size:,} bytes, over the {STARTUP_BUDGET_BYTES:,}-byte budget; "
            "rotate merged ledger entries / old current-state sections per 00b §12"
        )

# Active spool routing -------------------------------------------------------
for canon, data in branches.items():
    canon_path = data.get("path")
    if not isinstance(canon_path, str):
        continue
    block_match = re.search(rf"^  {re.escape(canon)}:\s*\n(.*?)(?=^  \S|^\S|\Z)", registry_text, flags=re.MULTILINE | re.DOTALL)
    active_match = re.search(r"^      active:\s*(\S+)\s*$", block_match.group(1), flags=re.MULTILINE) if block_match else None
    packages_path = ROOT / canon_path / "transcripts/packages.yaml"
    if not active_match or not packages_path.is_file():
        continue
    spool_match = re.search(r"^active_spool:\s*\n\s+id:\s*\S+\s*\n\s+path:\s*(\S+)\s*$", packages_path.read_text(encoding="utf-8"), flags=re.MULTILINE)
    if not spool_match or spool_match.group(1) != active_match.group(1):
        error(
            f"{canon_path}/transcripts/packages.yaml active_spool does not match registry active spool "
            f"{active_match.group(1)}"
        )

# Fixed-artifact checksums ---------------------------------------------------
for line in read("SHA256SUMS.txt").splitlines():
    if not line.strip():
        continue
    parts = line.split()
    if len(parts) != 3:
        error(f"malformed SHA256SUMS.txt line: {line!r}")
        continue
    expected_sha, expected_size, rel = parts
    target = ROOT / rel
    if not target.is_file():
        error(f"SHA256SUMS.txt lists missing file: {rel}")
        continue
    payload = target.read_bytes()
    if len(payload) != int(expected_size) or hashlib.sha256(payload).hexdigest() != expected_sha:
        error(f"SHA256SUMS.txt checksum mismatch: {rel}")

# Commit convention ----------------------------------------------------------
# control/00c_Command_Reference.md §12. Pull-request runs check out a synthetic merge
# commit, so only pushes (and local runs) are checked. A warning, never an error.
COMMIT_TITLE = re.compile(r"^(ASCENDANT|ROOT|repo) (checkpoint|sync|transcript|canon|reference|rules|tooling|migration)( [A-Z][A-Z0-9-]*)?: \S")
if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
    head_title = subprocess.run(["git", "log", "-1", "--format=%s"], cwd=ROOT, capture_output=True,
                                text=True, check=False).stdout.strip()
    if head_title and not COMMIT_TITLE.match(head_title):
        warn(f"HEAD commit title does not follow 00c §12 (<SCOPE> <type> [ID]: ...): {head_title!r}")

print(f"Pathweave validation complete: {len(ERRORS)} error(s), {len(WARNINGS)} warning(s).")
if ERRORS:
    for item in ERRORS:
        print(f"ERROR: {item}")
    sys.exit(1)
