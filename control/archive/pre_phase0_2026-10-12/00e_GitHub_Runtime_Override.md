# GitHub Runtime Cutover Override

**Scope:** storage backend, live routing, transcript persistence, checkpoints, syncs, and verification only. This does not alter story canon, source-priority rules, player agency, portrayal rules, knowledge boundaries, or scene-format rules.

## Authoritative repository

- Repository: `knownexus/Pathweave`
- Canonical Git ref: `main`
- Global story-canon router: `control/branch_registry.yaml`
- Shared controls: `control/`
- Persistent story-canon storage: `canons/<CANON_ID>/`
- Shared non-canon transcript: `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`

### Current story-canon IDs
- `ROOT` — original/root canon; legacy pre-rename ID `MAIN`.
- `ASCENDANT` — current primary ongoing canon; legacy pre-rename ID `ALT`.
- Historical checkpoint/sync/coverage IDs retain their original `MAIN`/`ALT` prefixes and must not be rewritten merely because the canon labels changed.

After cutover, live GitHub `main` overrides Google Drive copies, Project-file snapshots, cached exports, and migration artifacts when they conflict. Google Drive is rollback/archive evidence only unless Phill explicitly reactivates it.

## Fresh start / refresh

For `[[start]]` and `[[refresh]]`:

1. Read live `main:control/00_README_INDEX.md` first.
2. Read live `main:control/00b_Project_Instructions_and_Session_Rules.md` and this storage override.
3. Resolve `primary` and registered canon paths from live `main:control/branch_registry.yaml`.
4. Read the selected canon's live `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md`, and relevant mutable canon directly from GitHub `main`.
5. Do not substitute Drive or Project cache data for a failed GitHub live read. If live GitHub cannot be verified, do not resume persistent roleplay.

## Writes / checkpoints / syncs

- Persistent writes go to GitHub, not Drive.
- Prefer one coherent commit for one logical checkpoint or sync.
- Preserve unrelated files and verify the resulting commit/tree plus changed file contents before claiming success.
- `[[checkpoint]]`: update the active canon current state, append the PENDING ledger entry, append/verify transcript coverage, and commit the logical save atomically where practical.
- `[[sync]]`: checkpoint unsaved live changes first, merge each safe PENDING delta into authoritative files, refresh affected dedicated character sheets after higher-authority files, verify all targets, mark only verified entries MERGED, then commit the complete sync.
- Failed or uncertain changes remain PENDING.

## Transcript routing

- Resolve a canon's transcript chain from `control/branch_registry.yaml` and its branch-local `12_TRANSCRIPT_INDEX.md`.
- ROOT uses `canons/ROOT/12_TRANSCRIPT_INDEX.md` and its segmented historical/live chain.
- ASCENDANT uses `canons/ASCENDANT/12_TRANSCRIPT_INDEX.md`; its current active spool is `canons/ASCENDANT/12_LIVE_RAW_TRANSCRIPT_PART2.md` unless registry metadata changes.
- `/noncanon` uses `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`.
- Literal-visible-chat requirements remain unchanged: exact visible user and assistant messages, exact order, no hidden instructions/private reasoning/tool internals, explicit GAP rather than reconstruction when exact text is unavailable.

## Story-canon operations

Story canons remain directories inside one Git repository rather than Git refs. Canon selection/promotion and `primary` retain their story semantics. Git branches/refs are repository-administration details and must not silently redefine story-canon semantics.

**Important naming distinction:**
- Git branch: `main`
- Original story canon: `ROOT`
- Current primary story canon: `ASCENDANT`

## Conflict rule

For storage/backend/routing statements only, this file, live `control/branch_registry.yaml`, and the live Project Instructions override older migration-era `MAIN`/`ALT` wording that survives in historical documents. All non-storage authority and operating rules continue unchanged.
