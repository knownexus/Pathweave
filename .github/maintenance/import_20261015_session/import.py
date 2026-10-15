from __future__ import annotations
from pathlib import Path
from collections import defaultdict
import base64, hashlib, io, re, shutil, tarfile

ROOT = Path.cwd()
TMP = ROOT / '.github/maintenance/import_20261015_session'
PARTS = sorted(TMP.glob('payload.b64.part*'))
EXPECTED_PAYLOAD_SHA256 = 'd9d834349fea8de765569201d91be3c7124d7eb635d16880cf727dd74034f521'
TX = 'TX-ASC-20261015-001'
LEGACY_REL = Path('canons/ASCENDANT/transcript_archive/source_imports/2026-10-15/Flooded_Steps_Session')
PKG_REL = Path(f'canons/ASCENDANT/transcripts/sessions/2026-10-15/{TX}')
LEGACY = ROOT / LEGACY_REL
PKG = ROOT / PKG_REL

if len(PARTS) != 23:
    raise SystemExit(f'expected 23 transfer parts, found {len(PARTS)}')
encoded = ''.join(p.read_text(encoding='ascii') for p in PARTS)
raw = base64.b64decode(encoded, validate=True)
actual = hashlib.sha256(raw).hexdigest()
if actual != EXPECTED_PAYLOAD_SHA256:
    raise SystemExit(f'payload SHA-256 mismatch: {actual}')

if LEGACY.exists() or PKG.exists():
    raise SystemExit('target source/package path already exists')
LEGACY.mkdir(parents=True)
with tarfile.open(fileobj=io.BytesIO(raw), mode='r:xz') as tf:
    members = tf.getmembers()
    for m in members:
        p = Path(m.name)
        if p.is_absolute() or '..' in p.parts or len(p.parts) != 1:
            raise SystemExit(f'unsafe/unexpected archive member: {m.name}')
    tf.extractall(LEGACY)

expected = {
    '01_Flooded_Steps_and_Norman.md': 128,
    '02_Floors_28_to_30_and_the_Squeakmancer.md': 46,
    '03_Minagas_Labyrinth_I_The_Guide_and_the_Mouse.md': 134,
    '04_Minagas_Labyrinth_II_Archmage_Escalation.md': 124,
    '05_Minagas_Labyrinth_III_Final_Boss_and_Reveal.md': 276,
    '06_Floor_32_I_Bowyer_and_Archer_Mouse.md': 254,
    '07_Floor_32_II_Vex_Inc_and_Scout_Continuity.md': 160,
    '08_Phill_Meets_Scout_and_the_Competitions.md': 138,
    '09_Relationship_Patterns_Elves_and_Cheese.md': 148,
    '10_Magic_Nevermore_and_Crafting.md': 145,
    '11_Mouse_Prey_and_Races.md': 114,
    '12_Race_Day_and_Team_Pursuit.md': 88,
    '13_Frictionless_Spar_and_Elf_Ball.md': 95,
}
if not (LEGACY / 'README_INDEX.md').is_file():
    raise SystemExit('missing supplied README_INDEX.md')
chapters = [LEGACY / name for name in expected]
marker = re.compile(rb'(?m)^\*\*(You|ChatGPT)\*\*:\s*$')
for p in chapters:
    count = len(list(marker.finditer(p.read_bytes())))
    if count != expected[p.name]:
        raise SystemExit(f'{p.name}: expected {expected[p.name]} messages, got {count}')
if sum(expected.values()) != 1850:
    raise SystemExit('internal message-total error')

# Cumulative local message boundaries. Cuts are before a **You** block and favor
# explicit scene/OOC transitions when a chapter must be divided under the 130 hard max.
cuts = {
    1: [], 2: [], 3: [82], 4: [], 5: [96, 178], 6: [102, 152],
    7: [96], 8: [84], 9: [112], 10: [77], 11: [], 12: [], 13: [],
}
reasons = {
    (3, 82): 'scene-transition-back-to-party',
    (5, 96): 'scene-transition-minaga-curiosity',
    (5, 178): 'scene-transition-private-reveal-decision',
    (6, 102): 'scene-transition-bow-completed',
    (6, 152): 'scene-transition-art-perspective-to-training',
    (7, 96): 'context-reset-training-clarification',
    (8, 84): 'scene-transition-competition-continuation',
    (9, 112): 'scene-transition-cheese-shop',
    (10, 77): 'scene-transition-equipment-showcase',
}

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()

