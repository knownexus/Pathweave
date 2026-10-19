#!/usr/bin/env python3
"""Squash Pathweave main's one-file commit runs into one commit per logical operation.

  plan     group the first-parent history of --ref into operations and write
           squash_map.json (exact commit messages) plus REVIEW.md (readable table).
           Titles and grouping fixes come from overrides.txt.
  rewrite  build the squashed history from squash_map.json with git commit-tree,
           then one final commit recording the old -> new map. Nothing is checked
           out or pushed; prints the new head.
  verify   check a rewritten head against the map and the original history.

Every squashed commit reuses the exact tree of its group's last original commit, so
file contents cannot change. Original IDs stay reachable through the archive tag and
are listed in each commit's Squashed-From trailers.

overrides.txt lines (12-character prefixes of original commit IDs):
  title <first-sha12> <title>     title for the group starting at that commit
  split <sha12>                   start a new group at that commit
  join  <sha12>                   merge the group starting at that commit into the previous one
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GAP_SECONDS = 10 * 60
SCAFFOLD_SECONDS = 60 * 60
ARCHIVE_TAG = 'archive/pre-squash-20261019'
MAP_PATH = 'history/PRE_SQUASH_COMMIT_MAP.md'
README = 'control/00_README_INDEX.md'
README_LINE = ('- Commit IDs from before the 2026-10-19 history squash resolve through tag '
               f'`{ARCHIVE_TAG}`; see `{MAP_PATH}`.\n')
CANON_DIRS = {'ASCENDANT': 'ASCENDANT', 'ALT': 'ASCENDANT', 'ROOT': 'ROOT', 'MAIN': 'ROOT'}
TITLE_RE = re.compile(r'^(ASCENDANT|ROOT|repo) (checkpoint|sync|transcript|canon|reference|rules|tooling|migration)( [A-Z][A-Z0-9-]*)?: \S')
ID_RE = re.compile(r'\b(?:(?:ALT|MAIN|ASC|ROOT)-(?:[A-Z]+-)+\d{8}-\d{3,6}|TX-[A-Z]+-\d{8}-\d{3}|'
                   r'CAP-[A-Z]+-\d{8}-\d{6}|GAP-[A-Z]+-\d{8}-\d{3})\b')
MAX_CHANGE_LINES = 30


class SquashError(Exception):
    pass


def git(*args: str, env: dict | None = None, data: bytes | None = None) -> str:
    result = subprocess.run(['git', *args], cwd=ROOT, input=data, capture_output=True,
                            env={**os.environ, **(env or {})})
    if result.returncode:
        raise SquashError(f"git {' '.join(args)}: {result.stderr.decode(errors='replace').strip()}")
    return result.stdout.decode('utf-8', errors='replace')


# History ----------------------------------------------------------------------

def load_commits(ref: str) -> list[dict]:
    fmt = '%x00%H%x1f%T%x1f%an%x1f%ae%x1f%aI%x1f%cn%x1f%ce%x1f%cI%x1f%s'
    raw = git('log', ref, '--reverse', '--first-parent', f'--format={fmt}', '--name-status', '--no-renames')
    commits = []
    for block in raw.split('\x00')[1:]:
        head, _, rest = block.partition('\n')
        sha, tree, an, ae, ad, cn, ce, cd, subject = head.split('\x1f')
        files = [line.split('\t') for line in rest.splitlines() if '\t' in line]
        canons = {CANON_DIRS[f[-1].split('/')[1]] for f in files
                  if f[-1].startswith('canons/') and f[-1].split('/')[1] in CANON_DIRS}
        commits.append(dict(sha=sha, tree=tree, author=(an, ae), author_date=ad, committer=(cn, ce),
                            committer_date=cd, subject=subject, files=files, canons=canons))
    return commits


def scaffolding_blocked(commits: list[dict]) -> set[int]:
    """Indexes that may not start a group: inside the life of a .github file added and deleted
    again within SCAFFOLD_SECONDS (a one-shot runner). Longer-lived files were real history."""
    added_at, blocked = {}, set()
    for i, c in enumerate(commits):
        for status, *paths in c['files']:
            path = paths[-1]
            if not path.startswith('.github/'):
                continue
            if status == 'A':
                added_at[path] = i
            elif status == 'D' and path in added_at:
                start = added_at.pop(path)
                if stamp(c) - stamp(commits[start]) <= SCAFFOLD_SECONDS:
                    blocked |= set(range(start + 1, i + 1))
    return blocked


def stamp(commit: dict) -> float:
    return dt.datetime.fromisoformat(commit['committer_date']).timestamp()


def read_overrides(path: Path) -> tuple[dict[str, str], set[str], set[str]]:
    titles, splits, joins = {}, set(), set()
    if path.is_file():
        for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip() or line.startswith('#'):
                continue
            kind, _, rest = line.partition(' ')
            key, _, value = rest.strip().partition(' ')
            if kind == 'title' and value:
                titles[key] = value.strip()
            elif kind == 'split':
                splits.add(key)
            elif kind == 'join':
                joins.add(key)
            else:
                raise SquashError(f'{path.name}:{n}: cannot parse {line!r}')
    return titles, splits, joins


def group_commits(commits: list[dict], splits: set[str], joins: set[str]) -> list[list[dict]]:
    blocked = scaffolding_blocked(commits)
    groups: list[list[dict]] = []
    for i, c in enumerate(commits):
        key = c['sha'][:12]
        if not groups:
            groups.append([c])
            continue
        prev = groups[-1][-1]
        group_canons = set().union(*(g['canons'] for g in groups[-1]))
        new = stamp(c) - stamp(prev) > GAP_SECONDS or (c['canons'] and group_canons and not c['canons'] & group_canons)
        if i in blocked:
            new = False
        if key in splits:
            new = True
        if key in joins:
            new = False
        if new:
            groups.append([c])
        else:
            groups[-1].append(c)
    # A group whose net change is empty (pure scaffolding round-trip) folds into its neighbour.
    merged: list[list[dict]] = []
    for g in groups:
        before = merged[-1][-1]['tree'] if merged else None
        if merged and g[-1]['tree'] == before:
            merged[-1].extend(g)
        else:
            merged.append(g)
    return merged


# Messages ---------------------------------------------------------------------

def draft_title(group: list[dict]) -> str:
    canons = set().union(*(c['canons'] for c in group))
    scope = canons.pop() if len(canons) == 1 else 'repo'
    text = ' '.join(c['subject'] for c in group).lower()
    paths = [f[-1] for c in group for f in c['files']]
    if any(p.startswith(('.github/', 'control/tools/')) for p in paths) and not canons:
        kind = 'tooling'
    elif re.search(r'\bsync|merge', text):
        kind = 'sync'
    elif re.search(r'checkpoint|\bcp\d', text):
        kind = 'checkpoint'
    elif re.search(r'transcript|spool|\bpart ?\d|capture|\bgap\b', text):
        kind = 'transcript'
    elif all(p.startswith('control/') for p in paths):
        kind = 'rules'
    elif re.search(r'index|callback|reference|dossier|provenance', text):
        kind = 'reference'
    else:
        kind = 'canon'
    summary = re.sub(r'^(ASCENDANT|ROOT|ALT|MAIN|canon\([a-z]+\))[:\s]+', '', group[-1]['subject'], flags=re.I)
    return f'{scope} {kind}: {summary[0].lower() + summary[1:] if summary else "update"}'[:72]


def net_changes(before: str | None, after: str) -> list[str]:
    if before is None:
        out = git('ls-tree', '-r', '--name-only', after)
        return [f'A\t{p}' for p in out.splitlines()]
    return git('diff', '--name-status', '--no-renames', before, after).splitlines()


def changes_block(lines: list[str]) -> list[str]:
    if len(lines) <= MAX_CHANGE_LINES:
        return [f'  {line.replace(chr(9), " ")}' for line in lines]
    by_dir = collections.Counter()
    for line in lines:
        status, path = line.split('\t', 1)
        parts = path.split('/')
        by_dir[(status, '/'.join(parts[:3]) + ('/' if len(parts) > 3 else ''))] += 1
    return [f'  {status} {d} ({n} file{"s" if n != 1 else ""})' for (status, d), n in sorted(by_dir.items(), key=lambda kv: kv[0][1])]


def ledger_ids(before: str | None, after: str) -> set[str]:
    """IDs of the ledger entries (## ALT-CP-..., ## ALT-SYNC-...) a group added or retitled."""
    if before is None:
        return set()
    diff = git('diff', '-U0', before, after, '--', '*11_LIVE_SESSION_LEDGER.md')
    return {m for line in diff.splitlines() if re.match(r'^\+#{2,4} ', line) for m in ID_RE.findall(line)}


def build_message(title: str, group: list[dict], changes: list[str], extra_ids: set[str]) -> str:
    ids = sorted(extra_ids | {m for c in group for m in ID_RE.findall(c['subject'] + ' ' + ' '.join(f[-1] for f in c['files']))})
    lines = [title, '']
    if ids:
        lines += [f"IDs: {', '.join(ids)}", '']
    lines += ['Changes:', *changes_block(changes), '']
    lines += [f"Squashed-From: {c['sha']} {c['subject']}" for c in group]
    main_email = collections.Counter(c['author'][1] for c in group).most_common(1)[0][0]
    coauthors = {c['author'] for c in group if c['author'][1] != main_email}
    lines += [f'Co-authored-by: {n} <{e}>' for n, e in sorted(coauthors)]
    return '\n'.join(lines) + '\n'


# Commands ---------------------------------------------------------------------

def plan(ref: str) -> None:
    commits = load_commits(ref)
    titles, splits, joins = read_overrides(HERE / 'overrides.txt')
    groups = group_commits(commits, splits, joins)
    entries, before = [], None
    for n, group in enumerate(groups, 1):
        last = group[-1]
        key = group[0]['sha'][:12]
        title = titles.get(key) or draft_title(group)
        author = collections.Counter(c['author'] for c in group).most_common(1)[0][0]
        changes = net_changes(before, last['tree'])
        entries.append(dict(group=n, first=key, reviewed=key in titles, title=title,
                            author=list(author), author_date=last['author_date'],
                            committer=list(last['committer']), committer_date=last['committer_date'],
                            tree=last['tree'], commits=[c['sha'] for c in group],
                            message=build_message(title, group, changes, ledger_ids(before, last['tree']))))
        before = last['tree']
    data = dict(ref=ref, head=commits[-1]['sha'], commit_count=len(commits), groups=entries)
    (HERE / 'squash_map.json').write_text(json.dumps(data, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    by_sha = {c['sha']: c for c in commits}
    rows = ['# Proposed squashed history', '',
            f"`{ref}` at `{commits[-1]['sha'][:12]}`: **{len(commits)} commits → {len(entries)} operations** "
            '(plus one final commit recording the map).', '',
            '| # | Date | Title | Was |', '|---:|---|---|---|']
    for e in entries:
        subjects = '<br>'.join(by_sha[s]['subject'].replace('|', '\\|')[:90] for s in e['commits'][:6])
        if len(e['commits']) > 6:
            subjects += f"<br>… {len(e['commits']) - 6} more"
        mark = '' if e['reviewed'] else ' ⚠️'
        rows.append(f"| {e['group']} | {e['committer_date'][:16].replace('T', ' ')} | "
                    f"**{e['title'].replace('|', '/')}**{mark} | {len(e['commits'])}: {subjects} |")
    (HERE / 'REVIEW.md').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    unreviewed = sum(not e['reviewed'] for e in entries)
    bad = [e['title'] for e in entries if not TITLE_RE.match(e['title']) or len(e['title']) > 72]
    print(f"{len(commits)} commits -> {len(entries)} groups; {unreviewed} drafted title(s); "
          f"{len(bad)} title(s) off-convention")
    for title in bad:
        print(f'  off-convention: {title}')


def load_map() -> dict:
    return json.loads((HERE / 'squash_map.json').read_text(encoding='utf-8'))


def final_tree(base_tree: str, mapping: list[tuple[str, str, str]]) -> str:
    """base tree + the commit map, this tool and its inputs, and one README line."""
    index = HERE / '.squash_index'
    env = {'GIT_INDEX_FILE': str(index)}
    try:
        git('read-tree', base_tree, env=env)
        rows = ['# Pre-squash commit map', '',
                f'On 2026-10-19 `main` was rewritten from one-file commit runs into one commit per operation '
                f'(`history/squash_20261019/`). The original history is kept at tag `{ARCHIVE_TAG}`; '
                'every original ID still resolves there.', '',
                'Sorted by original ID. `git log --grep=<original id>` on `main` also finds the replacement.', '',
                '| Original | New | Original subject |', '|---|---|---|']
        rows += [f'| `{old}` | `{new[:12]}` | {subject.replace("|", "/")} |' for old, new, subject in sorted(mapping)]
        files = {MAP_PATH: ('\n'.join(rows) + '\n').encode('utf-8')}
        for name in ('squash_history.py', 'overrides.txt', 'squash_map.json', 'REVIEW.md'):
            files[f'history/squash_20261019/{name}'] = (HERE / name).read_bytes()
        readme = git('show', f'{base_tree}:{README}')
        anchor = '## '
        if README_LINE not in readme:
            readme = readme.replace('\n\n' + anchor, '\n\n' + README_LINE + '\n' + anchor, 1)
        files[README] = readme.encode('utf-8')
        for path, data in files.items():
            mode = '100755' if path.endswith('.py') else '100644'
            blob = git('hash-object', '-w', '--stdin', data=data).strip()
            git('update-index', '--add', '--cacheinfo', f'{mode},{blob},{path}', env=env)
        return git('write-tree', env=env).strip()
    finally:
        index.unlink(missing_ok=True)


def rewrite() -> None:
    data = load_map()
    parent, mapping = None, []
    subjects = {c['sha']: c['subject'] for c in load_commits(data['head'])}
    for e in data['groups']:
        env = {'GIT_AUTHOR_NAME': e['author'][0], 'GIT_AUTHOR_EMAIL': e['author'][1],
               'GIT_AUTHOR_DATE': e['author_date'], 'GIT_COMMITTER_NAME': e['committer'][0],
               'GIT_COMMITTER_EMAIL': e['committer'][1], 'GIT_COMMITTER_DATE': e['committer_date']}
        args = ['commit-tree', e['tree'], '-F', '-'] + (['-p', parent] if parent else [])
        parent = git(*args, env=env, data=e['message'].encode('utf-8')).strip()
        mapping += [(old, parent, subjects[old]) for old in e['commits']]
    tree = final_tree(data['groups'][-1]['tree'], mapping)
    message = ('repo migration: record pre-squash commit map\n\n'
               f'Original commit IDs resolve through tag {ARCHIVE_TAG}.\n\nChanges:\n'
               f'  A {MAP_PATH}\n  A history/squash_20261019/ (tool, overrides, map, review table)\n'
               f'  M {README}\n')
    head = git('commit-tree', tree, '-p', parent, '-F', '-', data=message.encode('utf-8')).strip()
    print(head)


def verify(new_head: str) -> None:
    data = load_map()
    problems = []
    chain = git('rev-list', '--first-parent', '--reverse', new_head).split()
    if len(chain) != len(data['groups']) + 1:
        problems.append(f"expected {len(data['groups']) + 1} commits, found {len(chain)}")
    seen = collections.Counter()
    for sha, e in zip(chain, data['groups']):
        if git('rev-parse', f'{sha}^{{tree}}').strip() != e['tree']:
            problems.append(f"group {e['group']}: tree differs from original {e['commits'][-1][:12]}")
        body = git('log', '-1', '--format=%B', sha)
        seen.update(re.findall(r'^Squashed-From: ([0-9a-f]{40}) ', body, re.M))
        if not TITLE_RE.match(body.splitlines()[0]):
            problems.append(f'group {e["group"]}: title off-convention')
    originals = [c['sha'] for c in load_commits(data['head'])]
    if sorted(seen) != sorted(originals) or any(n != 1 for n in seen.values()):
        problems.append('Squashed-From trailers do not list every original commit exactly once')
    extra = git('diff', '--name-only', data['head'], new_head).split()
    allowed = {MAP_PATH, README} | {f'history/squash_20261019/{n}' for n in
                                     ('squash_history.py', 'overrides.txt', 'squash_map.json', 'REVIEW.md')}
    if set(extra) - allowed:
        problems.append(f'final tree differs from original head beyond the map files: {sorted(set(extra) - allowed)}')
    for line in problems:
        print(f'FAIL: {line}')
    print(f"{'FAILED' if problems else 'OK'}: {len(chain)} commits; {len(originals)} originals each listed once"
          if not problems else f'{len(problems)} problem(s)')
    if problems:
        sys.exit(1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='cmd', required=True)
    sub.add_parser('plan').add_argument('--ref', default='origin/main')
    sub.add_parser('rewrite')
    sub.add_parser('verify').add_argument('head')
    args = parser.parse_args()
    try:
        if args.cmd == 'plan':
            plan(args.ref)
        elif args.cmd == 'rewrite':
            rewrite()
        else:
            verify(args.head)
    except SquashError as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
