from pathlib import Path
import re
import subprocess

TARGET = Path('canons/ASCENDANT/02_Phill_Stat_Sheet.md')
SCRIPT = Path('.github/scripts/format_phill_stat_sheet_20261015.py')
WORKFLOW = Path('.github/workflows/format_phill_stat_sheet_20261015.yml')
TRIGGER = Path('.github/phill_stat_format_trigger.txt')
EXPECTED_BLOB = '86f0242bee3e76f87ce6f7dea040b86e4c9f9326'


def git_blob(path: Path) -> str:
    return subprocess.check_output(['git', 'hash-object', str(path)], text=True).strip()


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f'Missing expected formatting anchor: {label}')
    return text.replace(old, new, 1)


def split_semicolon_line(text: str, label: str) -> str:
    prefix = f'**{label}:** '
    lines = text.splitlines()
    hits = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f'Expected exactly one line for {label!r}, found {len(hits)}')
    i = hits[0]
    rest = lines[i][len(prefix):]
    items = rest.split('; ')
    if len(items) < 2:
        raise SystemExit(f'Expected semicolon-separated content for {label!r}')
    repl = [f'**{label}:**', ''] + [f'- {item}' for item in items]
    lines[i:i+1] = repl
    return '\n'.join(lines) + ('\n' if text.endswith('\n') else '')


if git_blob(TARGET) != EXPECTED_BLOB:
    raise SystemExit('Phill stat sheet blob changed from grounded source; refusing stale formatting rewrite.')

text = TARGET.read_text(encoding='utf-8')
original = text

nav_anchor = (
    'Where sources disagree on an intermediate value, the disagreement is noted rather than silently resolved. '
    'The original Current Skill Sheet remains authoritative for the explicit values it established at its endpoint; '
    '**later verified live-canon checkpoints/syncs override it only for facts that changed afterward. Section 1 below is the reconciled current state.**\n\n'
    '---'
)
nav = (
    'Where sources disagree on an intermediate value, the disagreement is noted rather than silently resolved. '
    'The original Current Skill Sheet remains authoritative for the explicit values it established at its endpoint; '
    '**later verified live-canon checkpoints/syncs override it only for facts that changed afterward. Section 1 below is the reconciled current state.**\n\n'
    '## Quick navigation\n\n'
    '- [Current mechanical state](#section-1--current-mechanical-state-live-canon)\n'
    '  - [Identity and progression](#11-identity-and-progression)\n'
    '  - [Attributes and resources](#12-attributes-last-exact-quantified-pre-timeskip-snapshot)\n'
    '  - [Transcendent abilities](#13-transcendent-abilities-confirmed-count-9--precognative-analysis-sixth-wounds-the-soul-remembers-seventh-instincts-of-the-unwritten-hunt-eighth-stride-through-cause-and-connection-ninth)\n'
    '  - [Class skills](#14-class-skills--relentless-hunter-of-desolation)\n'
    '  - [Profession skills](#15-profession-skills--crafter-of-worthy-prey)\n'
    '  - [Titles](#16-titles)\n'
    '  - [Bloodline](#17-bloodline)\n'
    '  - [Divine and Covenant relationships](#18-divine-relationship--aeon-clok)\n'
    '  - [Equipment](#19-equipment--current-state)\n'
    '  - [Companions](#110-companions)\n'
    '  - [Known weaknesses / limitations](#111-known-weaknesses--limitations)\n'
    '- [Chronological progression log](#section-2--chronological-progression-log)\n\n'
    '---'
)
text = must_replace(text, nav_anchor, nav, 'quick navigation insertion')

for label in (
    'Persistent equipment-derived attributes (last explicitly confirmed; not revoked during the timeskip)',
    'Pre-timeskip equipment-included effective state',
    'Resource pools',
    'Active percentage stack after the Aeon True Blessing',
):
    text = split_semicolon_line(text, label)

text = must_replace(
    text,
    'Per-level progression used to reconcile this total: Relentless Hunter of Desolation (+60 Per/+40 Agi/+35 Str/+30 End/+25 Int/+25 Wis/+20 Will, +50 Free Points/level); Crafter of Worthy Prey (+45 Wis/+40 Int/+35 Per/+30 Will/+25 Str/+20 Tough, +35 Free Points/level); Human (C) (+18 all, +45 Free Points/level).',
    '**Per-level progression used to reconcile this total:**\n\n- Relentless Hunter of Desolation (+60 Per/+40 Agi/+35 Str/+30 End/+25 Int/+25 Wis/+20 Will, +50 Free Points/level)\n- Crafter of Worthy Prey (+45 Wis/+40 Int/+35 Per/+30 Will/+25 Str/+20 Tough, +35 Free Points/level)\n- Human (C) (+18 all, +45 Free Points/level).',
    'per-level progression formatting',
)

text = must_replace(text, '## ALT Current Mechanical Update — ALT-SYNC-20261010-009', '#### ALT Current Mechanical Update — ALT-SYNC-20261010-009', 'ALT current mechanical update heading')

sec_start = text.index('### 1.3 Transcendent abilities')
sec_end = text.index('### 1.4 Class skills — Relentless Hunter of Desolation')
sec = text[sec_start:sec_end]
ability_pattern = re.compile(r'^- \*\*(\[[^\n]+?\])\*\* — TRANSCENDENT\. (.*?)(?=\n- \*\*\[[^\n]+?\]\*\* — TRANSCENDENT\.|\n\*\*Note:\*\*|\n### ALT-SYNC-|\Z)', re.M | re.S)
abilities = ability_pattern.findall(sec)
if len(abilities) != 9:
    raise SystemExit(f'Expected 9 Transcendent ability entries, found {len(abilities)}')
