# Non-append current-main change preview — NOT CANON

This snapshot is a **strictly non-authoritative migration aid** for three numbered ASCENDANT files that changed internally between frozen source commit `8a014271b84085fb27a954bf012f9bfc0f20807` (2026-11-10) and observed live `main` commit `15ee59d84228d381ba65e796758bf12a8d0b0df3` (2026-11-11).

The official current data remains in the **numbered files on live GitHub `main`**, subject to stat/identity/relationship hierarchy and PENDING ledger overrides. This branch does not replace them, update the story ledger, change the story endpoint, or authorize a checkpoint or sync. The overlay is frozen to one observed SHA, not a freshness monitor.

## Exact preservation and change scope

| Domain | Original numbered source | Line-edit hunks | Removed code points | Replacement code points | Net code points |
|---|---|---:|---:|---:|---:|
| Current state | `canons/ASCENDANT/00_CURRENT_STATE.md` | 7 | 2,911 | 3,384 | +473 |
| Phill's stat sheet | `canons/ASCENDANT/02_Phill_Stat_Sheet.md` | 5 | 202 | 6,961 | +6,759 |
| Live ledger | `canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md` | 14 | 5,632 | 6,176 | +544 |
| **Total** | | **26** | **8,745** | **16,521** | **+7,776** |

`manifest.json` pins each source's original and observed Git blob SHA-1, its exact source and patch paths, original/observed character counts, and edit/line totals. The three `patches/*.json` files contain **only changed line spans** (not a redundant full 118KB stat sheet), with source and reconstructed Unicode offsets, line ranges, and original vs inserted lengths.

The validator applies the exact patches to the frozen numbered sources, checks each patch's Git blob and line/code-point ranges, and requires the resulting bytes to reproduce **all three observed `main` Git blobs**. This protects preservation, not semantic accuracy. A text edit that appears in the patch may be an old fact being superseded, an administrative ledger rotation, a new skill, or a pending item; no status or source priority is inferred from its placement.

## Review commands

```bash
python3 control/tools/validate_nonappend_delta_preview.py validate
python3 control/tools/validate_nonappend_delta_preview.py stats
python3 control/tools/validate_nonappend_delta_preview.py find "Abyss" --domain phill_stats --side inserted
python3 control/tools/validate_nonappend_delta_preview.py find "PENDING" --domain live_ledger
python3 control/tools/validate_nonappend_delta_preview.py show phill_stats:h05
python3 control/tools/test_validate_nonappend_delta_preview.py
```

`find` returns only source offsets and edit IDs (without printing private prose); `show` explicitly prints the selected exact removed/new text for forensic review. Every route remains `preview_only`, `requires_fact_level_reconciliation`, and `can_activate_without_review: false`.

## Cutover gate

**BLOCKED.** Exact source restoration is not enough to promote a current stat, scene endpoint, ledger status, or mechanical claim. Reconcile each changed fact against a newly pinned `main`, current stat values, current state, PENDING/archived ledger and relevant higher-priority canon. Treat ledger rotation as a provenance operation rather than lost history. Confirm ROOT isolation and all previous 116 mixed-topic section reviews before redirecting runtime or sync routing. No authoritative canon entrypoint, state, ledger, transcript or runtime tool was changed by this preview.

Future `main` changes require a new observed snapshot and a full compare; never silently reuse these historical SHA pins.

## Phase 3f — review and benchmark

The [26-hunk semantic triage queue](semantic_review_queue.json) records one conservative review question for every pinned nonappend change group: seven current-state, five mechanics/stat, fourteen ledger. All are open, preliminary and subject to re-grounding on current `main`. Validator: `python3 control/tools/validate_nonappend_review_queue.py`.

The benchmark compares 129 exact source units: the 103 append units (including mechanics) and these 26 nonappend hunks. Run `python3 control/tools/benchmark_canon_retrieval_payload.py` to compare whole-file, targeted line-range and preview-file UTF-8 payload sizes. This intentionally **does not** claim real provider/token/API latency savings; it excludes route discovery and mandatory authority reads, measures the entire patch JSON for nonappend fetches, and treats targeted line ranges as a fair baseline. End-to-end performance, semantic correctness and authority status remain unproven.
