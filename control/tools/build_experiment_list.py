#!/usr/bin/env python3
"""Build reference/EXPERIMENT_LIST.md, a one-line-per-entry browsing table, from reference/EXPERIMENT_INDEX.md.

The index stays the source of truth; rerun this after adding entries (CI checks the list is current)."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
INDEX = 'reference/EXPERIMENT_INDEX.md'
LIST = 'reference/EXPERIMENT_LIST.md'

HEADER = '''# Pathweave Experiment List

**For browsing.** One line per experiment, test, demonstration, research thread, simulation, assessment or proposal, in index order, generated from [`EXPERIMENT_INDEX.md`](EXPERIMENT_INDEX.md) by `control/tools/build_experiment_list.py`; do not edit by hand. Use the ID with `/replay`, e.g. `/replay EXP-ASC-0069`. Exact start/end lines, question, result and tags are in the index under the same ID. Fights are in [`FIGHT_LIST.md`](FIGHT_LIST.md).

**Where:** the chapter (`Ch 08`) and/or transcript package and message (`TX-ASC-20261019-003 #0030`) where it starts; `LSS-013` marks an export not yet packaged.

| ID | Event | Kind | Status | Who | Where |
|---|---|---|---|---|---|
'''


def cell(text: str) -> str:
    return text.replace('|', '/').strip()


def entries(text: str) -> list[dict]:
    out = []
    for block in re.split(r'^(?=## EXP-)', text, flags=re.M)[1:]:
        head = re.match(r'## (EXP-[A-Z]+-\d{4}) — (.*)', block)
        kind_line = (re.search(r'^Kind: (.*)$', block, re.M) or [None, ''])[1]
        parts = dict(p.split(': ', 1) for p in kind_line.split(' · ') if ': ' in p)
        kind = kind_line.split(' · ')[0].strip()
        where = []
        chapter = re.search(r'^Chapter: chapters/Chapter_(\w+?)_', block, re.M)
        if chapter:
            where.append(f'Ch {chapter.group(1)}')
        tx = re.search(r'^Start: (TX-[A-Z]+-\d{8}-\d{3}) \S+ msg (\d+)', block, re.M)
        if tx:
            where.append(f'{tx.group(1)} #{tx.group(2)}')
        lss = re.search(r'^Source export: .*? — (LSS-\d+)', block, re.M)
        if lss:
            where.append(lss.group(1))
        pkg = re.search(r'^Source: .*?(TX-[A-Z]+-\d{8}-\d{3})', block, re.M)
        if not where and pkg:
            where.append(pkg.group(1))
        title = head.group(2)
        status = parts.get('Status', '')
        if status.startswith('retired'):
            title += ' (retired)'
        out.append({'id': head.group(1), 'title': title, 'kind': kind, 'status': status,
                    'who': parts.get('Who', ''), 'where': ' · '.join(where)})
    return out


def render(root: Path) -> str:
    rows = entries((root / INDEX).read_text(encoding='utf-8'))
    lines = [f"| {r['id']} | {cell(r['title'])} | {cell(r['kind'])} | {cell(r['status'])} | {cell(r['who'])} | {cell(r['where'])} |" for r in rows]
    return HEADER + '\n'.join(lines) + f'\n\n{len(rows)} entries.\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if the list is out of date')
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    text, path = render(args.root), args.root / LIST
    if args.check:
        if not path.is_file() or path.read_text(encoding='utf-8') != text:
            print(f'FAIL: {LIST} is out of date; run control/tools/build_experiment_list.py', file=sys.stderr)
            return 1
        print(f'{LIST} is current.')
        return 0
    path.write_text(text, encoding='utf-8')
    print(f'wrote {LIST} ({text.count(chr(10) + "| EXP-")} entries)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
