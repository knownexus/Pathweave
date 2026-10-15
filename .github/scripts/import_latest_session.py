#!/usr/bin/env python3
from __future__ import annotations

import base64
import hashlib
import io
import lzma
import re
import shutil
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE_ID = "TX-ASC-20261015-001"
ARCHIVE_REL = Path("canons/ASCENDANT/transcript_archive/source_imports/2026-10-15/Flooded_Steps_Session")
PACKAGE_REL = Path("canons/ASCENDANT/transcripts/sessions/2026-10-15") / PACKAGE_ID
PART_GLOB = ".github/triggers/latest_session_payload.xz.b64.part*"

EXPECTED_SHA256 = {'01_Flooded_Steps_and_Norman.md': 'f4bc480aca7c66afc9a16fd56478ae8c1e2fcaede9e412abbcc5fd3c88edb2eb', '02_Floors_28_to_30_and_the_Squeakmancer.md': '563ed036128dda8cd0ac004191753ed6469611f89ef3899cbabdb0a8ce7b5017', '03_Minagas_Labyrinth_I_The_Guide_and_the_Mouse.md': 'e6b79ecf4ccdb9271b529260e94c8beef20e32a937a2b2f029a937dd7ee85126', '04_Minagas_Labyrinth_II_Archmage_Escalation.md': '39c747e39820d4c9d829f9387df61f0cb24fc2307eb9339eb3870104f3fe8f00', '05_Minagas_Labyrinth_III_Final_Boss_and_Reveal.md': '5d6c0fd3c7869fe52dda0cf627481669c37db29d182031ff1dedc022808e9695', '06_Floor_32_I_Bowyer_and_Archer_Mouse.md': 'c2de8bf53c072be82da32e72905d0606ad67008d1ad166ffbd1b132edbfdf215', '07_Floor_32_II_Vex_Inc_and_Scout_Continuity.md': 'cf32b3e3acbe2e266a2b6c02ed4a9c3e928c7df716a14b92c0113af545d11a89', '08_Phill_Meets_Scout_and_the_Competitions.md': '11d417c41a11af7b60e58351a68fa55ccc5fd7a92136fe49b44ce94dcfaa9518', '09_Relationship_Patterns_Elves_and_Cheese.md': 'ff3129da22a2b876301bffeed2a88bd48c48a1ef62464ad5f74e922dfcc8360b', '10_Magic_Nevermore_and_Crafting.md': '885618f14d23126b2869a31680236a524c550d507ab2450a749bd388246564aa', '11_Mouse_Prey_and_Races.md': '5674f0db3b9a93d490ca1ec9e5c6f14582c46b807538901ecc7e2dd2ceb6b7e9', '12_Race_Day_and_Team_Pursuit.md': '0993fbdd4e0f977f0c703e99bea7af1a97fea3d99582e160ec249e1a6367d866', '13_Frictionless_Spar_and_Elf_Ball.md': 'ee6ac512ea052962e541f778c5013ee7997f3b005ded3ee8d77437d56327c33a', 'README_INDEX.md': '9441ff9aac44040b5cc03a4e54bd79a95f516ac2e638c39796dc6731da3e0b4f'}