PKG.mkdir(parents=True)
parts = []
sources = []
seq = 1
global_msg = 1
for p in chapters:
    num = int(p.name[:2])
    b = p.read_bytes()
    ms = list(marker.finditer(b))
    starts = [m.start() for m in ms]
    for c in cuts[num]:
        if ms[c].group(1) != b'You':
            raise SystemExit(f'unsafe cut in {p.name} at local message {c}')
    boundaries = [0] + cuts[num] + [len(ms)]
    sources.append((p, len(b), hashlib.sha256(b).hexdigest(), len(ms)))
    for a, c in zip(boundaries, boundaries[1:]):
        byte_start = 0 if a == 0 else starts[a]
        byte_end = len(b) if c == len(ms) else starts[c]
        payload = b[byte_start:byte_end]
        count = c - a
        start_global = global_msg
        end_global = start_global + count - 1
        filename = f'shard-{seq:03d}_messages-{start_global:04d}-{end_global:04d}.md'
        (PKG / filename).write_bytes(payload)
        parts.append({
            'sequence': seq, 'file': filename, 'legacy_path': str(LEGACY_REL / p.name),
            'legacy_byte_start': byte_start, 'legacy_byte_end': byte_end,
            'git_blob': git_blob_sha(payload), 'bytes': len(payload),
            'sha256': hashlib.sha256(payload).hexdigest(), 'message_count': count,
            'messages_start': start_global, 'messages_end': end_global,
            'boundary_reason': reasons.get((num, c), 'source-end' if c == len(ms) else 'balanced'),
        })
        global_msg = end_global + 1
        seq += 1
if global_msg != 1851 or len(parts) != 22:
    raise SystemExit(f'unexpected shard result: {len(parts)} parts, end message {global_msg-1}')
if max(x['message_count'] for x in parts) > 130:
    raise SystemExit('hard shard maximum exceeded')

lines = [
    'schema: pathweave-transcript-package/v1',
    f'transcript_id: {TX}', 'canon: ASCENDANT', 'date: 2026-10-15',
    'title: Flooded Steps — Latest Session', 'classification: exact_normalized',
    'status: immutable', 'canon_effect: evidence_only', 'legacy_compatibility: true',
    f'legacy_receipt: {LEGACY_REL}/README_INDEX.md',
    'notes: |',
    '  User-supplied de-duplicated session export. Source ordinal range is 0–1849 (1,850 messages).',
    '  Package retrieval ordinals are normalized to 1–1850 to preserve the repository-wide manifest convention.',
    '  Thirteen editorial chapters are preserved byte-for-byte in the source archive; retrieval shards are exact byte slices.',
    'sharding:', '  target_messages: 100', '  preferred_min_messages: 35',
    '  preferred_max_messages: 125', '  hard_max_messages: 130',
    '  preserve_user_assistant_exchange: true',
    '  context_boundary_preference: chapter/scene/pov/control',
    '  range_basis: retained-visible-message-ordinal', 'sources:'
]
for p, size, sha, count in sources:
    lines += [f'  - file: {LEGACY_REL / p.name}', f'    bytes: {size}', f'    sha256: {sha}', f'    message_count: {count}']
lines.append('parts:')
for x in parts:
    lines += [
        f"  - sequence: {x['sequence']:03d}", f"    file: {x['file']}",
        f"    legacy_path: {x['legacy_path']}", f"    legacy_byte_start: {x['legacy_byte_start']}",
        f"    legacy_byte_end: {x['legacy_byte_end']}", f"    git_blob: {x['git_blob']}",
        f"    bytes: {x['bytes']}", f"    sha256: {x['sha256']}",
        f"    message_count: {x['message_count']}", f"    messages_start: {x['messages_start']:04d}",
        f"    messages_end: {x['messages_end']:04d}", f"    boundary_reason: {x['boundary_reason']}",
    ]
