#!/usr/bin/env python3
"""Create one immutable Pathweave live-transcript capture chunk plus a small rolling boundary manifest.

Input is exact visible chat serialized as ``### USER`` / ``### ASSISTANT`` blocks.
The tool proves only contiguous byte-stable overlap against the manifest's recent
message fingerprints. It never reconstructs unavailable text.

Dry run by default; --apply writes the capture and manifest in the working tree.
The caller is responsible for committing those two files atomically. In connector
mode, use the equivalent Git blob/tree/commit/ref transaction documented in 00g.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
from pathlib import Path
import re
import sys

ROLE_RE = re.compile(rb'^### (USER|ASSISTANT)[ \t]*\r?$', re.M)
PREFIXES = {'ASCENDANT': 'ASC', 'ROOT': 'ROOT'}
RECENT_DEFAULT = 64


class CaptureError(Exception):
    pass


def load_registry(root: Path, canon: str) -> dict[str, str]:
    text = (root / 'control/branch_registry.yaml').read_text(encoding='utf-8')
    m = re.search(rf'^  {re.escape(canon)}:\s*$\n(.*?)(?=^  [A-Z0-9_-]+:\s*$|^\S|\Z)', text, re.M | re.S)
    if not m:
        raise CaptureError(f'canon {canon} is not registered')
    block = m.group(1)
    def one(key: str) -> str | None:
        found = re.search(rf'^      {re.escape(key)}:\s*(\S+)\s*$', block, re.M)
        return found.group(1) if found else None
    canon_path = re.search(r'^    path:\s*(\S+)\s*$', block, re.M)
    if not canon_path:
        raise CaptureError(f'canon {canon} has no path')
    capture_manifest = one('capture_manifest')
    capture_root = one('capture_root')
    if not capture_manifest or not capture_root:
        raise CaptureError(f'canon {canon} has no live-capture routing')
    return {'path': canon_path.group(1), 'capture_manifest': capture_manifest, 'capture_root': capture_root}


def split_messages(data: bytes) -> list[tuple[str, bytes]]:
    matches = list(ROLE_RE.finditer(data))
    if not matches:
        raise CaptureError('input contains no ### USER / ### ASSISTANT message blocks')
    prefix = data[:matches[0].start()]
    if prefix.strip():
        raise CaptureError('input must contain only message blocks; unexpected bytes precede first role heading')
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
        body = body.rstrip(b'\r\n')
        out.append((match.group(1).decode('ascii'), body))
    return out


def render_messages(messages: list[tuple[str, bytes]]) -> bytes:
    chunks = []
    for role, body in messages:
        chunks.append(b'### ' + role.encode('ascii') + b'\n\n' + body + b'\n')
    return b'\n'.join(chunks)


def fingerprint(role: str, body: bytes) -> str:
    return hashlib.sha256(role.encode('ascii') + b'\0' + body).hexdigest()


def fingerprints(messages: list[tuple[str, bytes]]) -> list[tuple[str, str]]:
    return [(role, fingerprint(role, body)) for role, body in messages]


def longest_proven_overlap(recent: list[tuple[str, str]], candidate: list[tuple[str, str]]) -> int:
    max_k = min(len(recent), len(candidate))
    for k in range(max_k, 0, -1):
        if recent[-k:] == candidate[:k]:
            return k
    return 0


def manifest_value(text: str, key: str, default: str | None = None) -> str | None:
    m = re.search(rf'^{re.escape(key)}:\s*(\S+)\s*$', text, re.M)
    return m.group(1) if m else default


def load_manifest(path: Path) -> dict:
    if not path.is_file():
        raise CaptureError(f'missing live capture manifest: {path}')
    text = path.read_text(encoding='utf-8')
    schema = manifest_value(text, 'schema')
    if schema != 'pathweave-live-capture-manifest/v1':
        raise CaptureError(f'unsupported live capture manifest schema: {schema}')
    canon = manifest_value(text, 'canon')
    capture_root = manifest_value(text, 'capture_root')
    next_sequence = manifest_value(text, 'next_sequence')
    total_captures = manifest_value(text, 'total_captures', '0')
    total_messages = manifest_value(text, 'total_messages', '0')
    recent_limit = manifest_value(text, 'recent_message_limit', str(RECENT_DEFAULT))
    if not next_sequence or not next_sequence.isdigit():
        raise CaptureError('manifest next_sequence is missing/invalid')
    recent = [(r, h) for r, h in re.findall(r'^  - role:\s*(USER|ASSISTANT)\s*\n    sha256:\s*([0-9a-f]{64})\s*$', text, re.M)]
    def nested(name: str) -> str | None:
        m = re.search(rf'^  {re.escape(name)}:\s*(\S+)\s*$', text, re.M)
        return m.group(1) if m else None
    return {
        'canon': canon,
        'capture_root': capture_root,
        'next_sequence': int(next_sequence),
        'total_captures': int(total_captures or 0),
        'total_messages': int(total_messages or 0),
        'recent_limit': int(recent_limit or RECENT_DEFAULT),
        'recent': recent,
        'last_id': nested('id'),
        'last_path': nested('path'),
        'last_sha256': nested('sha256'),
        'last_message_count': nested('message_count'),
    }


def render_manifest(canon: str, capture_root: str, next_sequence: int, total_captures: int,
                    total_messages: int, recent_limit: int, recent: list[tuple[str, str]],
                    last_id: str | None, last_path: str | None, last_sha256: str | None,
                    last_message_count: int) -> str:
    def nullable(value: str | None) -> str:
        return value if value else 'null'
    lines = [
        'schema: pathweave-live-capture-manifest/v1',
        f'canon: {canon}',
        f'capture_root: {capture_root}',
        f'next_sequence: {next_sequence}',
        f'total_captures: {total_captures}',
        f'total_messages: {total_messages}',
        'last_capture:',
        f'  id: {nullable(last_id)}',
        f'  path: {nullable(last_path)}',
        f'  sha256: {nullable(last_sha256)}',
        f'  message_count: {last_message_count}',
        f'recent_message_limit: {recent_limit}',
    ]
    if recent:
        lines.append('recent_message_hashes:')
        for role, digest in recent[-recent_limit:]:
            lines += [f'  - role: {role}', f'    sha256: {digest}']
    else:
        lines.append('recent_message_hashes: []')
    return '\n'.join(lines) + '\n'


def plan(root: Path, canon: str, input_bytes: bytes, captured_at: str) -> dict:
    info = load_registry(root, canon)
    manifest_path = root / info['capture_manifest']
    state = load_manifest(manifest_path)
    if state['canon'] != canon:
        raise CaptureError(f'manifest canon {state["canon"]} does not match {canon}')
    if state['capture_root'] != info['capture_root']:
        raise CaptureError('manifest capture_root does not match registry')

    candidate = split_messages(input_bytes)
    candidate_fp = fingerprints(candidate)
    overlap = longest_proven_overlap(state['recent'], candidate_fp)
    new_messages = candidate[overlap:]
    new_fp = candidate_fp[overlap:]
    if not new_messages:
        return {'noop': True, 'overlap': overlap, 'message_count': 0, 'manifest_path': info['capture_manifest']}

    try:
        when = dt.datetime.fromisoformat(captured_at.replace('Z', '+00:00'))
    except ValueError as exc:
        raise CaptureError(f'invalid --captured-at: {captured_at}') from exc
    date = when.date().strftime('%Y%m%d')
    seq = state['next_sequence']
    prefix = PREFIXES.get(canon, canon)
    capture_id = f'CAP-{prefix}-{date}-{seq:06d}'
    rel = f"{info['capture_root'].rstrip('/')}/{capture_id}.md"
    target = root / rel
    if target.exists():
        raise CaptureError(f'capture path already exists: {rel}')

    payload = render_messages(new_messages)
    payload_sha = hashlib.sha256(payload).hexdigest()
    previous = state['last_id'] if state['last_id'] not in (None, 'null') else 'none'
    capture_text = (
        '# Pathweave Live Transcript Capture\n\n'
        'schema: pathweave-live-capture/v1\n'
        f'canon: {canon}\n'
        f'capture_id: {capture_id}\n'
        f'sequence: {seq}\n'
        f'captured_at: {captured_at}\n'
        'source: exact-visible-chat-tail\n'
        f'previous_capture_id: {previous}\n'
        f'overlap_messages_dropped: {overlap}\n'
        f'message_count: {len(new_messages)}\n'
        f'message_payload_sha256: {payload_sha}\n\n'
        '## Exact visible messages\n\n'
    ).encode('utf-8') + payload
    capture_sha = hashlib.sha256(capture_text).hexdigest()
    recent = (state['recent'] + new_fp)[-state['recent_limit']:]
    manifest_text = render_manifest(
        canon, info['capture_root'], seq + 1, state['total_captures'] + 1,
        state['total_messages'] + len(new_messages), state['recent_limit'], recent,
        capture_id, rel, capture_sha, len(new_messages),
    )
    return {
        'noop': False,
        'capture_id': capture_id,
        'capture_path': rel,
        'capture_bytes': capture_text,
        'capture_sha256': capture_sha,
        'manifest_path': info['capture_manifest'],
        'manifest_text': manifest_text,
        'overlap': overlap,
        'message_count': len(new_messages),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--canon', required=True)
    parser.add_argument('--input', type=Path, help='serialized visible tail; stdin when omitted')
    parser.add_argument('--captured-at', default=dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z'))
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    canon = args.canon.upper()
    data = args.input.read_bytes() if args.input else sys.stdin.buffer.read()
    try:
        result = plan(args.root, canon, data, args.captured_at)
        if result['noop']:
            print(f"No new messages; {result['overlap']} candidate message(s) already captured.")
            return 0
        if args.apply:
            capture_path = args.root / result['capture_path']
            capture_path.parent.mkdir(parents=True, exist_ok=True)
            capture_path.write_bytes(result['capture_bytes'])
            (args.root / result['manifest_path']).write_text(result['manifest_text'], encoding='utf-8')
        verb = 'captured' if args.apply else 'would capture'
        print(f"{result['capture_id']}: {verb} {result['message_count']} message(s); "
              f"dropped {result['overlap']} proven-overlap message(s); {result['capture_path']}")
        return 0
    except CaptureError as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
