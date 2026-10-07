from pathlib import Path

p = Path('canons/ALT/11_LIVE_SESSION_LEDGER.md')
text = p.read_text(encoding='utf-8')
SYNC = 'ALT-SYNC-20261007-007'
CP = 'ALT-CP-20261007-009'

text = text.replace(
    'Until that sync completes, this **PENDING** entry overrides stale long-term ALT canon only for the exact facts recorded above.',
    'Safe deltas from this checkpoint were merged into long-term ALT canon by **ALT-SYNC-20261007-007**. This checkpoint remains as source/provenance history; it no longer overrides the updated authoritative files.'
)
text = text.replace(
    '#### Merge result\nNot yet merged. Safe deltas may be merged during the requested sync, but this checkpoint is not eligible for a `COMPLETE / SOURCE VERIFIED` fast-sync label until the boundary ambiguity is repaired or explicitly accepted as unrecoverable.',
    '#### Merge result\nSafe deltas were merged by **ALT-SYNC-20261007-007**. The checkpoint remains **SOURCE UNVERIFIED** only for the documented CP007→CP008 provenance ambiguity, which stays PENDING as `ALT-COVERAGE-REPAIR-20261007-001`.'
)

if '### ALT-CP-20261007-009 —' not in text:
    block = '''### ALT-CP-20261007-009 — Post-CP008 social/causal combat / Stride evolution / Aeon temporal research
**Date:** 2026-10-07  
**Status:** `MERGED / SOURCE PARTIAL — SAFE DELTAS MERGED BY ALT-SYNC-20261007-007`  
**Write scope:** ALT only. MAIN is not a write target.

#### Source coverage receipt
- Source type: current open ChatGPT continuation after CP008.
- The conversation was context-compacted before this maintenance turn; exact full visible text/stable message IDs for the pre-compaction span are unavailable to the persistence backend.
- `12_LIVE_RAW_TRANSCRIPT_PART2.md` records an explicit **GAP / DO NOT RECONSTRUCT** rather than fabricating literal prose.
- Safe canon facts were preserved from the active-session continuity record and user-established actions/corrections. The literal gap remains a provenance-only PENDING item: `ALT-COVERAGE-REPAIR-20261007-002`.

#### Durable delta summary
- Coalition-photo prank and later consensual tickle play occurred; no real Art/Jake conflict, injury, formal tickle-title history or named teamwork skill resulted.
- Phill developed delayed/relocated causal attacks, causal feints, mirrored endpoints, 0–1s timing, independent-thread endpoint selection, and repurposing of already-generated Jake strike/block consequences within existing Desolation/Returned-Hunt authority limits.
- Outstanding committed event: **17h16m** hard open-hand slap attached to Jake's face; later “24h1s” statement was deliberate misinformation.
- Jake bell challenge was revised to require Phill's currently attached real hand physically touching Jake after the bell from an action initiated after the bell; Jake may still physically tag Phill first and neither within ten seconds is a draw. Phill then satisfied the revised condition via retained-source continuity reconciliation.
- Phill used retained-source routing during a consensual Artemis kiss, then routed a step-result through his genuine connection to Aeon.
- **System evolution:** `[Stride Along the Paths Between] — Divine` → `[Stride Through Cause and Connection] — Transcendent`; confirmed Transcendence count becomes **9**. No level/attribute/title/equipment/profession change.
- Aeon/Phill established the causal-vs-temporal distinction and bounded stasis findings: state relocation while frozen; overdue process waiting; event-clock pause when operative structure frozen; frozen destination not preventing tested state-event maturity.
- `[Precognative Analysis]` remained true through Aeon's deliberate bounded attempt to falsify a delivered fifteen-second outcome, reinforcing information-not-authority and temporal manipulation as downstream realized history.
- Phill explicitly calls Jake his brother and rejects ownership/judgment framing for Jake's choices.

#### Exact current endpoint
Phill is with Aeon at an **unnamed location** after the bounded stasis/split-frame experiments. Aeon proposed the next temporal-rate/dilation suite: normal control; Phill accelerated/event normal; event accelerated; event slowed; fast-event/slow-target; slow-event/fast-target; then selected movement-process variants. Phill answered `Then let's go.` **No dilation run has begun.**

---

### ALT-COVERAGE-REPAIR-20261007-002 — CP008→CP009 compacted-chat literal transcript gap
**Date:** 2026-10-07  
**Status:** `PENDING / COVERAGE REPAIR`  
**Scope:** transcript provenance only; no independent story delta.

The pre-compaction visible chat after CP008 is not fully available as literal text/stable IDs to the persistence backend. `12_LIVE_RAW_TRANSCRIPT_PART2.md` preserves an explicit GAP rather than reconstruction. Safe story/mechanical deltas were merged under `ALT-SYNC-20261007-007`; this repair remains PENDING until an exact ordered export becomes available or Phill explicitly accepts the gap as unrecoverable.

---

### ALT-SYNC-20261007-007
**Date:** 2026-10-07  
**Status:** `COMPLETE FOR SAFE CANON / VERIFIED TARGETS; COVERAGE REPAIRS PENDING`  
**Checkpoint range:** `ALT-CP-20261007-007` → `ALT-CP-20261007-009`.

#### Merge result
- CP007 safe deltas merged from source-verified evidence.
- CP008 safe deltas merged; its boundary ambiguity remains `ALT-COVERAGE-REPAIR-20261007-001`.
- CP009 safe deltas merged; compacted-chat literal gap remains `ALT-COVERAGE-REPAIR-20261007-002`.
- Higher-authority files were updated before dedicated character mirrors.
- No uncertain transcript text was reconstructed.
- MAIN received no story/canon delta.

#### Updated targets
`00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `06_Resolved_Threads.md`, `07_Rules_and_System_Mechanics.md`, `08_Retcons_and_Corrections.md`, `10_World_Glossary.md`, relevant `character_sheets/`, branch transcript routing, and the new active transcript segment.

---
'''
    anchor = '<<ALT_LEDGER_APPEND_ANCHOR>>'
    if anchor not in text:
        raise RuntimeError('ALT ledger append anchor missing')
    text = text.replace(anchor, block + '\n' + anchor, 1)

p.write_text(text, encoding='utf-8')