CUTS = {
    "03_Minagas_Labyrinth_I_The_Guide_and_the_Mouse.md": [60],
    "05_Minagas_Labyrinth_III_Final_Boss_and_Reveal.md": [96, 184],
    "06_Floor_32_I_Bowyer_and_Archer_Mouse.md": [84, 158],
    "07_Floor_32_II_Vex_Inc_and_Scout_Continuity.md": [84],
    "08_Phill_Meets_Scout_and_the_Competitions.md": [68],
    "09_Relationship_Patterns_Elves_and_Cheese.md": [74],
    "10_Magic_Nevermore_and_Crafting.md": [77],
}
BOUNDARY_REASONS = {
    ("03_Minagas_Labyrinth_I_The_Guide_and_the_Mouse.md", 60): "pov-transition",
    ("05_Minagas_Labyrinth_III_Final_Boss_and_Reveal.md", 96): "pov-transition",
    ("05_Minagas_Labyrinth_III_Final_Boss_and_Reveal.md", 184): "dialogue-transition",
    ("06_Floor_32_I_Bowyer_and_Archer_Mouse.md", 84): "training-topic-transition",
    ("06_Floor_32_I_Bowyer_and_Archer_Mouse.md", 158): "scene-transition",
    ("07_Floor_32_II_Vex_Inc_and_Scout_Continuity.md", 84): "training-time-skip",
    ("08_Phill_Meets_Scout_and_the_Competitions.md", 68): "competition-transition",
    ("09_Relationship_Patterns_Elves_and_Cheese.md", 74): "privacy-scene-transition",
    ("10_Magic_Nevermore_and_Crafting.md", 77): "crafting-example-transition",
}

