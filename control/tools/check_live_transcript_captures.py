#!/usr/bin/env python3
"""Validate Pathweave immutable live-transcript capture manifests and chunks."""
from __future__ import annotations

import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
ERRORS: list[str] = []
ROLE_RE = re.compile(rb'^### (USER|ASSISTANT)[ \t]*\r?$', re.M)


def fail(message: str) -> None:
    ERRORS.append(message)
    print(f"::error::{message}")


def registry_canons() -> dict[str, dict[str, str]]:
    text = (ROOT / 'control/branch_registry.yaml').read_text(encoding='utf-8')
    block = re.search(r'^branches:\s*\n(.*?)(?=^\S|\Z)', text, re.M | re.S)
    if not block:
        fail('branch_registry.yaml has no branches block')
        return {}
    starts = list(re.finditer(r'^  ([A-Z0-9_-]+):\s*$', block.group(1), re.M))
    out: dict[str, dict[str, str]] = {}
    for i, m in enumerate(starts):
        part = block.group(1)[m.end():starts[i + 1].start() if i + 1 < len(starts) else len(block.group(1))]
        def one(key: str) -> str | None:
            found = re.search(rf'^      {re.escape(key)}:\s*(\S+)\s*$', part, re.M)
            return found.group(1) if found else None
        manifest = one('capture_manifest')
        capture_root = one('capture_root')
        if bool(manifest) != bool(capture_root):
            fail(f'{m.group(1)} must register capture_manifest and capture_root together')
        if manifest and capture_root:
            out[m.group(1)] = {'manifest': manifest, 'capture_root': capture_root}
    return out


def value(text: str, key: str) -> str | None:
    m = re.search(rf'^{re.escape(key)}:\s*(\S+)\s*$', text, re.M)
    return m.group(1) if m else None


def nested(text: str, key: str) -> str | None:
    m = re.search(rf'^  {re.escape(key)}:\s*(\S+)\s*$', text, re.M)
    return m.group(1) if m else None


def split_messages(data: bytes) -> list[tuple[str, bytes]]:
    matches = list(ROLE_RE.finditer(data))
    out: list[tuple[str, bytes]] = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(data)
        body = data[match.end():end]
        if body.startswith(b'\r\n\r\n'):
            body = body[4:]
        elif body.startswith(b'\n\n'):
            body = body[2:]
        elif body.startswith(b'\r\n'):
            body = body[2:]
        elif body.startswith(b'\n'):
            body = body[1:]
        out.append((match.group(1).decode('ascii'), body.rstrip(b'\r\n')))
    return out


def render_messages(messages: list[tuple[str, bytes]]) -> bytes:
    chunks = [b'### ' + role.encode() + b'\n\n' + body + b'\n' for role, body in messages]
    return b'\n'.join(chunks)


def fingerprint(role: str, body: bytes) -> str:
    return hashlib.sha256(role.encode('ascii') + b'\0' + body).hexdigest()


def capture_metadata(path: Path, canon: str) -> tuple[int, int, str, list[tuple[str, str]]] | None:
    data = path.read_bytes()
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        fail(f'{path} is not UTF-8')
        return None
    if value(text, 'schema') != 'pathweave-live-capture/v1':
        fail(f'{path} has invalid capture schema')
    if value(text, 'canon') != canon:
        fail(f'{path} canon does not match {canon}')
    capture_id = value(text, 'capture_id')
    seq_s = value(text, 'sequence')
    count_s = value(text, 'message_count')
    payload_sha = value(text, 'message_payload_sha256')
    if not capture_id or not re.fullmatch(rf'CAP-(?:ASC|ROOT)-\d{{8}}-\d{{6}}', capture_id):
        fail(f'{path} has invalid capture_id')
    if not seq_s or not seq_s.isdigit() or not count_s or not count_s.isdigit():
        fail(f'{path} has invalid sequence/message_count')
        return None
    if not payload_sha or not re.fullmatch(r'[0-9a-f]{64}', payload_sha):
        fail(f'{path} has invalid message_payload_sha256')
        return None
    marker = b'## Exact visible messages\n\n'
    if marker not in data:
        fail(f'{path} has no exact-visible-messages section')
        return None
    payload = data.split(marker, 1)[1]
    messages = split_messages(payload)
    if render_messages(messages) != payload:
        fail(f'{path} exact-message payload is not canonical USER/ASSISTANT serialization')
    if len(messages) != int(count_s):
        fail(f'{path} message_count mismatch: declared {count_s}, actual {len(messages)}')
    if hashlib.sha256(payload).hexdigest() != payload_sha:
        fail(f'{path} message payload SHA-256 mismatch')
    fps = [(role, fingerprint(role, body)) for role, body in messages]
    return int(seq_s), int(count_s), hashlib.sha256(data).hexdigest(), fps


