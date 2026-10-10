# ALT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ALT persistent canon only. Never write MAIN events here and never use ALT entries to update MAIN.

**Purpose:** active ledger for canon-significant live changes and source-coverage repairs. Full prior ledger history through CP011 before the 2026-10-10 source-repair rotation is preserved exactly at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP011_PRE_SOURCE_REPAIR.md` and in Git history.

## Ledger Metadata
- Branch ID: `ALT`
- Parent fork: MAIN `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261010-011`
- Last successful safe-canon sync ID: `ALT-SYNC-20261010-009`
- Next checkpoint sequence: `012`
- Pending ALT checkpoints: `0`
- Pending coverage-repair items: `2`
- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`
- Resolved by exact 2026-10-10 export: `ALT-COVERAGE-REPAIR-20261009-003`, `ALT-COVERAGE-REPAIR-20261010-004`

---

## SOURCE-REPAIR-20261010 — exact latest-chat transcript import
**Status:** `VERIFIED / PROVENANCE REPAIR COMPLETE FOR 003 + 004`  
**Story canon delta:** none; the chat was already safely merged through `ALT-SYNC-20261010-009`.  
**Source:** user-supplied clean transcript turns `0000–1184`, stored exactly in the repository as `transcript_archive/source_imports/2026-10-10/Control_Experiment_Setup_Clean_Transcript_Turns_0000-1184.tar.gz` with manifest `README_CONTROL_EXPERIMENT_TRANSCRIPT_SOURCE.md`.

### Source integrity
The supplied source is three exact clean Markdown files. The clean format retains one exact user message and one exact assistant message per turn while omitting the identical duplicate user capture documented by the export.

Stored archive SHA-256: `5c8a60e34632da8f8a18add842508b9c5c1d021840341a319336a0aa06878531`.

Per-file hashes and byte sizes are recorded in the source manifest.

### Boundary proof — CP009 start
Prior durable endpoint in `ALT-CP-20261007-009`: Phill and Aeon had completed the bounded stasis/split-frame work. Aeon proposed the next temporal-rate/dilation suite (control; Phill accelerated/event normal; event accelerated; event slowed; fast-event/slow-target; slow-event/fast-target; selected movement variants). Phill answered `Then let's go.` No dilation run had begun.

The supplied transcript begins at turn 0000 with `[[start]]`; the resumed assistant immediately begins Aeon's control run with `Control first.` This is an exact continuity match to the CP009 endpoint.

### Repair 003 — RESOLVED
`ALT-COVERAGE-REPAIR-20261009-003` (CP009→CP010 compacted literal gap) is resolved by exact ordered source.

- Source begins at exact CP009 durable endpoint.
- Turn 0928 is the visible `[[sync]]` whose assistant response confirms merge through `ALT-CP-20261009-010 / ALT-SYNC-20261009-008` and the poolside sleeping endpoint.
- Therefore CP009→CP010 now has literal source coverage rather than summary-only provenance.

### Repair 004 — RESOLVED
`ALT-COVERAGE-REPAIR-20261010-004` (CP010→CP011 compacted literal gap) is resolved by exact ordered source.

- Turns 0929–1184 follow directly after the CP010 sync.
- Turn 1184 exactly matches `ALT-CP-20261010-011`: Phill and Minaga in the private Nevermore Level-100 inn side room; Minaga agrees to meet the team; Phill privately messages Villy `Can our new Independent director visit?`; Minaga does not know the intended destination is Villy's Divine Realm/beach house/pool.

### Repairs still pending
- `ALT-COVERAGE-REPAIR-20261007-001` — CP007→CP008 source-boundary overlap/adjacency ambiguity.
- `ALT-COVERAGE-REPAIR-20261007-002` — CP008→CP009 compacted literal span. The new source starts at the CP009 saved endpoint and does not contain the earlier missing Coalition-photo/tickle/causal-combat/bell/Stride-lead-up material.

Do not reconstruct either remaining span from checkpoint summaries.

---

## Deviation-reconciliation receipt — existing canon/rule restoration
**Status:** `APPLIED AS SAFEGUARDS; NOT CLASSIFIED AS NEW RULE CHANGES`.

The supplied transcript contains several user `[[...]]` corrections made after assistant drift. Review against live authority shows the following restore already-established facts/rules rather than creating new rules/retcons:

1. Vex input `-name: text` means Phill sends to that recipient; DMs and named-group traffic are visible only to participants unless deliberately shared.
2. OOC/meta limitations stay OOC; characters do not speak model/source limitations as in-world facts. Established but unquoted document/book detail may be hand-waved in narration when detail is irrelevant.
3. Art is female/she-her.
4. Villy does not freely disclose protected Bloodline/private-memory information to characters who do not already know it.
5. Jake is canonically an exceptional alchemist; recent research used him as expert peer/co-instructor.
6. Phill's established Vex-chat icon is 🦊.

Safeguards are consolidated at `character_sheets/00_DEVIATION_SAFEGUARDS.md` and routed through the current character-sheet index.

---

## Reference-layer currentization receipt
**Status:** `COMPLETE / NO NEW STORY RETCON`.

- Added `canons/ALT/vex_inc/` corporate dossier consolidating source-supported charter, governance, positions, responsibilities, compensation, signed terms, document/policy registry, divisions/IP and open corporate items. Unseen portions of Phill's ~360,530-page in-world document set are explicitly not fabricated.
- Added `canons/ALT/skill_sheets/` as a subordinate fast-reference mirror. File 02/02b remain authoritative.
- Added current character mirrors for Phill, Villy, Jake, Aeon, Eve/Nevermore, Artemis, Art, Mira and Minaga; routed by `character_sheets/00_Character_Sheets_INDEX.md`.

No MAIN story canon was changed.

<<ALT_LEDGER_APPEND_ANCHOR>>
