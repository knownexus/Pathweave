#!/usr/bin/env python3
"""Package unregistered immutable CAP-* live transcript chunks as normal TX-* packages and
rebuild each canon's CI-owned live-capture boundary manifest from the committed captures."""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = _load('pathweave_import_transcripts', 'import_transcripts.py')
live = _load('pathweave_live_transcript_capture', 'live_transcript_capture.py')


def run(root: Path, apply: bool, only: str | None = None) -> list[str]:
    report = []
    for canon, info in live.load_routes(root).items():
        if only and canon != only.upper():
            continue
        captures = live.load_captures(root, canon, info)
        canon_root = root / info['path']
        referenced = '\n'.join(base.existing_manifests(canon_root))
        for cap in captures:
            rel = cap['path']
            if f'legacy_path: {rel}\n' in referenced:
                continue
            count = len(cap['messages'])
            if not apply:
                report.append(f"{rel}: would package live capture ({count} messages, overlap {cap['overlap']})")
                continue
            report.append(base.write_package(
                root, canon, info['path'], rel, date=cap['date'], title=f"Live capture {cap['id']}",
                classification='live_capture_chunk', source_name=Path(rel).name, source_sha256=cap['sha256'],
                notes='Immutable transcript-only /transcript capture chunk.\n'
                      'The CAP file is the exact evidence source; packaging does not rewrite it.\n'
                      f"overlap_with_previous: {cap['overlap']} (leading messages proven byte-identical "
                      'to the end of the previous capture stream; index from the next message)',
                summary='immutable live capture chunk'))
            referenced += f'\nlegacy_path: {rel}\n'
        manifest = root / info['capture_manifest']
        text = live.render_manifest(canon, info, captures)
        if not manifest.is_file() or manifest.read_text(encoding='utf-8') != text:
            if apply:
                manifest.parent.mkdir(parents=True, exist_ok=True)
                manifest.write_text(text, encoding='utf-8')
            report.append(f"{info['capture_manifest']}: {'rebuilt' if apply else 'would rebuild'} "
                          f'({len(captures)} capture(s))')
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--canon')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    try:
        report = run(args.root, args.apply, args.canon)
    except (live.CaptureError, base.ImportError_) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print('\n'.join(report) if report else 'No unregistered live captures.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
