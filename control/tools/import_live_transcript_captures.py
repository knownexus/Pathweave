#!/usr/bin/env python3
"""Package unregistered immutable CAP-* live transcript chunks as normal TX-* packages."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pathweave_import_transcripts', HERE / 'import_transcripts.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

CAPTURE_ID = re.compile(r'^CAP-(ASC|ROOT)-(\d{8})-(\d{6})$')
PREFIXES = {'ASCENDANT': 'ASC', 'ROOT': 'ROOT'}

class CaptureImportError(Exception):
    pass


def load_capture_routes(root: Path) -> dict[str, dict[str, str]]:
    text = (root / 'control/branch_registry.yaml').read_text(encoding='utf-8')
    branches = re.search(r'^branches:\s*\n(.*?)(?=^\S|\Z)', text, re.M | re.S)
    if not branches:
        raise CaptureImportError('registry has no branches block')
    starts = list(re.finditer(r'^  ([A-Z0-9_-]+):\s*$', branches.group(1), re.M))
    out = {}
    for i, m in enumerate(starts):
        canon = m.group(1)
        part = branches.group(1)[m.end():starts[i+1].start() if i + 1 < len(starts) else len(branches.group(1))]
        path = re.search(r'^    path:\s*(\S+)\s*$', part, re.M)
        capture_root = re.search(r'^      capture_root:\s*(\S+)\s*$', part, re.M)
        capture_manifest = re.search(r'^      capture_manifest:\s*(\S+)\s*$', part, re.M)
        if bool(capture_root) != bool(capture_manifest):
            raise CaptureImportError(f'{canon} has incomplete live-capture routing')
        if capture_root and path:
            out[canon] = {'path': path.group(1), 'capture_root': capture_root.group(1),
                          'capture_manifest': capture_manifest.group(1)}
    return out


def capture_metadata(data: bytes, rel: str, canon: str) -> tuple[str, str, int]:
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as exc:
        raise CaptureImportError(f'{rel} is not UTF-8') from exc
    def field(name: str, pattern: str = r'\S+'):
        return re.search(rf'^{re.escape(name)}:\s*({pattern})\s*$', text, re.M)
    schema = field('schema')
    capture_canon = field('canon')
    cid = field('capture_id')
    declared_count = field('message_count', r'\d+')
    payload_sha = field('message_payload_sha256', r'[0-9a-f]{64}')
    if not all((schema, capture_canon, cid, declared_count, payload_sha)):
        raise CaptureImportError(f'{rel} has malformed live-capture metadata')
    if schema.group(1) != 'pathweave-live-capture/v1' or capture_canon.group(1) != canon:
        raise CaptureImportError(f'{rel} live-capture schema/canon mismatch')
    match = CAPTURE_ID.fullmatch(cid.group(1))
    if not match or match.group(1) != PREFIXES.get(canon, canon):
        raise CaptureImportError(f'{rel} has invalid capture ID for {canon}')
    role = base.SPOOL_ROLE.search(data)
    if not role:
        raise CaptureImportError(f'{rel} contains no visible message blocks')
    payload = data[role.start():]
    if hashlib.sha256(payload).hexdigest() != payload_sha.group(1):
        raise CaptureImportError(f'{rel} message payload SHA-256 mismatch')
    count = len(base.messages(data, base.SPOOL_ROLE))
    if count != int(declared_count.group(1)):
        raise CaptureImportError(f'{rel} message_count says {declared_count.group(1)}, found {count}')
    date = dt.datetime.strptime(match.group(2), '%Y%m%d').date().isoformat()
    return cid.group(1), date, count


def run(root: Path, apply: bool, only: str | None = None) -> list[str]:
    report = []
    for canon, info in load_capture_routes(root).items():
        if only and canon != only.upper():
            continue
        manifest = root / info['capture_manifest']
        capture_root = root / info['capture_root']
        if not manifest.is_file() or not capture_root.is_dir():
            raise CaptureImportError(f'{canon} live-capture manifest/root is missing')
        mtext = manifest.read_text(encoding='utf-8')
        if f'canon: {canon}' not in mtext or f'capture_root: {info["capture_root"]}' not in mtext:
            raise CaptureImportError(f'{canon} live-capture manifest does not match registry')
        canon_root = root / info['path']
        referenced = '\n'.join(base.existing_manifests(canon_root))
        for capture in sorted(capture_root.glob('CAP-*.md')):
            rel = capture.relative_to(root).as_posix()
            if f'legacy_path: {rel}\n' in referenced:
                continue
            data = capture.read_bytes()
            cid, date, count = capture_metadata(data, rel, canon)
            if not apply:
                report.append(f'{rel}: would package live capture ({count} messages)')
                continue
            report.append(base.write_package(
                root, canon, info['path'], rel, date=date, title=f'Live capture {cid}',
                classification='live_capture_chunk', source_name=capture.name,
                source_sha256=hashlib.sha256(data).hexdigest(),
                notes='Immutable transcript-only /transcript capture chunk.\n'
                      'The CAP file is the exact evidence source; packaging does not rewrite it.',
                summary='immutable live capture chunk'))
            referenced += f'\nlegacy_path: {rel}\n'
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--canon')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    try:
        report = run(args.root, args.apply, args.canon)
    except (CaptureImportError, base.ImportError_) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print('\n'.join(report) if report else 'No unregistered live captures.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
