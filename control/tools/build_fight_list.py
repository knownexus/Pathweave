#!/usr/bin/env python3
"""Build reference/FIGHT_LIST.md, a one-line-per-fight browsing table, from reference/FIGHT_INDEX.md.

The index stays the source of truth; rerun this after adding fights (CI checks the list is current)."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
INDEX = 'reference/FIGHT_INDEX.md'
LIST = 'reference/FIGHT_LIST.md'

HEADER = '''# Pathweave Fight List

**For browsing.** One line per fight, in index order, generated from [`FIGHT_INDEX.md`](FIGHT_INDEX.md) by `control/tools/build_fight_list.py`; do not edit by hand. Use the ID with `/replay`, e.g. `/replay FIGHT-ASC-0012`. Exact start/end lines, outcome and tags are in the index under the same ID.

**Where:** the chapter (`Ch 08`) and/or transcript package and message (`TX-ASC-20261019-003 #0030`) where the fight starts.

| ID | Fight | Kind | Who | Where |
|---|---|---|---|---|
'''


def cell(text: str) -> str:
    return text.replace('|', '/').strip()


def entries(text: str) -> list[dict]:
    out = []
    for block in re.split(r'^(?=## FIGHT-)', text, flags=re.M)[1:]:
        head = re.match(r'## (FIGHT-[A-Z]+-\d{4}) — (.*)', block)
        fields = dict(re.findall(r'^(Kind|Status|Start|Chapter): (.*)$', block, re.M))
        kind_line = fields.get('Kind', '')
        kind = kind_line.split(' · ')[0].strip()
        who = re.search(r'Who: ([^·]*)', kind_line)
        where = []
        chapter = re.search(r'chapters/Chapter_(\w+?)_', fields.get('Chapter', '') or fields.get('Start', ''))
        if chapter:
            where.append(f'Ch {chapter.group(1)}')
        tx = re.match(r'(TX-[A-Z]+-\d{8}-\d{3}) \S+ msg (\d+)', fields.get('Start', ''))
        if tx:
            where.append(f'{tx.group(1)} #{tx.group(2)}')
        title = head.group(2)
        if fields.get('Status', '').startswith('retired'):
            title += ' (retired)'
        out.append({'id': head.group(1), 'title': title, 'kind': kind,
                    'who': who.group(1) if who else '', 'where': ' · '.join(where)})
    return out


def render(root: Path) -> str:
    rows = entries((root / INDEX).read_text(encoding='utf-8'))
    lines = [f"| {r['id']} | {cell(r['title'])} | {cell(r['kind'])} | {cell(r['who'])} | {cell(r['where'])} |" for r in rows]
    return HEADER + '\n'.join(lines) + f'\n\n{len(rows)} fights.\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if the list is out of date')
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    text, path = render(args.root), args.root / LIST
    if args.check:
        if not path.is_file() or path.read_text(encoding='utf-8') != text:
            print(f'FAIL: {LIST} is out of date; run control/tools/build_fight_list.py', file=sys.stderr)
            return 1
        print(f'{LIST} is current.')
        return 0
    path.write_text(text, encoding='utf-8')
    print(f'wrote {LIST} ({text.count(chr(10) + "| FIGHT-")} fights)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
