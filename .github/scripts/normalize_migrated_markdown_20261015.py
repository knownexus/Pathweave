from pathlib import Path
import re
import subprocess

ROOT = Path('.')
SCRIPT = Path('.github/scripts/normalize_migrated_markdown_20261015.py')
WORKFLOW = Path('.github/workflows/normalize_migrated_markdown_20261015.yml')
TRIGGER = Path('.github/markdown_normalization_trigger.txt')
VALIDATOR = Path('.github/scripts/validate_pathweave.py')

# Preserve literal/forensic evidence byte-for-byte. These areas are not presentation docs.
EXCLUDED_PREFIXES = (
    '.github/archive/',
    'control/archive/',
    'chapters/',
    'history/',
    'transcripts/',
    'reference/source_recovery/',
    'reference/Primal Hunter Canon/',
)
EXCLUDED_PARTS = ('/transcript_archive/', '/ledger_archive/')

# Characters escaped by Google Docs' Markdown export when Markdown-looking text
# was stored as literal visible text in the source document.
ESCAPED_MD = re.compile(r'\\([\\`*_{}\[\]()#+\-.!<>|~])')
STRUCTURAL_SIGNALS = (
    '\\# ', '\\#\\# ', '\\#\\#\\# ', '\\*\\*', '\\`', '\\[', '\\]', '\\---'
)


def protected(path: Path) -> bool:
    rel = path.as_posix()
    if any(rel.startswith(prefix) for prefix in EXCLUDED_PREFIXES):
        return True
    if any(part in rel for part in EXCLUDED_PARTS):
        return True
    name = path.name
    if name.startswith('12_LIVE_RAW_TRANSCRIPT') and name.endswith('.md'):
        return True
    return False


def looks_like_docs_export(text: str) -> bool:
    matches = ESCAPED_MD.findall(text)
    if len(matches) < 4:
        return False
    signal_count = sum(1 for signal in STRUCTURAL_SIGNALS if signal in text)
    list_signal = bool(re.search(r'(?m)^\\(?:[-*+] |\d+\\\. )', text))
    heading_signal = bool(re.search(r'(?m)^\\#{1,6}(?:\\#)*\s', text))
    return signal_count >= 2 or (heading_signal and list_signal)


changed = []
removed_total = 0
skipped_protected = 0

for path in sorted(ROOT.rglob('*.md')):
    if protected(path):
        skipped_protected += 1
        continue
    text = path.read_text(encoding='utf-8')
    if not looks_like_docs_export(text):
        continue
    new_text, count = ESCAPED_MD.subn(r'\1', text)
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        changed.append((path.as_posix(), count))
        removed_total += count

if not changed:
    raise SystemExit('No exporter-escaped Markdown files detected; refusing empty maintenance run.')

print(f'Normalized {len(changed)} Markdown files; removed {removed_total} exporter escape characters.')
for rel, count in changed:
    print(f'  {count:6d}  {rel}')
print(f'Protected evidence files skipped by path policy: {skipped_protected}')

# The validator previously required the escaped Google-Docs-export spelling of
# the ASCENDANT /pov heading. Currentize that invariant to the real Markdown
# heading produced by this migration; no other validator semantics change.
validator_text = VALIDATOR.read_text(encoding='utf-8')
old_validator_marker = '    r"\\#\\# ASCENDANT narrative-camera controls — \\`/pov\\`",\n'
new_validator_marker = '    "## ASCENDANT narrative-camera controls — `/pov`",\n'
if old_validator_marker not in validator_text:
    raise SystemExit('Expected escaped /pov validator invariant not found; refusing blind validator edit.')
validator_text = validator_text.replace(old_validator_marker, new_validator_marker, 1)
VALIDATOR.write_text(validator_text, encoding='utf-8')

# Harness files must not survive into the proposed repository tree.
for path in (SCRIPT, WORKFLOW, TRIGGER):
    path.unlink(missing_ok=True)

# Ensure normalization touched only Markdown presentation files plus the one
# deliberately currentized validator invariant. Protected evidence must not move.
status = subprocess.check_output(['git', 'status', '--porcelain=v1'], text=True)
for line in status.splitlines():
    rel = line[3:]
    if rel in {SCRIPT.as_posix(), WORKFLOW.as_posix(), TRIGGER.as_posix(), VALIDATOR.as_posix()}:
        continue
    if not rel.endswith('.md'):
        raise SystemExit(f'Unexpected non-Markdown change: {rel}')
    p = Path(rel)
    if protected(p):
        raise SystemExit(f'Protected evidence file changed unexpectedly: {rel}')

# Run the repository's full structural validator on the cleaned tree.
subprocess.run(['python', '.github/scripts/validate_pathweave.py'], check=True)
print('Markdown normalization and Pathweave validation passed.')
