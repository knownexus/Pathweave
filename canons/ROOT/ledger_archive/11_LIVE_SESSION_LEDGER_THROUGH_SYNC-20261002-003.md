# ROOT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ROOT persistent canon only. Never write ASCENDANT events here and never use ROOT entries to update ASCENDANT.

**Legacy naming note:** this canon was named `MAIN` before the 2026-10-10 story-canon rename. Historical checkpoint/sync/coverage identifiers are preserved unchanged.

**Purpose:** compact active ledger for ROOT. Full ledger history through the CP004 source-recovery repair immediately before Phase-0 normalization is preserved byte-for-byte at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP004_PRE_PHASE0.md` and in Git history.

## Ledger Metadata

- Branch ID: `ROOT` (legacy ID: `MAIN`)
- Last checkpoint ID: `CP-20261002-004`
- Last successful safe-canon sync ID: `SYNC-20261002-003`
- Next checkpoint sequence: `005`
- Pending ROOT story checkpoints: `0`
- Pending coverage-repair items: `2`
- Pending coverage repairs: `COVERAGE-REPAIR-20261001-003`, `COVERAGE-REPAIR-20261002-001`
- Resolved by the CP004 recovered ordered export: `COVERAGE-REPAIR-20261002-002`
- Durable story endpoint: unchanged at Nevermore Floor 95 arrival/start; CP004/SYNC003 were source-recovery maintenance and did not advance the story.

## Active pending coverage repairs

### COVERAGE-REPAIR-20261001-003 — PENDING

Older source-completeness repair retained from the pre-Phase-0 ledger. Consult `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP004_PRE_PHASE0.md` for its original scope, reason and source-boundary details. Do not infer missing material or close it without the required source evidence.

### COVERAGE-REPAIR-20261002-001 — PENDING

Older source-completeness repair retained from the pre-Phase-0 ledger. Consult `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP004_PRE_PHASE0.md` for its original scope, reason and source-boundary details. Do not infer missing material or close it without the required source evidence.

---

## CP-20261002-004 — MERGED — SOURCE-RECOVERY REPAIR

**Status:** `MERGED — SYNC-20261002-003`  
**Story advancement:** none.  
**Starting/ending story point:** Floor 95 arrival/start, unchanged from CP003/SYNC002.

The complete original CP004 entry, including the recovered-source receipt and six supported durable deltas, is preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP004_PRE_PHASE0.md`.

CP004 records an order-verified recovered export for the CP-20261002-002 → CP-20261002-003 interval, PASS boundary/internal continuity, full affected-span review, and SOURCE VERIFIED coverage. That evidence resolves `COVERAGE-REPAIR-20261002-002` without altering the two older unrelated pending repairs.

---

## SYNC-20261002-003 — FORENSIC LEDGER RECEIPT RECONSTRUCTION

**Checkpoint range:** `CP-20261002-004`  
**Status:** `COMPLETE — RECEIPT RECONSTRUCTED FROM EXISTING VERIFIED REPOSITORY STATE`  
**Repair date:** 2026-10-12  
**Story effect:** none. This receipt repairs stale/missing maintenance metadata only; it does not advance the story, add a new story fact, or rerun the historical merge.

### Reconstruction basis

- ROOT `00_CURRENT_STATE.md` already identifies `CP-20261002-004 / SYNC-20261002-003` as the durable repaired endpoint, with zero pending story checkpoints and exactly the two older coverage repairs listed above.
- The archived CP004 body records an order-verified recovered export, PASS boundary/internal continuity, full affected-span review, and SOURCE VERIFIED coverage for the CP-20261002-002 → CP-20261002-003 interval.
- Existing ROOT authority/reference files already contain `SYNC-20261002-003` repair markers, including `03_Relationship_Map.md`, `04_Timeline.md`, `07_Rules_and_System_Mechanics.md`, and `character_sheets/Phill_Character_Sheet.md`.
- ASCENDANT's documented common-ancestry fork boundary independently uses `CP-20261002-004 / SYNC-20261002-003`, corroborating that this ROOT maintenance endpoint pre-existed later ASCENDANT history.

### Historical merge result reconstructed

- The six recovered durable deltas listed in archived CP004 were already merged into their affected ROOT authority/reference targets. Phase-0 does not rewrite or reinterpret those facts.
- `COVERAGE-REPAIR-20261002-002` is closed as SOURCE VERIFIED by CP004's recovered ordered export.
- `COVERAGE-REPAIR-20261001-003` and `COVERAGE-REPAIR-20261002-001` remain pending exactly as ROOT current state already records.
- No new checkpoint is created by this forensic repair.

### Phase-0 verification targets

- `00_CURRENT_STATE.md`: existing CP004/SYNC003 endpoint and the two pending repair IDs; not changed by this repair.
- `03_Relationship_Map.md`: existing SYNC003 repair marker; not changed.
- `04_Timeline.md`: existing SYNC003 repair marker; not changed.
- `07_Rules_and_System_Mechanics.md`: existing SYNC003 repair marker; not changed.
- `character_sheets/Phill_Character_Sheet.md`: existing CP004/SYNC003 current-through marker; not changed.
- This active ledger: reconciled to the already-existing durable state.

### Remaining uncertainty

This reconstruction verifies the repository's already-recorded maintenance state; it does not manufacture missing literal transcript text. The two older coverage repairs remain unresolved until their required source evidence is supplied and verified normally.

---

## Active-ledger invariant

Append future ROOT checkpoints/syncs here. Do not edit the archived pre-Phase-0 ledger except for an explicit forensic correction. PENDING entries override stale long-term canon only for the exact facts they change; MERGED entries do not. Preserve uncertainty rather than reconstructing unsupported material.
