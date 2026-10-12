from pathlib import Path

source_path = Path('.github/scripts/ascendant_sync_20261011.py')
src = source_path.read_text(encoding='utf-8')
start_token = "insert_before_once(\n    p,\n    '\\\\#\\\\# SECTION 2 — Progression Log',"
start = src.find(start_token)
if start < 0:
    raise RuntimeError('Could not locate the single migrated stat-sheet insertion block to patch')
end_token = "\n)\n\n# 01 — living character state"
end = src.find(end_token, start)
if end < 0:
    raise RuntimeError('Could not locate end of migrated stat-sheet insertion block')
end += 2
replacement = '''append_once(\n    p,\n    r"""\\#\\#\\# Current non-System technique note — CP012\nPhill has twice used a manually constructed private **Aizen-style feedback-loop / cognition-trap** against Umbra. It is **not a formal System skill** and grants no unrestricted mind-reading or mind control. Its demonstrated scope is bounded by the interface/illusion architecture Phill can legitimately construct and influence.\n""",\n    'Current non-System technique note — CP012'\n)'''
patched = src[:start] + replacement + src[end:]
exec(compile(patched, '<ascendant-sync-v2>', 'exec'), {'__name__': '__main__'})