def validate() -> None:
    for canon, info in registry_canons().items():
        manifest_path = ROOT / info['manifest']
        capture_root = ROOT / info['capture_root']
        if not manifest_path.is_file():
            fail(f'missing live capture manifest: {manifest_path}')
            continue
        if not capture_root.is_dir():
            fail(f'missing live capture root: {capture_root}')
            continue
        text = manifest_path.read_text(encoding='utf-8')
        if value(text, 'schema') != 'pathweave-live-capture-manifest/v1':
            fail(f'{manifest_path} has invalid schema')
        if value(text, 'canon') != canon:
            fail(f'{manifest_path} canon mismatch')
        if value(text, 'capture_root') != info['capture_root']:
            fail(f'{manifest_path} capture_root does not match registry')
        next_s = value(text, 'next_sequence')
        total_c_s = value(text, 'total_captures')
        total_m_s = value(text, 'total_messages')
        limit_s = value(text, 'recent_message_limit')
        if not all(v and v.isdigit() for v in (next_s, total_c_s, total_m_s, limit_s)):
            fail(f'{manifest_path} has invalid numeric fields')
            continue
        next_seq, total_c, total_m, limit = map(int, (next_s, total_c_s, total_m_s, limit_s))
        if limit < 1 or limit > 1024:
            fail(f'{manifest_path} recent_message_limit outside 1..1024')
        recent = re.findall(r'^  - role:\s*(USER|ASSISTANT)\s*\n    sha256:\s*([0-9a-f]{64})\s*$', text, re.M)
        if len(recent) > limit:
            fail(f'{manifest_path} retains {len(recent)} fingerprints above limit {limit}')

        files = sorted(capture_root.glob('CAP-*.md'))
        seqs: list[int] = []
        total_messages = 0
        all_fp: list[tuple[str, str]] = []
        last_path = None
        last_sha = None
        last_count = 0
        for path in files:
            meta = capture_metadata(path, canon)
            if not meta:
                continue
            seq, count, digest, fps = meta
            seqs.append(seq)
            total_messages += count
            all_fp.extend(fps)
            last_path = path.relative_to(ROOT).as_posix()
            last_sha = digest
            last_count = count
        expected = list(range(1, len(files) + 1))
        if seqs != expected:
            fail(f'{capture_root} capture sequences are not contiguous from 1: {seqs}')
        if next_seq != len(files) + 1:
            fail(f'{manifest_path} next_sequence {next_seq} != {len(files) + 1}')
        if total_c != len(files):
            fail(f'{manifest_path} total_captures {total_c} != {len(files)}')
        if total_m != total_messages:
            fail(f'{manifest_path} total_messages {total_m} != {total_messages}')

        declared_id = nested(text, 'id')
        declared_path = nested(text, 'path')
        declared_sha = nested(text, 'sha256')
        declared_count = nested(text, 'message_count')
        if not files:
            if declared_id not in (None, 'null') or declared_path not in (None, 'null') or declared_sha not in (None, 'null') or declared_count != '0':
                fail(f'{manifest_path} initial last_capture block is inconsistent')
        else:
            expected_id = Path(last_path).stem if last_path else None
            if declared_id != expected_id or declared_path != last_path or declared_sha != last_sha or declared_count != str(last_count):
                fail(f'{manifest_path} last_capture does not match last immutable capture')
        expected_recent = all_fp[-limit:]
        if recent != expected_recent:
            fail(f'{manifest_path} recent_message_hashes do not match capture tail')


validate()
if ERRORS:
    print(f'Live transcript capture validation failed with {len(ERRORS)} error(s).')
    sys.exit(1)
print('Live transcript capture validation passed.')
