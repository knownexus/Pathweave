# Pathweave — README / Runtime Index

**Purpose:** entrypoint for any Pathweave session: where live authority lives and what to read next. Procedure is in `00b`; this file only routes. The long-form archive guide is preserved at `control/archive/pre_phase0_2026-10-12/00_README_INDEX.md`. Commit IDs from before the 2026-10-19 history squash resolve through tag `archive/pre-squash-20261019` (`history/PRE_SQUASH_COMMIT_MAP.md`).

## 1. Live authority

- Repository: `knownexus/Pathweave`; canonical ref: `main`.
- Sole story-canon router: `control/branch_registry.yaml` (registry-controlled paths under `canons/`). Canon IDs: `ROOT` (legacy `MAIN`) and `ASCENDANT` (legacy `ALT`). Resolve the registry's live `primary`; never cache it elsewhere.
- Live GitHub `main` overrides Drive copies, Project snapshots, cached exports and archived control files. If live GitHub cannot be verified, do not resume persistent roleplay.

## 2. Fresh-session reading order

Before the first in-character reply:

1. Resolve `main` HEAD and pin a `GROUNDING_SHA`; do not mix revisions of `main`.
2. At that SHA read `control/00b_Project_Instructions_and_Session_Rules.md`, `control/00f_Transcript_Tail_Monitor.md` and `control/branch_registry.yaml`.
3. Resolve the canon (`primary` unless Phill selected another) and read its `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md` (ASCENDANT also `07a_Communication_and_Knowledge_Invariants.md`) and the scene-relevant authority files.
4. Check PENDING ledger entries before trusting long-term prose for the facts they change.
5. Start the transcript-tail monitor (`00f`) in every chat, RP or OOC.

Run the fail-closed gate in `00b` (`control/tools/startup_check.py --emit-content`, or the equivalent live GitHub reads). It emits the core set, plus the voice blocks of everyone on the `**Present:**` line (`voices`); the larger authority files and `control/00g_Transcript_Capture_Architecture.md` are verified and listed as `on_demand`, to be read at the same SHA when needed (`control/00d_Runtime_Fast_Path.md`). A passing receipt does not replace interpreting PENDING entries or scene-relevant canon.

## 3. Authority inside a canon (highest first)

1. `02_Phill_Stat_Sheet.md` and the character stat sheets in `character_sheets/system_profiles/` (Mira's is `Mira_System_Profile.md`): current mechanics; explicit values are never recalculated away.
2. `01_Character_Bible.md` — personality, voice, motivations, knowledge boundaries.
3. `03_Relationship_Map.md`; 4. `04_Timeline.md`; 5. `05_Open_Threads…` / `06_Resolved_Threads.md`; 6. `08_Retcons_and_Corrections.md`.
7. `07_Rules_and_System_Mechanics.md` (ASCENDANT: with `07b_Mechanics_Reference.md` at the same tier); 8. `10_World_Glossary.md`.
9. `chapters/` (exact historical wording; raw source wins); 10. `summaries/` (convenience only).

`09_Open_Questions.md` is background. `00_CURRENT_STATE.md` is the save-state; PENDING ledger entries override stale prose only for the exact facts they change, and MERGED entries no longer override anything.

Dedicated `character_sheets/`, `skill_sheets/`, Vex and reference dossiers, and the transcript callback index are fast-reference mirrors and retrieval routers, never authority. Reopen exact evidence when wording, mechanics, consent, hidden knowledge or promises matter.

## 4. Transcript evidence

Routing comes from the registry and the canon's `12_TRANSCRIPT_INDEX.md`: package registry `<canon>/transcripts/packages.yaml`, manifests `…/sessions/YYYY-MM-DD/TX-…/manifest.yaml`, gaps `…/gaps/GAP-….yaml`, live captures under the registry's `transcript.capture_root` with boundary `transcript.capture_manifest`, and the frozen legacy spools in `transcript_archive/live_spools/`. The `TX-*` package ID is the stable identity; a verified `CAP-*` capture is exact evidence before packaging. Exact text wins over summaries and receipts; never reconstruct literal text from canon prose; use manifests to open the smallest shard. `/transcript` writes one new `CAP-*` file (see `00g`); `/noncanon` text lives in `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md` and never becomes canon automatically.

## 5. Repository areas and commands

- `control/` live operating docs; `canons/ROOT/` and `canons/ASCENDANT/` persistent canons (with their `transcripts/` and legacy `transcript_archive/`); `chapters/`, `history/`, `reference/` evidence and reference; `transcripts/` shared non-canon.
- `00b` operating procedure · `00c` command reference · `00d_Runtime_Fast_Path.md` speed aid · `00f` tail monitor · `00g` capture architecture (on demand).
- `control/tools/transcript_voice_lint.py <export or package>` warns about voice drift in a transcript (wrong Vex emoji, Order covers broken aloud, forbidden phrases, swearing by characters whose voice block says they don't swear, repeated lines, `((…))` corrections); CI runs it on inbox exports as warnings only.
- `00_CANON_BRANCHES.md` is a deprecated compatibility note, not a router; `00e_GitHub_Runtime_Override.md` is retired (folded into `00b`).

Writes use one verified base, one commit per logical operation, an expected-head lease and a reread before reporting success (`00b` §10).
