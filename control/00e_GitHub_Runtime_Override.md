# GitHub Runtime Cutover Override

**Scope:** storage backend, live routing, transcript persistence, checkpoints, syncs, and verification only. This does not alter story canon, source-priority rules, player agency, portrayal rules, knowledge boundaries, or scene-format rules.

**Effective condition:** this override becomes live when the ChatGPT Project Instructions are updated to name `knownexus/Pathweave` on GitHub as Pathweave's authoritative store. Until that manual Project setting is changed, the existing Drive-specific bootstrap requirements remain in force.

## Authoritative repository

- Repository: `knownexus/Pathweave`
- Canonical Git ref: `main`
- Global branch router: `control/branch_registry.yaml`
- Shared controls: `control/`
- Persistent branch canon: `canons/<BRANCH_ID>/`
- Shared non-canon transcript: `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`

After cutover, live GitHub `main` overrides Google Drive copies, Project-file snapshots, cached exports, and migration artifacts when they conflict. Google Drive becomes rollback/archive evidence only unless Phill explicitly reactivates it.

## Fresh start / refresh

For `[[start]]` and `[[refresh]]` after cutover:

1. Read live `main:control/00_README_INDEX.md` first.
2. Read live `main:control/00b_Project_Instructions_and_Session_Rules.md` and this storage override.
3. Resolve `PRIMARY` and registered branch paths from live `main:control/branch_registry.yaml`.
4. Read the selected branch's live `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md`, and relevant mutable canon directly from GitHub `main`.
5. Do not substitute Drive or Project cache data for a failed GitHub live read. If live GitHub cannot be verified, do not resume persistent roleplay.

## Writes / checkpoints / syncs

- Persistent writes go to GitHub, not Drive.
- Prefer one coherent commit for one logical checkpoint or sync.
- Preserve unrelated files and verify the resulting commit/tree plus the changed file contents before claiming success.
- `[[checkpoint]]`: update the active branch current state, append the PENDING ledger entry, append/verify transcript coverage, and commit the logical save atomically where practical.
- `[[sync]]`: checkpoint unsaved live changes first, merge each safe PENDING delta into its authoritative files, refresh affected dedicated character sheets after higher-authority files, verify all targets, mark only verified entries MERGED, then commit the complete sync.
- Failed or uncertain changes remain PENDING.

## Transcript routing

- Resolve a branch's active transcript from `control/branch_registry.yaml` and any branch-local `12_TRANSCRIPT_INDEX.md`.
- MAIN currently uses a segmented transcript chain because the large pre-cutover spool was preserved byte-for-byte instead of rewritten through the connector.
- Future MAIN visible turns append to `canons/MAIN/12_LIVE_RAW_TRANSCRIPT.md` until another explicit rotation.
- ALT continues to use `canons/ALT/12_LIVE_RAW_TRANSCRIPT.md` unless its registry metadata changes.
- `/noncanon` uses `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`.
- Literal-visible-chat requirements remain unchanged: exact visible user and assistant messages, exact order, no hidden instructions/private reasoning/tool internals, explicit GAP rather than reconstruction when exact text is unavailable.

## Branch operations

Story branches remain directories inside one Git repository rather than Git refs. `/branch create`, `/branch promote`, `/canon`, and `PRIMARY` retain their existing story semantics. Git branches/refs are repository-administration details and must not silently redefine story-branch semantics.

## Conflict rule

For storage/backend/routing statements only, this file and the live Project Instructions override older Drive-specific wording that survived the migration in shared control documents. All non-storage authority and operating rules continue unchanged.
