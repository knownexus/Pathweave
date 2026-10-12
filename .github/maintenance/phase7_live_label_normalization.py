from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[2]
EXPECTED_BRANCH = "maintenance/phase7-live-label-normalization-20261012"
if os.environ.get("GITHUB_REF_NAME") != EXPECTED_BRANCH:
    raise SystemExit(f"refusing to run outside {EXPECTED_BRANCH}")


def load(rel):
    path = ROOT / rel
    return path, path.read_text(encoding="utf-8")


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {count}: {old!r}")
    return text.replace(old, new, 1)


def write(path, text):
    path.write_text(text, encoding="utf-8")

# 1) ASCENDANT live POV operating block: current canon labels only.
path, text = load("canons/ASCENDANT/07_Rules_and_System_Mechanics.md")
for old, new, label in [
    (r"\#\# ALT narrative-camera controls — \`/pov\`", r"\#\# ASCENDANT narrative-camera controls — \`/pov\`", "POV heading"),
    (r"\*\*Status:\*\* persistent ALT operating rule, incorporated from the order-verified ALT source export.", r"\*\*Status:\*\* persistent ASCENDANT operating rule, incorporated from the order-verified legacy-ALT source export.", "POV status"),
    ("does not switch ALT into first-person prose", "does not switch ASCENDANT into first-person prose", "POV safeguard 1"),
    ("grounded from ALT canon or the active conversation", "grounded from ASCENDANT canon or the active conversation", "POV safeguard 6"),
    ("A fresh ALT chat defaults", "A fresh ASCENDANT chat defaults", "POV safeguard 7"),
    (r"inside ALT \`/noncanon\`", r"inside ASCENDANT \`/noncanon\`", "POV safeguard 8"),
]:
    text = replace_once(text, old, new, label)
write(path, text)

# 2) Vex Inc source map: current routing/current-layer language only.
path, text = load("canons/ASCENDANT/vex_inc/09_SOURCE_MAP.md")
for old, new, label in [
    ("The package ends exactly at the current ALT scene boundary:", "The package ends exactly at the legacy-ALT CP011 scene boundary:", "Vex source boundary"),
    ("`canons/ALT/00_CURRENT_STATE.md` is the live save-state.", "`canons/ASCENDANT/00_CURRENT_STATE.md` is the live save-state.", "Vex current-state route"),
    ("The ALT deviation-safeguard record", "The ASCENDANT deviation-safeguard record", "Vex safeguard label"),
]:
    text = replace_once(text, old, new, label)
write(path, text)

# 3) ROOT historical-source index: current repository routing while retaining legacy provenance note.
path, text = load("canons/ROOT/transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md")
text = replace_once(
    text,
    "# MAIN Historical Source-Transcript Supplement\n\n",
    "# ROOT Historical Source-Transcript Supplement\n\n**Legacy naming note:** ROOT was named `MAIN` before the canon rename. Historical source labels and IDs may retain `MAIN`/`ALT` where they describe original evidence.\n\n",
    "ROOT historical-source heading",
)
if "canons/MAIN/" not in text:
    raise SystemExit("ROOT historical-source index: expected obsolete canons/MAIN routing paths")
text = text.replace("canons/MAIN/", "canons/ROOT/")
text = replace_once(
    text,
    "MAIN and ALT both use this single common-ancestry source.",
    "ROOT and ASCENDANT (legacy `MAIN`/`ALT`) both use this single common-ancestry source.",
    "ROOT common-ancestry label",
)
write(path, text)

# 4) Mira source-recovery receipt: current repository paths only; preserve legacy names as provenance.
path, text = load("reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md")
if "canons/MAIN/" not in text:
    raise SystemExit("Mira recovery receipt: expected obsolete canons/MAIN routing paths")
text = text.replace("canons/MAIN/", "canons/ROOT/")
text = replace_once(
    text,
    "MAIN and ALT both use this single common-ancestry source.",
    "ROOT and ASCENDANT (legacy `MAIN`/`ALT`) both use this single common-ancestry source.",
    "Mira recovery common-ancestry label",
)
write(path, text)

# 5) Validator: hard-fail these exact live-routing regressions in the future.
path, text = load(".github/scripts/validate_pathweave.py")
anchor = "# Indexed transcript-source integrity ---------------------------------------\n"
if text.count(anchor) != 1:
    raise SystemExit("validator insertion anchor missing or ambiguous")
block = r'''# Live legacy-label/routing hygiene -----------------------------------------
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
    r"\#\# ASCENDANT narrative-camera controls — \`/pov\`",
    "persistent ASCENDANT operating rule",
    "legacy-ALT source export",
):
    if required not in asc_rules_head:
        error(f"ASCENDANT rules missing normalized POV marker {required!r}")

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

'''
text = text.replace(anchor, block + anchor, 1)
write(path, text)

print("Phase 7 live-label normalization applied successfully.")
