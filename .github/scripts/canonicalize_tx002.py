from pathlib import Path
import hashlib
import re
import subprocess

canon = Path('canons/ASCENDANT')
old_dir = canon / 'transcripts/sessions/20261018-002'
new_dir = canon / 'transcripts/sessions/2026-10-18/TX-ASC-20261018-002'
new_dir.mkdir(parents=True, exist_ok=True)

old_specs = [
    ('shard-001_messages-0001-0140.md', 1, 140),
    ('shard-002_messages-0141-0232.md', 141, 232),
    ('shard-003_messages-0233-0298.md', 233, 298),
    ('shard-004_messages-0299-0364.md', 299, 364),
    ('shard-005_messages-0365-0450.md', 365, 450),
    ('shard-006_messages-0451-0532.md', 451, 532),
    ('shard-007_messages-0533-0549.md', 533, 549),
]

parts = []
seq = 1
for old_name, msg_start, msg_end in old_specs:
    legacy = old_dir / old_name
    data = legacy.read_bytes()
    slices = [(0, len(data), msg_start, msg_end)]
    if old_name.startswith('shard-001_'):
        needle = b'\n------------------------------------------------------------------------\n\n**'
        starts = [m.start() for m in re.finditer(re.escape(needle), data)]
        if len(starts) != 140:
            raise SystemExit(f'expected 140 message separators in first legacy shard, found {len(starts)}')
        split_after = None
        for k in range(100, 131):
            intro = data[starts[k]:starts[k] + 120]
            if b'**You**' in intro:
                split_after = k
                break
        if split_after is None:
            raise SystemExit('could not find user-message boundary between messages 101 and 131')
        boundary = starts[split_after]
        slices = [
            (0, boundary, 1, split_after),
            (boundary, len(data), split_after + 1, 140),
        ]

    for byte_start, byte_end, start, end in slices:
        payload = data[byte_start:byte_end]
        count = end - start + 1
        if count > 130:
            raise SystemExit(f'shard would exceed 130 messages: {start}-{end}')
        name = f'shard-{seq:03d}_messages-{start:04d}-{end:04d}.md'
        out = new_dir / name
        out.write_bytes(payload)
        sha256 = hashlib.sha256(payload).hexdigest()
        blob = subprocess.check_output(['git', 'hash-object', str(out)], text=True).strip()
        parts.append({
            'sequence': seq,
            'file': name,
            'legacy_path': legacy.as_posix(),
            'source_original_name': 'Refresh_complete_2026-10-18T01-23-15-346Z.md',
            'legacy_byte_start': byte_start,
            'legacy_byte_end': byte_end,
            'git_blob': blob,
            'bytes': len(payload),
            'sha256': sha256,
            'message_count': count,
            'messages_start': start,
            'messages_end': end,
            'boundary_reason': 'user-message-boundary' if old_name.startswith('shard-001_') and len(slices) == 2 and byte_end != len(data) else ('legacy-shard-boundary' if end != 549 else 'source-end'),
        })
        seq += 1

manifest = [
    'schema: pathweave-transcript-package/v1',
    'transcript_id: TX-ASC-20261018-002',
    'canon: ASCENDANT',
    'date: 2026-10-18',
    'title: Refresh_complete_2026-10-18T01-23-15-346Z',
    'classification: exact_normalized',
    'status: immutable',
    'canon_effect: evidence_only',
    'legacy_compatibility: true',
    'notes: |',
    '  Canonical validator-compatible retrieval package for the already-immutable TX-ASC-20261018-002 evidence.',
    '  Payload bytes are exact slices of the original seven immutable package shards in transcripts/sessions/20261018-002/.',
    '  No transcript wording or message order was regenerated or altered. The legacy package remains preserved as audit evidence.',
    '  Source normalization removed 263 immediately repeated byte-identical role+body capture rows, retaining 549 visible messages.',
    'sharding:',
    '  target_messages: 100',
    '  hard_max_messages: 130',
    '  preserve_user_assistant_exchange: true',
    '  range_basis: retained-visible-message-ordinal',
    'parts:',
]
for p in parts:
    manifest += [
        f"  - sequence: {p['sequence']:03d}",
        f"    file: {p['file']}",
        f"    legacy_path: {p['legacy_path']}",
        f"    source_original_name: {p['source_original_name']}",
        f"    legacy_byte_start: {p['legacy_byte_start']}",
        f"    legacy_byte_end: {p['legacy_byte_end']}",
        f"    git_blob: {p['git_blob']}",
        f"    bytes: {p['bytes']}",
        f"    sha256: {p['sha256']}",
        f"    message_count: {p['message_count']}",
        f"    messages_start: {p['messages_start']:04d}",
        f"    messages_end: {p['messages_end']:04d}",
        f"    boundary_reason: {p['boundary_reason']}",
    ]
(new_dir / 'manifest.yaml').write_text('\n'.join(manifest) + '\n', encoding='utf-8')

index = canon / 'transcripts/packages.yaml'
text = index.read_text(encoding='utf-8')
old = 'manifest: transcripts/sessions/20261018-002/manifest.yaml'
new = 'manifest: transcripts/sessions/2026-10-18/TX-ASC-20261018-002/manifest.yaml'
if text.count(old) != 1:
    raise SystemExit(f'expected exactly one old package-index path, found {text.count(old)}')
index.write_text(text.replace(old, new, 1), encoding='utf-8')

print(f'created canonical package with {len(parts)} shards; legacy package preserved')