sec = ability_pattern.sub(lambda m: f'#### {m.group(1)}\n\n**Rarity:** TRANSCENDENT\n\n{m.group(2).strip()}\n', sec)


def subsectionize_named_bullets(block: str) -> str:
    pat = re.compile(r'^- \*\*([^\n*]+?):\*\* (.*)$', re.M)
    return pat.sub(lambda m: f'#### {m.group(1)}\n\n{m.group(2)}', block)

s1 = sec.index('### ALT-SYNC-20261003-002 — current demonstrated technique clarifications')
s2 = sec.index('### ALT-SYNC-20261004-003 — current demonstrated technique clarifications')
first = sec[s1:s2]
second = sec[s2:]
first_new = subsectionize_named_bullets(first)
second_new = subsectionize_named_bullets(second)
if first_new == first or second_new == second:
    raise SystemExit('Technique clarification subsection conversion did not change both blocks as expected.')
sec = sec[:s1] + first_new + second_new
text = text[:sec_start] + sec + text[sec_end:]

text = must_replace(text, "| [Bearer of the Unworn] | No attributes. Improves clarity when perceiving Phill's own equipment/attunement/ownership/set-synergy/attribute-grant relationships; Phill-established quasi-Soulbound equipment relations resist accidental disruption more, without bypassing equipment caps or legitimate deliberate severance. |\n\n| [Elves] |", "| [Bearer of the Unworn] | No attributes. Improves clarity when perceiving Phill's own equipment/attunement/ownership/set-synergy/attribute-grant relationships; Phill-established quasi-Soulbound equipment relations resist accidental disruption more, without bypassing equipment caps or legitimate deliberate severance. |\n| [Elves] |", '[Elves] title-table row')

text = must_replace(text, '### 1.7 Bloodline\n\n**[Sovereign of the Hunt]**', '### 1.7 Bloodline\n\n#### Core Bloodline\n\n**[Sovereign of the Hunt]**', 'Bloodline core heading')
text = must_replace(text, '\n**Newly confirmed, post-original-skill-sheet (Ch. 48, new canon):** the Bloodline demonstrated', '\n#### Historical-continuity / play-state adaptations\n\n**Newly confirmed, post-original-skill-sheet (Ch. 48, new canon):** the Bloodline demonstrated', 'Bloodline historical-continuity heading')
text = must_replace(text, '\n**Post-Sim-Jake empathy safeguard — current:**', '\n#### Empathy safeguard\n\n**Post-Sim-Jake empathy safeguard — current:**', 'Bloodline empathy heading')

text = must_replace(text, "### 1.8 Divine relationship — Aeon Clok\n\nPhill is Aeon Clok's", "### 1.8 Divine relationship — Aeon Clok\n\n#### Relationship status\n\nPhill is Aeon Clok's", 'Aeon relationship-status heading')
text = must_replace(text, '\n**[Shroud of the Primordial] (Divine)**', '\n#### [Shroud of the Primordial] (Divine)\n\n**[Shroud of the Primordial] (Divine)**', 'Shroud heading')
text = must_replace(text, '\n**Newly confirmed, post-original-skill-sheet (Ch. 45, new canon — fills a gap in the original brief description above):** Shroud is', '\n#### Shroud presentation-layer capability\n\n**Newly confirmed, post-original-skill-sheet (Ch. 45, new canon — fills a gap in the original brief description above):** Shroud is', 'Shroud presentation heading')

if text == original:
    raise SystemExit('No formatting changes produced.')

required_tokens = [
    'Human (C) — Level 346',
    'Relentless Hunter of Desolation — Level 349',
    'Crafter of Worthy Prey — Level 343',
    '**Total** | **401,447**',
    '**Free Points** | **0**',
    '**+60,217 total**',
    'Health 345,810',
    'Mana 604,650',
    'Stamina 479,516 displayed',
    "[The Hunter's Answer]",
    '[Desolation of Connection]',
    '[Convergence of the Relentless Hunt]',
    '[Precognative Analysis]',
    '[Wounds the Soul Remembers]',
    '[Identify Beyond Names]',
    '[The Hunt Takes What Is Returned]',
    '[Instincts of the Unwritten Hunt]',
    '[Stride Through Cause and Connection]',
]
for token in required_tokens:
    if token not in text:
        raise SystemExit(f'Formatting pass lost required mechanical token: {token}')

TARGET.write_text(text, encoding='utf-8')

for p in (SCRIPT, WORKFLOW, TRIGGER):
    p.unlink(missing_ok=True)

status = subprocess.check_output(['git', 'status', '--porcelain=v1'], text=True)
changed = []
for line in status.splitlines():
    path = line[3:]
    if path in {SCRIPT.as_posix(), WORKFLOW.as_posix(), TRIGGER.as_posix()}:
        continue
    changed.append(path)
if changed != [TARGET.as_posix()]:
    raise SystemExit(f'Unexpected surviving changes: {changed}')

subprocess.run(['python', '.github/scripts/validate_pathweave.py'], check=True)
print('Phill stat-sheet readability formatting passed full Pathweave validation.')