(PKG / 'manifest.yaml').write_text('\n'.join(lines) + '\n', encoding='utf-8')

# Byte-for-byte reconstruction proof.
grouped = defaultdict(list)
for x in parts:
    grouped[ROOT / x['legacy_path']].append(x)
for source, xs in grouped.items():
    xs.sort(key=lambda x: x['legacy_byte_start'])
    cursor = 0
    rebuilt = bytearray()
    original = source.read_bytes()
    for x in xs:
        if x['legacy_byte_start'] != cursor:
            raise SystemExit(f'gap/overlap rebuilding {source}')
        pb = (PKG / x['file']).read_bytes()
        if pb != original[x['legacy_byte_start']:x['legacy_byte_end']]:
            raise SystemExit(f'non-exact shard {x["file"]}')
        if hashlib.sha256(pb).hexdigest() != x['sha256'] or git_blob_sha(pb) != x['git_blob']:
            raise SystemExit(f'integrity mismatch {x["file"]}')
        rebuilt.extend(pb)
        cursor = x['legacy_byte_end']
    if cursor != len(original) or bytes(rebuilt) != original:
        raise SystemExit(f'reconstruction failed for {source}')

# Machine registry.
packages_path = ROOT / 'canons/ASCENDANT/transcripts/packages.yaml'
packages = packages_path.read_text(encoding='utf-8')
if TX in packages:
    raise SystemExit(f'{TX} already registered')
anchor = '  - order: 006\n    id: TX-ASC-20261012-002\n    date: 2026-10-12\n    manifest: transcripts/sessions/2026-10-12/TX-ASC-20261012-002/manifest.yaml\n'
addition = anchor + '  - order: 007\n    id: TX-ASC-20261015-001\n    date: 2026-10-15\n    manifest: transcripts/sessions/2026-10-15/TX-ASC-20261015-001/manifest.yaml\n'
if packages.count(anchor) != 1:
    raise SystemExit('package-index insertion anchor changed')
packages = packages.replace(anchor, addition)
gap_anchor = '  - id: GAP-ASC-20261015-001\n    path: transcripts/gaps/GAP-ASC-20261015-001.yaml\n    status: unresolved\n'
if packages.count(gap_anchor) != 1:
    raise SystemExit('gap status anchor changed')
packages = packages.replace(gap_anchor, gap_anchor.replace('status: unresolved', 'status: resolved'))
packages_path.write_text(packages, encoding='utf-8')

# Resolve the exact-source gap rather than erasing its provenance.
gap_path = ROOT / 'canons/ASCENDANT/transcripts/gaps/GAP-ASC-20261015-001.yaml'
gap = gap_path.read_text(encoding='utf-8')
if 'status: unresolved' not in gap:
    raise SystemExit('expected unresolved CP015→CP016 gap')
gap = gap.replace('status: unresolved', 'status: resolved', 1)
gap += f'resolved_by: {TX}\nresolution_source: {LEGACY_REL}/README_INDEX.md\nresolution_note: exact user-supplied source now covers the previously missing Floor 27–31 span; no text was reconstructed\n'
gap_path.write_text(gap, encoding='utf-8')

# Human transcript chronology.
index_path = ROOT / 'canons/ASCENDANT/12_TRANSCRIPT_INDEX.md'
index = index_path.read_text(encoding='utf-8')
row6 = '| 006 | `TX-ASC-20261012-002` | 2026-10-12 | Comedic Dialogue Scene continuation | 232 retained entries; eight ordered parts |'
row7 = '| 007 | `TX-ASC-20261015-001` | 2026-10-15 | Flooded Steps latest-session export | source messages 0–1849 / 1,850 retained messages; 13 exact chapters; 22 retrieval shards |'
if index.count(row6) != 1:
    raise SystemExit('transcript-index package-row anchor changed')
