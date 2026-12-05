#!/usr/bin/env python3
"""Warn about character-voice drift in roleplay transcripts.

Reads chat exports (``**You**:`` / ``**ChatGPT**:``) or packaged shards
(``### USER`` / ``### ASSISTANT``) and the canon's voice blocks, then reports
patterns the owner has had to correct by hand:

* ``vex``        a Vex message with the wrong emoji, or an invented one;
* ``cover``      a real name or divine term said aloud in an Order scene (a message
                 within ``--window`` messages of one that uses an Order persona);
* ``lexicon``    a speaker using a phrase their voice block forbids;
* ``profanity``  a speaker who swears too often, or at all when their block says they don't;
* ``repeat``     the same line spoken more than once;
* ``ooc``        owner turns carrying ((...)) corrections (a quality signal).

Every finding is a review prompt, never proof: the script reads text, not
scenes. It exits 0 unless ``--strict`` is given and something was found.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
import json
from pathlib import Path
import re
import sys

VOICE_BLOCKS = 'character_sheets/00_VOICE_BLOCKS.md'

# Order personas (01_Character_Bible.md, Order currentizations; Sis Sis from the 5 Dec 2026 chat).
PERSONAS = {
    'Make Make': 'Phill', 'Stab Stab': 'Umbra', 'Pew Pew': 'Jake', 'Mix Mix': 'Villy',
    'Bonk Bonk': 'Valdemar', 'Plan Plan': 'Gudrun', 'Maze Maze': 'Minaga', 'Sis Sis': 'Clara',
}
# Never said aloud in an Order scene (portrayal_antidrift.md, "Order covers hold in public").
COVER_LEAKS = re.compile(r'\b(Villy|Vilastromoz|Vilas|Malefic Viper|the System|divine|divinity|Primordials?)\b', re.I)

SWEAR = re.compile(r"\b(fuck\w*|shit\w*|bastard\w*|bollocks|damn\w*|arsehole\w*|piss(?:ed|ing)?)\b", re.I)
ROLE = re.compile(r'^(?:\*\*(You|User|ChatGPT|Assistant)\*\*:|### (USER|ASSISTANT))[ \t]*$', re.M)
USER_ROLES = {'You', 'User', 'USER'}
HEADER_START = re.compile(r'#(\d+)[–-]#\d+ of \d+')
SPOKEN = re.compile(r'^(?!>)\s*\**([A-Z][\w\'-]*(?: [A-Z][\w\'-]*)?)\**:\**\s+(.+)$')
VEX = re.compile(r'^>\s*(?:(\S+)\s+)?\*\*([^*:]+):\*\*\s*(.*)$')
OOC = re.compile(r'\(\((.+?)\)\)', re.S)


@dataclass
class Line:
    msg: int
    speaker: str      # real name (personas resolved)
    said_as: str      # name as written
    text: str
    vex: str | None   # emoji, '' for an unmarked Vex line, None for spoken dialogue


@dataclass
class Voice:
    emoji: str | None = None
    no_emoji: bool = False
    swears: bool = True
    banned: list[str] = field(default_factory=list)


def read_messages(paths: list[Path]) -> list[tuple[int, bool, str]]:
    """(number, is_owner, text) for every message, in file order."""
    out: list[tuple[int, bool, str]] = []
    for path in paths:
        text = path.read_text(encoding='utf-8')
        header = HEADER_START.search(text[:2000])
        n = int(header.group(1)) if header else (out[-1][0] + 1 if out else 1)
        marks = list(ROLE.finditer(text))
        for i, m in enumerate(marks):
            body = text[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(text)]
            body = re.sub(r'\n---\s*$', '', body.strip()).strip()
            out.append((n, (m.group(1) or m.group(2)) in USER_ROLES, body))
            n += 1
    return out


def parse_voices(text: str) -> dict[str, Voice]:
    voices: dict[str, Voice] = {}
    for m in re.finditer(r'^## VOICE: (.+?)\s*$(.*?)(?=^#{1,2} |\Z)', text, re.M | re.S):
        name, body = m.group(1).strip(), m.group(2)
        v = Voice()
        ident = re.search(r'^- \*\*identity:\*\*(.*)$', body, re.M)
        if ident:
            line = ident.group(1)
            if re.search(r'no Vex icon', line, re.I):
                v.no_emoji = True
            else:
                e = re.search(r'Vex \**([^\s*()|,;]+)', line)
                if e:
                    v.emoji = e.group(1).rstrip('.')
        lex = re.search(r'^- \*\*lexicon-:\*\*(.*)$', body, re.M)
        if lex:
            v.swears = not re.search(r'\bprofanity\b', lex.group(1), re.I)
            v.banned = [q for q in re.findall(r'"([^"]{2,60})"', lex.group(1))]
        voices[name] = v
    return voices


def dialogue(messages: list[tuple[int, bool, str]]) -> list[Line]:
    lines: list[Line] = []
    for n, owner, body in messages:
        if owner:
            continue
        for raw in body.splitlines():
            raw = raw.strip()
            v = VEX.match(raw)
            if v:
                said = v.group(2).strip()
                lines.append(Line(n, PERSONAS.get(said, said), said, v.group(3), v.group(1) or ''))
                continue
            s = SPOKEN.match(raw)
            if s and not s.group(1).lower().startswith(('note', 'system')):
                said = s.group(1)
                lines.append(Line(n, PERSONAS.get(said, said), said, s.group(2), None))
    return lines


def lint(messages, voices, *, swear_ratio=0.25, min_lines=10, window=16, repeat_words=6):
    findings: list[dict] = []
    def add(kind, msg, speaker, detail):
        findings.append({'check': kind, 'msg': msg, 'speaker': speaker, 'detail': detail})

    lines = dialogue(messages)
    # A scene counts as an Order scene from a message that uses a persona until
    # `window` messages pass without one: restaurant chatter rarely repeats the covers.
    marks = [n for n, _, body in messages if any(p in body for p in PERSONAS)]
    def order_scene(n):
        return any(0 <= n - m <= window for m in marks)

    for ln in lines:
        voice = voices.get(ln.speaker)
        if ln.vex is not None and voice:
            if voice.emoji and ln.vex != voice.emoji:
                add('vex', ln.msg, ln.speaker, f'{ln.vex or "no emoji"} for {ln.said_as}; voice block says {voice.emoji}')
            elif voice.no_emoji and ln.vex:
                add('vex', ln.msg, ln.speaker, f'{ln.vex} for {ln.said_as}; no Vex emoji is established')
        if ln.vex is None and order_scene(ln.msg):
            for m in COVER_LEAKS.finditer(ln.text):
                add('cover', ln.msg, ln.speaker, f'"{m.group(0)}" said aloud in a scene using Order covers')
        if voice:
            for phrase in voice.banned:
                if re.search(r'(?<!\w)' + re.escape(phrase) + r'(?!\w)', ln.text, re.I):
                    add('lexicon', ln.msg, ln.speaker, f'uses "{phrase}" (voice block lexicon-)')
            if not voice.swears and SWEAR.search(ln.text):
                add('profanity', ln.msg, ln.speaker, f'swears ("{SWEAR.search(ln.text).group(0)}"); voice block says no profanity')

    per_speaker: dict[str, list[Line]] = defaultdict(list)
    for ln in lines:
        per_speaker[ln.speaker].append(ln)
    for speaker, said in sorted(per_speaker.items()):
        voice = voices.get(speaker)
        if voice and not voice.swears:
            continue
        sworn = [ln for ln in said if SWEAR.search(ln.text)]
        if len(said) >= min_lines and len(sworn) / len(said) > swear_ratio:
            add('profanity', sworn[0].msg, speaker,
                f'{len(sworn)} of {len(said)} lines swear ({len(sworn) / len(said):.0%}; threshold {swear_ratio:.0%})')

    seen: dict[tuple[str, str], list[int]] = defaultdict(list)
    for ln in lines:
        key = re.sub(r'[^\w ]', '', ln.text.lower()).strip()
        if len(key.split()) >= repeat_words:
            seen[(ln.speaker, key)].append(ln.msg)
    for (speaker, _), msgs in seen.items():
        if len(set(msgs)) > 1:
            text = next(ln.text for ln in lines if ln.speaker == speaker and ln.msg == msgs[0]
                        and re.sub(r'[^\w ]', '', ln.text.lower()).strip() == _)
            add('repeat', msgs[1], speaker, f'"{text}" also at #{msgs[0]}')

    for n, owner, body in messages:
        if owner:
            notes = [re.sub(r'\s+', ' ', o).strip() for o in OOC.findall(body)]
            if notes:
                add('ooc', n, 'owner', ' | '.join(notes)[:200])
    return findings, Counter(ln.speaker for ln in lines)


def collect(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for t in targets:
        p = Path(t)
        files.extend(sorted(f for f in p.glob('*.md') if f.name != 'README.md') if p.is_dir() else [p])
    return files


def groups(files: list[Path]) -> dict[str, list[Path]]:
    """Split files into chats: the parts of one export (``…_part-NNN-of-NNN.md``), or the shards of one package, belong together."""
    out: dict[str, list[Path]] = {}
    for f in files:
        m = re.match(r'(.+)_part-\d+-of-\d+\.md$', f.name)
        key = m.group(1) if m else f.parent.name if f.name.startswith('shard-') else f.stem
        out.setdefault(key, []).append(f)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('paths', nargs='+', help='transcript files or directories, read in order as one chat')
    parser.add_argument('--canon-path', default='canons/ASCENDANT', help='canon folder holding the voice blocks')
    parser.add_argument('--root', default='.', help='repository root')
    parser.add_argument('--swear-ratio', type=float, default=0.25)
    parser.add_argument('--window', type=int, default=16, help='messages an Order scene lasts after a persona is used')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--strict', action='store_true', help='exit 1 when anything other than ooc is found')
    args = parser.parse_args(argv)

    voices = parse_voices((Path(args.root) / args.canon_path / VOICE_BLOCKS).read_text(encoding='utf-8'))
    report, failed = [], False
    for name, files in groups(collect(args.paths)).items():
        findings, counts = lint(read_messages(files), voices, swear_ratio=args.swear_ratio, window=args.window)
        failed |= any(f['check'] != 'ooc' for f in findings)
        report.append({'chat': name, 'files': [str(f) for f in files], 'findings': findings, 'lines': dict(counts)})
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        for chat in report:
            by_kind = Counter(f['check'] for f in chat['findings'])
            top = sorted(chat['lines'].items(), key=lambda kv: -kv[1])[:8]
            print(f"## {chat['chat']} ({len(chat['files'])} file(s))")
            print('lines by speaker: ' + ', '.join(f'{k} {v}' for k, v in top))
            for f in chat['findings']:
                print(f"{f['check']:9} #{f['msg']:<5} {f['speaker']}: {f['detail']}")
            print('summary: ' + (', '.join(f'{k} {v}' for k, v in sorted(by_kind.items())) or 'no findings') + '\n')
        if not report:
            print('no transcripts found')
    return 1 if args.strict and failed else 0


if __name__ == '__main__':
    sys.exit(main())
