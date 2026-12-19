#!/usr/bin/env python3
"""Read-only report of what is waiting to reach long-term canon (`00b` §12, `00h`).

For one canon it lists, from the live files only:
- open ledger entries (PENDING/PARTIAL), oldest first, by kind (checkpoints, syncs, coverage repairs);
- checkpoints still PENDING whose own status says every fact is already MERGED: relabel candidates
  for the next sync (`00b` §12 step 9), not new canon work;
- transcript packages still `semantic_index: pending` (run `/index-transcripts`), and packages
  ordered after the saved endpoint's package (not yet checkpointed);
- the last complete sync and how old it is.

Nothing is written. `--json` prints the same data for agents and the plugin's tests.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
OPEN = {'PENDING', 'PARTIAL'}
ID = r'[A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d{8}-\d{3}'
HEADING = re.compile(rf'^(#{{2,3}}) ({ID})(?: — (.*))?\s*$', re.M)
STATUS = re.compile(r'^\*\*Status:\*\*\s*(.*?)\s*$', re.M)
ALREADY_MERGED = re.compile(r'every fact (?:is )?(?:already )?MERGED|no new facts', re.I)
DEFAULT_THRESHOLDS = {'open_checkpoints': 5, 'packages_after_endpoint': 10}


def registry(root: Path) -> tuple[str, dict[str, dict[str, str]]]:
    """primary canon and, per canon, its path and transcript package index (plain-text read, no YAML dependency)."""
    text = (root / 'control/branch_registry.yaml').read_text(encoding='utf-8')
    primary = re.search(r'^primary:\s*(\S+)', text, re.M).group(1)
    canons: dict[str, dict[str, str]] = {}
    for m in re.finditer(r'^  ([A-Z][A-Z0-9_]*):\n((?:    .*\n|\s*\n)*)', text, re.M):
        body = m.group(2)
        path = re.search(r'^    path:\s*(\S+)', body, re.M)
        packages = re.search(r'^      packages:\s*(\S+)', body, re.M)
        if path:
            canons[m.group(1)] = {'path': path.group(1), 'packages': packages.group(1) if packages else ''}
    return primary, canons


def id_date(entry_id: str) -> dt.date | None:
    m = re.search(r'-(\d{4})(\d{2})(\d{2})-\d{3}$', entry_id)
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def label_of(status: str) -> str:
    word = re.match(r'[`*\s]*([A-Za-z_]+)', status)
    return word.group(1).upper() if word else ''


def kind_of(entry_id: str) -> str:
    for needle, kind in (('-CP-', 'checkpoint'), ('-SYNC-', 'sync'), ('-COVERAGE-REPAIR-', 'coverage_repair')):
        if needle in entry_id:
            return kind
    return 'other'


def ledger_entries(text: str) -> list[dict]:
    """Every `## ID — title` / `### ID — title` heading with the first **Status:** line in its section."""
    heads = list(HEADING.finditer(text))
    out = []
    for i, m in enumerate(heads):
        section = text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        nxt = re.search(r'^#{1,3} ', section, re.M)  # stop at the next heading of any kind
        status = STATUS.search(section[:nxt.start()] if nxt else section)
        if not status:
            continue
        raw = status.group(1)
        out.append({'id': m.group(2), 'title': (m.group(3) or '').strip(), 'kind': kind_of(m.group(2)),
                    'label': label_of(raw), 'status': raw})
    return out


def state_lines(text: str) -> dict:
    def line(name: str) -> str | None:
        m = re.search(rf'^\*\*{re.escape(name)}:\*\*\s*(.*)$', text, re.M)
        return m.group(1).strip() if m else None
    def first_id(value: str | None) -> str | None:
        m = re.search(rf'`({ID})`', value or '')
        return m.group(1) if m else None
    endpoint = line('Saved endpoint')
    tx = re.search(r'`(TX-[A-Z0-9-]+-\d{8}-\d{3})` msg (\d+)', endpoint or '')
    return {'current_checkpoint': first_id(line('Current checkpoint')),
            'latest_sync_attempt': first_id(line('Latest sync attempt')),
            'last_complete_sync': first_id(line('Last complete safe-canon sync')),
            'saved_endpoint': f'{tx.group(1)}#{tx.group(2)}' if tx else None}


def packages(text: str) -> list[dict]:
    out = []
    for block in re.split(r'^  - ', text, flags=re.M)[1:]:
        block = re.split(r'\n(?=\S)', block, maxsplit=1)[0]  # stop at the next top-level key
        f: dict[str, str] = {}
        for key, value in re.findall(r'^\s*(order|id|semantic_index):\s*(\S+)', block, re.M):
            f.setdefault(key, value)
        if 'id' in f:
            out.append({'id': f['id'], 'order': int(f.get('order', '0') or 0), 'semantic_index': f.get('semantic_index', '')})
    return out


def status(root: Path, canon: str | None = None, today: dt.date | None = None, thresholds: dict | None = None) -> dict:
    primary, canons = registry(root)
    canon = (canon or primary).upper()
    if canon not in canons:
        raise SystemExit(f'unknown canon {canon}; registered: {", ".join(sorted(canons))}')
    info, today = canons[canon], today or dt.date.today()
    limits = {**DEFAULT_THRESHOLDS, **(thresholds or {})}
    base = root / info['path']
    state = state_lines((base / '00_CURRENT_STATE.md').read_text(encoding='utf-8'))
    entries = ledger_entries((base / '11_LIVE_SESSION_LEDGER.md').read_text(encoding='utf-8'))
    age = lambda i: (today - d).days if (d := id_date(i)) else None
    open_ = [{**e, 'age_days': age(e['id'])} for e in entries if e['label'] in OPEN]
    by_kind = lambda k: [e for e in open_ if e['kind'] == k]
    checkpoints = by_kind('checkpoint')
    relabel = [e['id'] for e in checkpoints if e['label'] == 'PENDING' and ALREADY_MERGED.search(e['status'])]
    pkgs = packages((root / info['packages']).read_text(encoding='utf-8')) if info['packages'] and (root / info['packages']).is_file() else []
    endpoint_tx = (state['saved_endpoint'] or '').split('#')[0]
    endpoint_order = next((p['order'] for p in pkgs if p['id'] == endpoint_tx), None)
    after = [p['id'] for p in pkgs if endpoint_order is not None and p['order'] > endpoint_order]
    unindexed = [p['id'] for p in pkgs if p['semantic_index'] == 'pending']
    needs_merge = [e['id'] for e in checkpoints if e['id'] not in relabel]
    reasons = []
    if len(needs_merge) >= limits['open_checkpoints']:
        reasons.append(f'{len(needs_merge)} checkpoints with facts not yet merged')
    if len(after) >= limits['packages_after_endpoint']:
        reasons.append(f'{len(after)} transcript packages after the saved endpoint')
    if unindexed:
        reasons.append(f'{len(unindexed)} packages awaiting /index-transcripts')
    return {
        'canon': canon,
        **state,
        'last_complete_sync_age_days': age(state['last_complete_sync']) if state['last_complete_sync'] else None,
        'open_checkpoints': [{k: e[k] for k in ('id', 'label', 'age_days', 'title')} for e in checkpoints],
        'relabel_candidates': relabel,
        'checkpoints_needing_merge': needs_merge,
        'open_syncs': [e['id'] for e in by_kind('sync')],
        'open_coverage_repairs': len(by_kind('coverage_repair')),
        'packages_after_endpoint': {'count': len(after), 'ids': after[-10:]} if endpoint_order is not None else None,
        'packages_awaiting_semantic_index': {'count': len(unindexed), 'ids': unindexed[:10]},
        'attention': bool(reasons),
        'reasons': reasons,
    }


def render(s: dict) -> str:
    lines = [f"{s['canon']}: last complete sync {s['last_complete_sync'] or 'none'}"
             + (f" ({s['last_complete_sync_age_days']} days ago)" if s['last_complete_sync_age_days'] is not None else '')
             + f"; latest attempt {s['latest_sync_attempt'] or 'none'}; checkpoint {s['current_checkpoint'] or 'none'}"]
    if s['checkpoints_needing_merge']:
        lines.append(f"checkpoints with unmerged facts ({len(s['checkpoints_needing_merge'])}): " + ', '.join(s['checkpoints_needing_merge']))
    if s['relabel_candidates']:
        lines.append(f"relabel MERGED at the next sync (status says every fact is merged): " + ', '.join(s['relabel_candidates']))
    if s['open_syncs']:
        lines.append(f"PARTIAL sync records ({len(s['open_syncs'])}): " + ', '.join(s['open_syncs']))
    if s['open_coverage_repairs']:
        lines.append(f"coverage repairs waiting for exact sources: {s['open_coverage_repairs']}")
    pa = s['packages_after_endpoint']
    lines.append('packages after the saved endpoint: ' + ('unknown (endpoint package not in the index)' if pa is None else str(pa['count'])))
    lines.append(f"packages awaiting /index-transcripts: {s['packages_awaiting_semantic_index']['count']}")
    lines.append(('ATTENTION: ' + '; '.join(s['reasons'])) if s['attention'] else 'nothing over the thresholds')
    return '\n'.join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--canon')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)
    s = status(args.root, args.canon)
    print(json.dumps(s, indent=2) if args.json else render(s))
    return 0


if __name__ == '__main__':
    sys.exit(main())