index = index.replace(row6, row6 + '\n' + row7)
index = index.replace('## Structured unresolved gaps', '## Structured gap records')
old_gap_row = '| `GAP-ASC-20261015-001` | unresolved | `ALT-COVERAGE-REPAIR-20261015-007`: CP015→CP016, including exact intervening Floor 27–31 literal text |'
new_gap_row = f'| `GAP-ASC-20261015-001` | resolved by `{TX}` | `ALT-COVERAGE-REPAIR-20261015-007`: CP015→CP016 Floor 27–31 exact source is now present |'
if index.count(old_gap_row) != 1:
    raise SystemExit('transcript-index gap-row anchor changed')
index = index.replace(old_gap_row, new_gap_row)
repair_sentence = 'Former CP009→CP010 and CP010→CP011 GAP markers are repaired by `TX-ASC-20261010-001`; do not continue describing those spans as unknown.'
index = index.replace(repair_sentence, repair_sentence + f' The former CP015→CP016 Floor 27–31 source gap is repaired by `{TX}`.')
compat = '- `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `...PART8.md`'
index = index.replace(compat, compat + f'\n- `transcript_archive/source_imports/2026-10-15/Flooded_Steps_Session/README_INDEX.md` plus its thirteen exact chapter files')
old_routes = 'The canonical package routes for those sources are `TX-ASC-20261012-001` and `TX-ASC-20261012-002`.'
index = index.replace(old_routes, f'The canonical package routes for those sources are `TX-ASC-20261012-001`, `TX-ASC-20261012-002`, and `{TX}`.')
index_path.write_text(index, encoding='utf-8')

# Keep the derived callback plan honest without indexing the new source here.
cb_path = ROOT / 'canons/ASCENDANT/reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md'
cb = cb_path.read_text(encoding='utf-8')
old = '4. ASCENDANT post-fork immutable packages, in `transcripts/packages.yaml` order. **Packages 001–006 complete. Immutable-package callback pass complete.**'
new = f'4. ASCENDANT post-fork immutable packages, in `transcripts/packages.yaml` order. **Packages 001–006 complete. Package 007 (`{TX}`) is newly imported and is the next immutable package for callback indexing.**'
if cb.count(old) != 1:
    raise SystemExit('callback source-order anchor changed')
cb = cb.replace(old, new)
old5 = '5. ASCENDANT live-spool chain. **Historical through-CP006 spool and Parts 1–4 are indexed through the current captured endpoint. Part 4 / `TX-ASC-LIVE-001` currently contains the explicit CP015→CP016 source GAP plus the exact CP016 sync-maintenance tail; no missing Floor 27–31 prose was reconstructed. Continue from new exact material appended to the registry-designated active spool.**'
new5 = f'5. ASCENDANT live-spool chain. **Historical through-CP006 spool and Parts 1–4 are indexed through the captured endpoint. The old Part 4 CP015→CP016 GAP receipt is now repaired by exact package `{TX}`; chunk 020 remains historical provenance for the spool state that existed before repair. Continue from new exact material appended to the registry-designated active spool.**'
if cb.count(old5) != 1:
    raise SystemExit('callback live-spool anchor changed')
cb_path.write_text(cb.replace(old5, new5), encoding='utf-8')

receipt = f'''# Transcript Import Receipt — {TX}\n\n- Imported: 2026-10-15\n- Canon: ASCENDANT\n- Source: user-supplied de-duplicated latest-session export\n- Source chapters: 13\n- Retained messages: 1,850 (source ordinals 0–1849)\n- Retrieval shards: 22\n- Shard target: ~100 messages; hard maximum 130; context/chapter boundaries preferred\n- Integrity: each shard is an exact byte slice of one archived source chapter; all shards reconstruct all thirteen chapters byte-for-byte\n- Gap effect: resolves `GAP-ASC-20261015-001` using exact supplied source; no missing text was reconstructed\n- Canon effect: transcript evidence only; no story-authority facts were rewritten by this import\n'''
(LEGACY / 'IMPORT_RECEIPT.md').write_text(receipt, encoding='utf-8')
print(f'prepared {TX}: 13 source chapters, 1850 messages, 22 shards')
