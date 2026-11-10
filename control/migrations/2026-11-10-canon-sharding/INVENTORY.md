# Canon sharding baseline — ASCENDANT

Snapshot: `8a014271b84085fb27a954bf012f9b9fc0f20807` from `main` on 2026-11-10. This is a scoped inventory of the 16 core files listed below, not a repository-wide scan.

Token estimates use ~4 characters/token; use a tokenizer when benchmarking the API. No source content was deleted.

| File (`canons/ASCENDANT/`) | Characters | Estimated tokens | Plan |
|---|---:|---:|---|
| `00_CURRENT_STATE.md` | 14,588 | 3,647 | Keep snapshot; existing rotation |
| `11_LIVE_SESSION_LEDGER.md` | 13,003 | 3,251 | Keep ledger; existing rotation |
| `01_Character_Bible.md` | 301,778 | 75,445 | High: character-specific authority shards + global safeguards |
| `02_Phill_Stat_Sheet.md` | 111,475 | 27,869 | High: current mechanics fixed, history separated |
| `02b_Mira_Stat_Sheet.md` | 14,397 | 3,599 | Keep |
| `03_Relationship_Map.md` | 198,858 | 49,715 | High: relationship-specific authority shards |
| `04_Timeline.md` | 352,906 | 88,227 | High: chronology/arc shards with event IDs |
| `05_Open_Threads_and_Unfinished_Business.md` | 156,652 | 39,163 | High: active-arc thread shards and dormant index |
| `06_Resolved_Threads.md` | 55,430 | 13,858 | Medium: indexed archive |
| `07_Rules_and_System_Mechanics.md` | 35,123 | 8,781 | Keep mandatory core |
| `07a_Communication_and_Knowledge_Invariants.md` | 18,765 | 4,691 | Keep mandatory companion |
| `07b_Mechanics_Reference.md` | 169,626 | 42,407 | High: mechanic-specific authority shards |
| `08_Retcons_and_Corrections.md` | 69,419 | 17,355 | Medium: active-rulings index; preserve full correction evidence |
| `09_Open_Questions.md` | 29,877 | 7,469 | Defer |
| `10_World_Glossary.md` | 82,547 | 20,637 | Pilot: lossless preview; later topical reconciliation |
| `12_TRANSCRIPT_INDEX.md` | 61,927 | 15,482 | Maintain package routing; no transcript edits |

Six primary sharding candidates (Character Bible, Phill Stat Sheet, Relationship Map, Timeline, Open Threads, 07b Mechanics) together contain ~322,826 estimated tokens; this is **not** expected per-turn savings, since fast-path line-range retrieval already exists.

## Existing routing dependencies

- `control/00b_Project_Instructions_and_Session_Rules.md`: fixed authority hierarchy and verified one-commit maintenance transactions.
- `control/00d_Runtime_Fast_Path.md`: pinned-SHA targeted retrieval; preserve this logic.
- `control/tools/startup_check.py`: hardcoded on-demand file list; must understand shard manifests before any authority cutover.
- `.github/scripts/validate_pathweave.py`: requires numbered authority entrypoints and branch guards; extend validation before cutover.
- `character_sheets/current/`, `skill_sheets/`: fast-reference mirrors, never equal authority.
- `transcripts/` and packages: immutable evidence. Do not rewrite or re-shard raw sources during this migration.

## Baseline control

Live current state, PENDING ledger, ROOT, the story-canon registry and transcript archives were not changed in this rehearsal.