def die(msg: str) -> None:
    raise SystemExit(msg)

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def write_exact(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def parse_messages(data: bytes):
    pat = re.compile(br"^\*\*(You|ChatGPT)\*\*:\r?$", re.MULTILINE)
    matches = list(pat.finditer(data))
    if not matches:
        die("No transcript message markers found")
    sep = b"------------------------------------------------------------------------"
    msgs = []
    for match in matches:
        sep_pos = data.rfind(sep, 0, match.start())
        if sep_pos < 0:
            die("Message marker has no preceding separator")
        msgs.append({"role": match.group(1).decode(), "block_start": sep_pos})
    return msgs

def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        die(f"{path}: expected exactly one replacement anchor, found {text.count(old)}: {old[:100]!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

part_paths = sorted(ROOT.glob(PART_GLOB))
if not part_paths:
    die("No transfer payload parts found")
payload_b64 = "".join(p.read_text(encoding="ascii").strip() for p in part_paths)
tar_bytes = lzma.decompress(base64.b64decode(payload_b64))
tmp = ROOT / ".tmp_latest_session_import"
if tmp.exists():
    shutil.rmtree(tmp)
tmp.mkdir()
with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
    for member in tf.getmembers():
        if member.name.startswith("/") or ".." in Path(member.name).parts:
            die(f"Unsafe tar path: {member.name}")
    tf.extractall(tmp)

found = {p.name for p in tmp.iterdir() if p.is_file()}
expected = set(EXPECTED_SHA256)
if found != expected:
    die(f"Source bundle file set mismatch. expected={sorted(expected)} found={sorted(found)}")
for name, expected_sha in EXPECTED_SHA256.items():
    data = (tmp / name).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected_sha:
        die(f"SHA-256 mismatch for supplied source {name}: expected {expected_sha}, got {actual}")

archive_root = ROOT / ARCHIVE_REL
package_root = ROOT / PACKAGE_REL
if package_root.exists():
    die(f"Package already exists: {PACKAGE_REL}")
archive_root.mkdir(parents=True, exist_ok=True)
package_root.mkdir(parents=True, exist_ok=True)
for name in sorted(expected):
    write_exact(archive_root / name, (tmp / name).read_bytes())

chapter_names = sorted(name for name in expected if re.match(r"^\d\d_.*\.md$", name))
source_records = []
shards = []
sequence = 1
expected_source_start = 0
for name in chapter_names:
    legacy_rel = ARCHIVE_REL / name
    legacy_path = ROOT / legacy_rel
    data = legacy_path.read_bytes()
    text = data.decode("utf-8")
    rm = re.search(r"De-duplicated transcript message range:\s*(\d+)--(\d+)\s*\((\d+) messages\)", text)
    if not rm:
        die(f"Could not parse declared message range: {name}")
    source_start, source_end, declared_count = map(int, rm.groups())
    if source_start != expected_source_start:
        die(f"Non-contiguous supplied source range at {name}: expected {expected_source_start}, got {source_start}")
    msgs = parse_messages(data)
    if len(msgs) != declared_count or source_end - source_start + 1 != declared_count:
        die(f"Declared/actual message count mismatch in {name}")
    expected_source_start = source_end + 1
    source_records.append({"file": name, "legacy_path": legacy_rel.as_posix(), "source_start": source_start, "source_end": source_end, "message_count": declared_count, "bytes": len(data), "git_blob": git_blob_sha(data), "sha256": hashlib.sha256(data).hexdigest()})
    cuts = CUTS.get(name, [])
    for cut in cuts:
        if not (0 < cut < len(msgs)):
            die(f"Invalid cut {cut} for {name}")
        if msgs[cut - 1]["role"] != "ChatGPT" or msgs[cut]["role"] != "You":
            die(f"Cut {cut} in {name} would split a user/assistant exchange")
    boundaries = [0] + cuts + [len(msgs)]
    for local_part in range(len(boundaries) - 1):
        mi0, mi1 = boundaries[local_part], boundaries[local_part + 1]
        byte_start = 0 if mi0 == 0 else msgs[mi0]["block_start"]
        byte_end = len(data) if mi1 == len(msgs) else msgs[mi1]["block_start"]
        payload = data[byte_start:byte_end]
        messages_start = source_start + mi0 + 1
        messages_end = source_start + mi1
        file_name = f"shard-{sequence:03d}_messages-{messages_start:04d}-{messages_end:04d}.md"
        write_exact(package_root / file_name, payload)
        reason = BOUNDARY_REASONS.get((name, mi1), "source-chapter-boundary" if mi1 == len(msgs) else "balanced")
        shards.append({"sequence": sequence, "file": file_name, "legacy_path": legacy_rel.as_posix(), "legacy_byte_start": byte_start, "legacy_byte_end": byte_end, "git_blob": git_blob_sha(payload), "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest(), "message_count": mi1 - mi0, "messages_start": messages_start, "messages_end": messages_end, "boundary_reason": reason})
        sequence += 1

if expected_source_start != 1850:
    die(f"Expected supplied source through message 1849, got next source ordinal {expected_source_start}")
if sum(s["message_count"] for s in shards) != 1850:
    die("Shard counts do not total 1,850")
if max(s["message_count"] for s in shards) > 130:
    die("A shard exceeds the hard 130-message maximum")
if len(shards) != 22:
    die(f"Expected 22 shards, got {len(shards)}")
for src in source_records:
    rebuilt = b"".join((package_root / s["file"]).read_bytes() for s in shards if s["legacy_path"] == src["legacy_path"])
    original = (ROOT / src["legacy_path"]).read_bytes()
    if rebuilt != original:
        die(f"Shard reconstruction failed: {src['file']}")

manifest = [
    "schema: pathweave-transcript-package/v1", f"transcript_id: {PACKAGE_ID}", "canon: ASCENDANT", "date: 2026-10-15",
    "title: Flooded Steps through Frictionless Spar and Elf Ball", "classification: exact_normalized", "status: immutable", "canon_effect: evidence_only", "legacy_compatibility: true",
    f"legacy_receipt: {(ARCHIVE_REL / 'README_INDEX.md').as_posix()}", "notes: |",
    "  User-supplied de-duplicated session export containing 1,850 retained visible message blocks across 13 editorial chapter files.",
    "  The supplied README reports 2,776 original message blocks and 926 immediate duplicate user blocks removed.",
    "  Source files use the supplied zero-based 0–1849 message numbering; package retrieval ordinals are one-based 0001–1850.",
    "  Chapter boundaries are editorial rather than canonical; package shards preserve those boundaries where practical and split larger chapters at coherent exchange boundaries.",
    "sharding:", "  target_messages: 100", "  preferred_min_messages: 75", "  preferred_max_messages: 125", "  hard_max_messages: 130", "  preserve_user_assistant_exchange: true", "  context_boundary_preference: source-chapter/pov/scene/time-skip", "  range_basis: retained-visible-message-ordinal", "source_files:",
]
for src in source_records:
    manifest.extend([f"  - file: {src['file']}", f"    legacy_path: {src['legacy_path']}", f"    source_messages_start: {src['source_start']:04d}", f"    source_messages_end: {src['source_end']:04d}", f"    message_count: {src['message_count']}", f"    bytes: {src['bytes']}", f"    git_blob: {src['git_blob']}", f"    sha256: {src['sha256']}"])
manifest.append("parts:")
for s in shards:
    manifest.extend([f"  - sequence: {s['sequence']:03d}", f"    file: {s['file']}", f"    legacy_path: {s['legacy_path']}", f"    legacy_byte_start: {s['legacy_byte_start']}", f"    legacy_byte_end: {s['legacy_byte_end']}", f"    git_blob: {s['git_blob']}", f"    bytes: {s['bytes']}", f"    sha256: {s['sha256']}", f"    message_count: {s['message_count']}", f"    messages_start: {s['messages_start']:04d}", f"    messages_end: {s['messages_end']:04d}", f"    boundary_reason: {s['boundary_reason']}"])
(package_root / "manifest.yaml").write_text("\n".join(manifest) + "\n", encoding="utf-8")

packages = ROOT / "canons/ASCENDANT/transcripts/packages.yaml"
replace_once(packages,
    "  - order: 006\n    id: TX-ASC-20261012-002\n    date: 2026-10-12\n    manifest: transcripts/sessions/2026-10-12/TX-ASC-20261012-002/manifest.yaml\nactive_spool:",
    "  - order: 006\n    id: TX-ASC-20261012-002\n    date: 2026-10-12\n    manifest: transcripts/sessions/2026-10-12/TX-ASC-20261012-002/manifest.yaml\n  - order: 007\n    id: TX-ASC-20261015-001\n    date: 2026-10-15\n    manifest: transcripts/sessions/2026-10-15/TX-ASC-20261015-001/manifest.yaml\nactive_spool:")
replace_once(packages, "  - id: GAP-ASC-20261015-001\n    path: transcripts/gaps/GAP-ASC-20261015-001.yaml\n    status: unresolved", "  - id: GAP-ASC-20261015-001\n    path: transcripts/gaps/GAP-ASC-20261015-001.yaml\n    status: resolved")

gap = ROOT / "canons/ASCENDANT/transcripts/gaps/GAP-ASC-20261015-001.yaml"
replace_once(gap, "status: unresolved", "status: resolved")
gap_text = gap.read_text(encoding="utf-8")
anchor = "resolution_rule: exact source only; never reconstruct missing literal text from canon prose, summaries, memory, or plausibility\n"
if anchor not in gap_text:
    die("Gap resolution anchor missing")
gap_text = gap_text.replace(anchor, anchor + "resolved_by: TX-ASC-20261015-001\n" + f"resolved_source: {(ARCHIVE_REL / 'README_INDEX.md').as_posix()}\n" + "resolution_note: exact user-supplied de-duplicated transcript now covers the missing Floor 27–31 span and continues through the Floor 32 frictionless-spar/elf-ball scene to the final sync command\n", 1)
gap.write_text(gap_text, encoding="utf-8")

index = ROOT / "canons/ASCENDANT/12_TRANSCRIPT_INDEX.md"
replace_once(index, "| 006 | `TX-ASC-20261012-002` | 2026-10-12 | Comedic Dialogue Scene continuation | 232 retained entries; eight ordered parts |\n", "| 006 | `TX-ASC-20261012-002` | 2026-10-12 | Comedic Dialogue Scene continuation | 232 retained entries; eight ordered parts |\n| 007 | `TX-ASC-20261015-001` | 2026-10-15 | Flooded Steps through Frictionless Spar and Elf Ball | 1,850 retained messages; 13 supplied editorial chapters; 22 retrieval shards; exact repair for `GAP-ASC-20261015-001` |\n")
replace_once(index, "## Structured unresolved gaps", "## Structured gap records")
replace_once(index, "| `GAP-ASC-20261015-001` | unresolved | `ALT-COVERAGE-REPAIR-20261015-007`: CP015→CP016, including exact intervening Floor 27–31 literal text |", "| `GAP-ASC-20261015-001` | resolved by `TX-ASC-20261015-001` | `ALT-COVERAGE-REPAIR-20261015-007`: exact Floor 27–31 source recovered; supplied transcript continues through Floor 32 and the final sync command |")
replace_once(index, "Former CP009→CP010 and CP010→CP011 GAP markers are repaired by `TX-ASC-20261010-001`; do not continue describing those spans as unknown.", "Former CP009→CP010 and CP010→CP011 GAP markers are repaired by `TX-ASC-20261010-001`; do not continue describing those spans as unknown.\n\n`GAP-ASC-20261015-001` is repaired by `TX-ASC-20261015-001`; the historical GAP marker in the live spool remains provenance and must not be treated as an ongoing source absence.")
replace_once(index, "- `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `...PART8.md`\n\nThe canonical package routes for those sources are `TX-ASC-20261012-001` and `TX-ASC-20261012-002`.", "- `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `...PART8.md`\n" + f"- `{ARCHIVE_REL.as_posix()}/README_INDEX.md` plus its 13 exact supplied chapter files\n\n" + "The canonical package routes for those sources are `TX-ASC-20261012-001`, `TX-ASC-20261012-002`, and `TX-ASC-20261015-001`.")

callback = ROOT / "canons/ASCENDANT/reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md"
replace_once(callback, "4. ASCENDANT post-fork immutable packages, in `transcripts/packages.yaml` order. **Packages 001–006 complete. Immutable-package callback pass complete.**", "4. ASCENDANT post-fork immutable packages, in `transcripts/packages.yaml` order. **Packages 001–006 complete. Package 007 (`TX-ASC-20261015-001`) is newly imported and is the next callback-index source.**")
replace_once(callback, "5. ASCENDANT live-spool chain. **Historical through-CP006 spool and Parts 1–4 are indexed through the current captured endpoint. Part 4 / `TX-ASC-LIVE-001` currently contains the explicit CP015→CP016 source GAP plus the exact CP016 sync-maintenance tail; no missing Floor 27–31 prose was reconstructed. Continue from new exact material appended to the registry-designated active spool.**", "5. ASCENDANT live-spool chain. **Historical through-CP006 spool and Parts 1–4 are indexed through the captured endpoint. Part 4's historical CP015→CP016 GAP marker is now repaired by `TX-ASC-20261015-001`; retain the marker as provenance, but use package 007 for the recovered exact prose.**")

subprocess.run(["python", ".github/scripts/validate_pathweave.py"], cwd=ROOT, check=True)
for p in part_paths:
    p.unlink()
for rel in (".github/scripts/import_latest_session.py", ".github/workflows/import_latest_session.yml", ".github/triggers/import_latest_session.txt"):
    p = ROOT / rel
    if p.exists():
        p.unlink()
if tmp.exists():
    shutil.rmtree(tmp)
subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
status = subprocess.check_output(["git", "status", "--short"], cwd=ROOT, text=True)
print(status)
for forbidden in (".github/scripts/import_latest_session.py", ".github/workflows/import_latest_session.yml", ".github/triggers/latest_session_payload", ".github/triggers/import_latest_session.txt"):
    if forbidden in status:
        die(f"temporary import scaffolding survived staging: {forbidden}")
subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
subprocess.run(["git", "commit", "-m", "Import latest ASCENDANT session transcript package"], cwd=ROOT, check=True)
subprocess.run(["git", "push", "origin", "HEAD"], cwd=ROOT, check=True)
print("LATEST_SESSION_IMPORT_OK")
