# HARD CUTOVER BLOCKER — live main moved after source snapshot

This is a dated migration-engineering observation. It is not a replacement for checking **live main at the actual cutover time**.

Frozen migration source baseline: 8a014271b84085fb27a954bf012f9b9fc0f20807.
Observed main SHA during phase 3a: 6fc31cfb871a5ed7ced7d0f3d734a26432b45fbe.
Engineering branch at audit start: 18addbbb65846fa90df1c76a89230a15a769c70f.

Live main had advanced by **four commits**, with material updates to ASCENDANT's Character Bible, Phill stat sheet, Timeline, Open Threads, current state, live ledger, transcript references and dedicated fast-reference mirrors. The Relationship Map was unchanged in that *specific* comparison; do not assume it remains unchanged in future.

**Source-version fidelity of the frozen preview is not evidence of currency.** No cutover is authorized until all newly authoritative updates and PENDING ledger facts are reconciled, affected source blobs and sharded indexes regenerated, and the startup/sync/runtime contracts validated.

Required gate: pin latest main; compare and account for every affected document; preserve all newer facts and immutable transcripts; rebuild source-pinned previews; reconcile historical/current contradictions at fact granularity; verify each fact has one current owner; test ROOT isolation, 00_CURRENT_STATE, PENDING ledger, stats, character knowledge and relationship boundaries; land any final authority cutover atomically with expected main-head lease and post-write readback. Until then, every new owner-unit hint is preview-only.

## Follow-up: observed main `15ee59d8` (11 commits ahead of frozen baseline)

A later comparison found **154 changed paths**. Three numbered documents—Character Bible, Relationship Map and World Glossary—were strict append-only extensions. Their 16,848 added Unicode code points are preserved in four lossless parts under `main_delta_overlay/`, and the old + new Git blob hashes are checked in CI.

All other changed paths remain unpromoted. Phill stat sheet, current state, and live ledger changed internally; the mechanics reference and other canon/fast-reference files require separate higher-authority reconciliation. Main may have advanced again since the observed SHA. **Active cutover remains blocked.**

## Phase 3d observation — mechanics suffix (same observed main SHA)

Later inspection proved `07b_Mechanics_Reference.md` was also a **strict append-only extension** at `15ee59d8`. An additional 6,304 Unicode characters / 3 headings are protected in the read-only overlay. This changes the earlier provisional classification of 07b's **byte-level drift only**; its facts remain subject to stat priority, PENDING ledger, knowledge and semantic reconciliation. Current state, Phill stats and ledger retain nonappend blockers; this observation is not a live cutover approval.

## Phase 3e — internally edited sources now byte-reconstructable

The pinned newer-main edits of `00_CURRENT_STATE.md`, `02_Phill_Stat_Sheet.md`, and `11_LIVE_SESSION_LEDGER.md` are now captured as **26 exact changed-line review groups** with SHA-pinned source restoration. See `../../nonappend_delta_preview/README.md`. Their earlier classification as nonappend blockers remains correct for **semantic cutover and fact priority**; only the exact-byte preservation gap is addressed. Current state, ledger rotation and mechanical significance require independent fact-level review, and the observed main SHA is not a future freshness guarantee.
