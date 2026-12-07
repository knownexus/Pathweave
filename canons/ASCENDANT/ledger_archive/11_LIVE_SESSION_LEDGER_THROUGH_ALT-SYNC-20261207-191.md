# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261207-095`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261207-191` (PARTIAL: the 7 Dec export `TX-ASC-20261207-001` promoted into the timeline, threads, glossary, Relationship Map, finances (PAY-015 and PAY-016), Phill's character sheet and the scene registry; callback 460; `FIGHT-ASC-0249`, `EXP-ASC-0517`..`0520`; earlier `ALT-SYNC-20261206-190` promoted CP093 and the 6 Dec export; older source gaps, the ten named coverage repairs and the indexing backlog remain)
- Next checkpoint sequence: `096`
- Pending/PARTIAL ASCENDANT checkpoints: the earlier source-incomplete late-evening entry remains PENDING; GAP-ASC-20261205-001 is resolved; older source gaps remain unresolved. The Day 110 facts are merged (`ALT-SYNC-20261205-189`); exact attribute totals after [The Liberator of Unrecognised Existence] are an open item (`02` §1.36). CP093 and CP094 are merged (`ALT-SYNC-20261206-190`). Only resume point: ALT-CP-20261206-094 in 00_CURRENT_STATE.md.
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`. (`ALT-COVERAGE-REPAIR-20261205-017` was resolved by `ALT-SYNC-20261205-189`.)

## Durable prior boundary
- **Verbatim state through ALT-CP-20261206-094:** `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261206-094.md` (Git blob `419eaf8416cbc68cb4eac818797114356b2de58e`), rotated after `ALT-SYNC-20261206-190` for the startup budget.
- **Verbatim ledger through ALT-SYNC-20261205-189:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`).
- **Verbatim ledger through ALT-SYNC-20261203-178:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261203-178.md` (Git blob `ce62e735cb0677f3ab2d56d2d2515c3bbbb08d29`); it holds the full `ALT-INDEX-20261202-052` .. `ALT-SYNC-20261203-178` entries.
- **Verbatim ledger through ALT-SYNC-20261202-175:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261202-175.md` (Git blob `6e3144ff0faa7029bd83c19778e40949dac70ebc`).
- **Verbatim ledger through ALT-SYNC-20261201-173:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261201-173.md` (Git blob `b51a75642a3d0cf82acd575ad768f4cac84f4501`).
- **Older verbatim archives** (through `ALT-SYNC-20261201-172` back to `ALT-SYNC-20261108-100`): all are listed with their Git blobs in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261203-178.md` (the section "Durable prior boundary"); do not reconstruct missing pre-archive text.
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (all archives are listed above).
- PARTIAL sync records `ALT-SYNC-20261029-056` through `ALT-SYNC-20261102-082` remain historical PARTIAL records unless/until a later sync explicitly merges their safe PENDING deltas. See the exact archives and live entries for their preserved bodies.

---

## Coverage repairs still open

### ALT-COVERAGE-REPAIR-20261018-010 — later continuation missing shard
**Status:** `PENDING`.
The user explicitly removed the declared sixth shard of the older candidate source and instructed that it be ignored for CP022 promotion. Never reconstruct it; repair only from a later user-authorized exact source.

### ALT-COVERAGE-REPAIR-20261018-011 — Part8→Part9 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-001`.
Only an exact later export may repair the missing literal span.

### ALT-COVERAGE-REPAIR-20261018-012 — Part6→Part7 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-002`.
Package `TX-ASC-20261018-003` preserves exact text from the first recoverable message onward but not the compacted earlier continuation.

### ALT-COVERAGE-REPAIR-20261019-013 — prior `/transcript` completion-message gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-001`.
The exact final assistant completion message at the Part12→13 boundary remains unavailable verbatim.

### ALT-COVERAGE-REPAIR-20261019-014 — Part13→Part14 compacted story gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-002`.
The unavailable literal span includes B-grade evolution, form/media experiments, flight/proxy work, race and restaurant arrival. Semantic canon may preserve established facts; literal repair requires exact source.

### ALT-COVERAGE-REPAIR-20261021-015 — CAP30→CAP31 compacted residential span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261021-001`.
The missing literal span includes room-number/room-inspection, nearby trainee introductions and common-room cookie socializing. Exact dialogue/narration must not be reconstructed.

### ALT-COVERAGE-REPAIR-20261022-016 — CAP25→CAP26 Mira-fight span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261022-001`.
`TX-ASC-20261020-006` opens mid-fight. Only an exact later export may repair the opening/body of the fight.

The older pending coverage repairs `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002` and `ALT-COVERAGE-REPAIR-20261011-005` remain open in archived ledger/source records and are counted above.

---

## ALT-CP-20261031-031 — HISTORICAL, NOT A RESUME POINT — dare-game checkpoint (31 Oct)
**Status:** HISTORICAL — superseded for resumption; provenance still UNKNOWN (open). Not a resume point. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034 (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

## Rotated records (3 Nov – 2 Dec), one line per verbatim archive
All sections below were moved verbatim to `ledger_archive/`; checkpoint entries marked historical are not resume points.

- (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-119`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`)
- (`ALT-INDEX-20261113-021` through `ALT-SYNC-20261114-130`) (kept in the full ledger archives; superseded)
- ALT-CP-20261114-053 — Chess siege about to begin (historical, not a resume point) (kept in the full ledger archives; superseded)
- (`ALT-SYNC-20261114-131` through `ALT-CANON-20261115-139`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`)
- (`ALT-INDEX-20261115-025` through `ALT-SYNC-20261116-141`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261116-141.md` (Git blob `89990d7a0efae1d0a64dd760c365be50df3e2c6a`)
- (`ALT-INDEX-20261117-027` through `ALT-SYNC-20261118-146`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261118-146.md` (Git blob `a1ee0be0036ae15f1c199db75703f9cb2afd98a7`)
- (`ALT-INDEX-20261118-030` through `ALT-SYNC-20261120-149`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261120-149.md` (Git blob `8ab1844c6fe180b644efec130c3704ad97b51c23`)
- (`ALT-INDEX-20261121-033` through `ALT-SYNC-20261122-154`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261122-154.md` (Git blob `9203857a60630f9cdd99a65028de2e814d620375`)
- (`ALT-INDEX-20261123-037` through `ALT-INDEX-20261124-039`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-INDEX-20261124-039.md` (Git blob `c811fef854cc973c2983e8e498e21bc09269eb64`)
- (`ALT-CP-20261124-071` through `ALT-SYNC-20261125-164`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261125-164.md` (Git blob `5a862e998be22d4e522e77a729f8602048425922`)
- (`ALT-INDEX-20261126-042` through `ALT-SYNC-20261127-167`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261127-167.md` (Git blob `360f61b5c241997e489277bb3527cac56bfc8a6d`)
- (`ALT-INDEX-20261128-045` through `ALT-SYNC-20261128-168`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261128-168.md` (Git blob `1c7ffe040764f09032cf60b53ca4e74a885a78a5`)
- (`ALT-INDEX-20261129-046` through `ALT-SYNC-20261129-169`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261129-169.md` (Git blob `06a859656dfa1744585ed36f9b944202df618d94`)
- (`ALT-INDEX-20261130-047` through `ALT-SYNC-20261130-170`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-170.md` (Git blob `4859abb51b2e4936eeaa6f6a8e92ada956619543`)
- (`ALT-INDEX-20261130-048` through `ALT-SYNC-20261130-171`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-171.md` (Git blob `918649eeec465037a2e24e369e2f8c44b9470023`)
- ALT-CP-20261201-081 — A Valhal restaurant; the family lunch (historical, not a resume point) (kept in the full ledger archives; superseded)
- ALT-SYNC-20261201-172 — Export "Test connection" (1 Dec) (historical) (kept in the full ledger archives; superseded)
- (`ALT-INDEX-20261128-045` and `ALT-INDEX-20261201-049`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261128-168.md` (Git blob `3f7f23528e2e719224d074a4203a4b400d35b7e9`)
- (`ALT-INDEX-20261201-050` through `ALT-SYNC-20261201-173`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261201-173.md` (Git blob `b51a75642a3d0cf82acd575ad768f4cac84f4501`)
- (`ALT-INDEX-20261202-051` through `ALT-SYNC-20261202-175`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261202-175.md` (Git blob `6e3144ff0faa7029bd83c19778e40949dac70ebc`)
- (`ALT-INDEX-20261202-052` through `ALT-SYNC-20261203-178`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261203-178.md` (Git blob `ce62e735cb0677f3ab2d56d2d2515c3bbbb08d29`); `ALT-CP-20261203-085`, `-086` and `-087` are historical, not resume points

## Rotated records (3 – 5 Dec), one line per verbatim archive
These MERGED entries were moved verbatim; the exact bytes are in the archive named on each line.

- ALT-INDEX-20261203-055 — "Refresh complete": the reunion, the System licence, S-grade and divinity, Aven's Blessing (exact source) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-CP-20261203-088 — Villy's family home, after Aven's Blessing (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-SYNC-20261204-180 — Owner screenshots: assessments 09–10, S-grade culmination, seven titles (4 Dec) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-SYNC-20261204-181 — Titles reference and skill sheet refresh (4 Dec) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-SYNC-20261204-182 — Mira's stat sheet moved (4 Dec) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-INDEX-20261204-056 — "Refresh complete" (4 Dec): Elian, Clara, the second Chosen and The Unbound Horizons (exact source, played in `/noncanon`) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-CP-20261204-089 — the Gentle Vast café, The Unbound Horizons (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-SYNC-20261204-185 — Skills consolidated from A-grade to divinity (4 Dec) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-INDEX-20261205-057 — "Refresh Blocked" (5 Dec): the Void, Oras, 120 octillion threads, Elara's Blessing and dinner (exact source, canon play) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-CP-20261205-090 — Umbra's private dining room, the exclusive restaurant (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-SYNC-20261205-187 — Owner ruling: ASCENDANT starts at the end of Book 15 (5 Dec) (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)
- ALT-CP-20261205-091 — Lunch after the Order soul-magic lesson (MERGED; historical, not a resume point) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261205-189.md` (Git blob `944a13a12b91b41ce3e7e96b6864633063bff3c0`)

## ALT-SYNC-20261203-179 — Export "Refresh complete" (3 Dec)
**Status:** PARTIAL. Next sequence `089`. Promoted into `00` (rotated), the registry (new `LOC-villys-family-home`), `01`, `02` (§1.32 and Part A), `03`, `04`, `05`, `06`, `08`, `09`, `10`, `finances/` (LIC-004, LIC-005, PAY-009; Genesis Holdings' first sales), `genesis/`, `skill_sheets/`, the character sheets, `valhal/`, `vex_inc/` and the reference maps; the startup set was rotated (ledger to `ledger_archive/…THROUGH_ALT-SYNC-20261203-178.md`, state to `state_archive/…THROUGH_ALT-CP-20261203-087.md`). **Still PARTIAL:** `GAP-ASC-20261201-001` (the 103 lost replies), older provenance gaps, and the owner questions in `09` (reconciliation of the last two titles; Umbra's Covenant; time of day).
**Present:** Phill, Villy, Saelira and Aven (Villy's family home).
**Resume:** Villy's family home; see `00_CURRENT_STATE.md`.

## ALT-SYNC-20261204-184 — Export "Refresh complete" (4 Dec, `/noncanon`, promoted by the owner)
**Status:** PARTIAL. Next sequence `090`. Promoted into `00` (rotated; old state archived at `state_archive/…THROUGH_ALT-CP-20261203-088.md`), the registry (`LOC-unbound-horizons` and its regions; `CHR-clara`; Elian as `CHR-system-entity`), `02` (§1.33, §1.2 Rec. 8, Part A), the new `divine_realm/` folder, `skill_sheets/` (titles, skills), `finances/` (PAY-010), the character sheets (Clara new; Elian, Phill, Aven, Villy, Jake, Umbra, Minaga, Valdemar, Gudrun, Mira, Art, Artemis, Eve), `01`, `03`, `04`, `05`, `06`, `07b`, `08`, `09`, `10`, `genesis/` and the reference maps.
**Present:** Phill, Umbra, Villy, Jake, Valdemar, Gudrun, Minaga, Aven, Clara, Mira, Art, Artemis and Eve (the Gentle Vast café).
**Resume:** the Gentle Vast café; see `00_CURRENT_STATE.md`.

## ALT-SYNC-20261205-186 — Export "Refresh Blocked" (5 Dec, canon play)
**Status:** PARTIAL. Next sequence `091`. Promoted into `00` (rotated; old state archived at `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261204-089.md`), the registry (`LOC-the-void`, `LOC-void-base-camp`, `LOC-umbras-restaurant`, `LOC-umbras-private-dining-room`; `CHR-oras`, `CHR-vaelis`, `CHR-elara`, `CHR-liora-order`, `CHR-viridia`; thread cap raised in `scene_registry.py` and `validate_pathweave.py`), `02` (§1.34, Part A), `skill_sheets/Phill_Skills_Reference.md`, `reference/phill/Phill_Pure_Eidolon_Form.md` (the divine form), the character sheets (new: Oras, Vaelis, Elara, Liora (Order student), Viridia; updated: Phill, Umbra, Artemis, Mira, Art, Eve, Novi, Aven, Villy, Jake, Minaga, Valdemar, Gudrun, Clara, Saelira, Duskleaf), voice blocks, `01`, `03`, `04`, `05`, `06`, `07a`, `07b`, `08`, `09`, `10`, `vex_inc/`, `genesis/` and the reference maps.
**Present:** Phill, Umbra, Novi, Villy, Saelira, Aven, Jake, Mira, Art, Eve, Artemis, Clara, Minaga, Valdemar, Gudrun, Elara and Viridia (Umbra's private dining room).
**Resume:** Umbra's private dining room; see `00_CURRENT_STATE.md`.

## ALT-SYNC-20261205-188 — Family developments supported by exact live captures (5 Dec)
**Status:** PARTIAL. Safe facts promoted from CAP-ASC-20261205-000183 (family evening and Novi's two True Blessings) and CAP-ASC-20261205-000185 (Clara Thayne naming exchange). Targets updated: 02_Phill_Stat_Sheet.md (§1.35 and Part A), 01_Character_Bible.md, 03_Relationship_Map.md, 04_Timeline.md, 05_Open_Threads_and_Unfinished_Business.md, 06_Resolved_Threads.md, Clara and Novi character mirrors, 00_CURRENT_STATE.md, 11_LIVE_SESSION_LEDGER.md, transcripts/packages.yaml and the new GAP record.

- **Family facts:** Clara chose to be Phill's sister rather than niece; Jake welcomed her as his sister; Aven calls her Auntie Clara; Clara accepted the Thayne surname as Clara Thayne.
- **Novi's blessings:** Novi voluntarily accepted both parents' prepared True Blessings and chose both as her Chosen; she affirmed that being their daughter remains her favourite title. Phill's skill and title and its five named components are recorded in 02 §1.35. Umbra's prepared skill is named [Shadows of Endless Expression]; no further title/mechanics are inferred.
- **PENDING / source gap (RESOLVED by `ALT-SYNC-20261205-189`; text kept as written):** the exact intervening session after CAP-183 and before CAP-185 was not present. The OOC refresh report CAP-184 is not exact story evidence. The listed local work (Clara's detailed progression assessment, Independent Subjecthood principle and System-native candidates, Covenant skill evolution, title/level calculations, soul-magic lesson and Willow communication) remains unmerged until an exact original chat export or owner-supplied copy is available. Track as GAP-ASC-20261205-001 / ALT-COVERAGE-REPAIR-20261205-017.
- **Transcript indexing:** TX-ASC-20261205-051, -052 and -053 remain semantic_index: pending; sync did not drain the indexing queue. Earlier pending source-incomplete items and ten older named coverage repairs remain unchanged.

## ALT-CP-20261205-092 — Lunch continues: Caleb is told (5 Dec, Day 110)
**Status:** MERGED in the same commit as `ALT-SYNC-20261205-189` (capture, state and registry written together). Endpoint: `TX-ASC-20261205-073` msg 26 (export #602): Caleb clinks his glass with Phill and says he is proud of him; Jake, Villy, Clara and Umbra react. Location: the Order's garden-terrace restaurant (`LOC-order-garden-terrace-restaurant`). Present: Phill (Make Make avatar), Clara, Jake, Villy, Umbra and Caleb. Time: Day 110, 12:00 MST (lunch; Caleb's arrival not separately timed). Registry: `BODY-make-make` now `with` Caleb, last message `TX-ASC-20261205-073 0026`.

## ALT-SYNC-20261205-189 — The Day 110 export "Resume roleplay setup": progression, independent individuals, the Order lesson, wedding plans and Caleb (5 Dec)
**Status:** PARTIAL (the older source-incomplete entries and the transcript indexing backlog remain; all facts below are MERGED). Sources `TX-ASC-20261205-054`..`-073` (602 messages, owner-edited from 610; the OOC `[[sync]]` request and report at #513–#514 excluded). **Targets (all updated and reread):** `02_Phill_Stat_Sheet.md` (§1.36, Part A, header), `skill_sheets/Phill_Skills_Reference.md`, `skill_sheets/Phill_Titles_Reference.md`, `skill_sheets/Phill_Current_Mechanics.md`, `skill_sheets/Phill_Transcendences_and_Core_Path_Skills.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `06_Resolved_Threads.md`, `10_World_Glossary.md`, `finances/00_PERSONAL_TREASURY.md`, `registry/bodies.yaml` (and generated `registry.json`, `LOCATION_LOOKUP.md`), `00_CURRENT_STATE.md`, this ledger, `transcripts/gaps/GAP-ASC-20261205-001.yaml`, `transcripts/packages.yaml`, and the character mirrors Phill, Clara, Caleb, Villy, Jake, Umbra plus new Willow and System-native candidates sheets and `character_sheets/00_Character_Sheets_INDEX.md`.
- **Progression and titles (every figure is the assistant's, accepted in play; marked proposed or newly adjudicated in the source):** DPA-000002 (+388 / +410, Race +399, +1,197 levels to 1,844 / 1,734 / 1,954; combined 5,532); five Unique titles ([The One Who Prevailed Beyond Reality], [Pioneer Beyond the Bounded], [Architect of the Unwritten Cosmos], [A Mind Without a Singular Horizon], later [The Liberator of Unrecognised Existence] with levels to 1,874 / 1,752 / 1,996 and 432,000 free points); Unique Lifeform classification accepted, racial multiplier ×5.5 → ×6.0; Reconciliation 9 effective 749,602,409. **Not promoted as numbers:** exact attribute totals after the Liberator title (the source gave none).
- **Skills:** [Archery Beyond the Foundations of Existence] (Divine Class), [The Answer Beyond Possibility] (Transcendence; still 14), [Covenants Beyond the Foundations of Existence] (Divine Profession); the Principle of Independent Subjecthood (foundational principle, not a skill).
- **System business:** 300 trillion RU Independent Record Reserve (proposed and accepted; nothing withdrawn; RU-to-level figures are models), research partnership, Clara's Oras report, divine realm assessment (no deferred awards).
- **People:** three System-native individuals made independent (no names or forms yet); Clara's own Path (preliminary, no grade); Willow and the instructor's audible-communication Covenant; the Order soul-magic lesson; Sis Sis; Caleb told about the wedding date, custom reality, 18 sextillion credits liquid, resurrection, Clara, divinity and three Chosen.
- **Wedding:** January fifth converted to Day 140 evening; paintball tournament, separate vows, Novi and Aven's arenas; Make Make's timetable (Day 111 10:00–12:00, Day 112 14:00–17:00).
- **Coverage:** `GAP-ASC-20261205-001` and `ALT-COVERAGE-REPAIR-20261205-017` resolved by the exact export.
- **Transcript indexing:** `TX-ASC-20261205-051`..`-073` remain `semantic_index: pending` (callbacks not written); this sync promoted known deltas and did not drain the indexing queue. The ten older named coverage repairs remain open.

## ALT-CP-20261206-093 — Tonken's tea table
**Status:** MERGED by `ALT-SYNC-20261206-190` (facts in `04` 6 Dec, `03`, `01`, the independent-multiverse sheet; no numeric Record debit at CP093: the debit was reconciled later in `02` §1.37)
**Source:** CAP-ASC-20261206-000189, TX-ASC-20261206-001 0001–0574 (six shards), read at 0896d82b9ce902b77ad0e699469e6a321c83d395. Setup 0001–0006; continuation from CP092 at 0007. Do not append overlapping TX-ASC-20261205-074..076 as new scenes. No full sync or backlog closure claimed.

- **Scene and identity (0092–0112, 0474–0486, 0549–0574):** From the observation chamber Phill entered the emotional-suppression fork. He is now visiting that independent multiverse. Local Phill is elsewhere. Keep home observers and counterparts separate. Focus remains tracked via the existing slot. No new home-body allocation inferred.
- **Mechanics (0429–0430, 0441–0450, 0472–0478):** Local Phill chose a C-grade restart with identity preserved. His donated Records plus a portion of the visitor's reserves funded transition under Principle of Uninterrupted Existence. Clara and the local System confirmed independence. The observation bridge allows return home. A persistent link is unresolved. Do not infer a numeric debit or change home levels.
- **Family and threads (0533–0540, 0550–0562):** Two four-thread substitutes went into the past. Local Saelira and Aven returned intact and met Tonken. Do not infer ongoing allocation or transfer home Aven's Chosen status.
- **Equipment (0563–0574):** Visiting Phill brought local Jake to tea and gifted him S-grade Sacred Kestrel. Jake laid out his existing gear. No review yet. No loadout for Villy inferred.
- **For later sync:** review counterpart identities, family and knowledge, bridge and Record accounting, body roster, equipment and transcript indexing. The home lunch clock is the last verified time, not a new reading.

## ALT-CP-20261206-094 — Home after the independent multiverse: the plushie reveal (6 Dec)
**Status:** MERGED in the same commit as `ALT-SYNC-20261206-190`. Endpoint `TX-ASC-20261206-002` msg 0514 (Villy: "Where's my cut?"). Location: Willowmere (`LOC-willowmere-estate`, INFERRED from "home in my multiverse"). Present: Phill, Umbra, Novi, Clara, Jake, Villy. Time: not stated (last confirmed Day 110, 12:00 MST). Registry: `BODY-make-make` moved to Willowmere, `with` the family, last message `TX-ASC-20261206-002 0514`. No new bodies (the date body and the Wyrmgod-lab body recombined).

## ALT-SYNC-20261206-190 — The independent multiverse: Lydia, DPA-000003, Fourth Circle, Little Moon, Gudrun and the local Umbra (6 Dec)
**Status:** PARTIAL (older source-incomplete entries, the ten named coverage repairs and the transcript indexing backlog remain; every fact below is MERGED). Sources `TX-ASC-20261206-001` (CP093) and `TX-ASC-20261206-002` (514 messages; callback 459). **Targets (all updated and reread):** `02_Phill_Stat_Sheet.md` (§1.37, Part A, currency line), `skill_sheets/Phill_Current_Mechanics.md`, `skill_sheets/Phill_Skills_Reference.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `10_World_Glossary.md`, `finances/00_PERSONAL_TREASURY.md`, `finances/01_TRANSACTION_LEDGER.md`, `finances/05_INCOME_AND_EXPENDITURE.md`, `registry/characters.yaml`, `registry/bodies.yaml` (and generated `registry.json`, `LOCATION_LOOKUP.md`), `00_CURRENT_STATE.md`, this ledger, and the character mirrors Phill, Umbra, Clara, Novi, Gudrun, Nevermore Eve and `Independent_Multiverse_Tea_Table.md`.
- **Progression:** DPA-000003 +716 / +1,212 (+964 racial; +2,892) → 2,838 / 2,468 / 3,208 (Second Circle); Records +234tn net (−102tn spent, +480tn generated, 70:30); 706.108tn available; 581tn assimilated → **4,000 / 4,000 / 4,000, Fourth Circle**; 125.108tn left. **Attributes: Reconciliation 10** (owner request after this sync; `02` §1.2): effective 2,295,481,612, covering the Liberator title, DPA-000003 and the assimilation. All figures assistant-modelled, accepted in play.
- **Lydia and contracts:** the local System became independent and named herself Lydia; Genesis Restoration Services and Planetary Commissioning ratified; 19.839 sextillion MC committed, 1.225 sextillion MC/year guaranteed (owner agreed, 0198). **Owner correction (6 Dec, OOC, after this sync):** the stated value counts as received; posted as LIC-006 (+19,839,000,000,000,000,000,000 MC).
- **Money:** PAY-011 to PAY-013 (−162,500 MC); PAY-014 (dinner) UNRESOLVED (no amount). PT-MC 37,698,330,026,297,999,825,018 MC after LIC-006.
- **Relationships:** first date with the local Umbra, approved by the home Umbra; local Gudrun a friend and sparring partner; local Jake, Artemis, Eve, the Wyrmgod and the counterpart family as in `03`. Counterparts carry no home-world knowledge beyond what Phill told them.
- **New registry characters:** `CHR-independent-umbra`, `CHR-independent-gudrun`, `CHR-independent-eve`, `CHR-independent-artemis`, `CHR-lydia`.
- **Owner rulings in the chat:** everyone in the independent multiverse knew Phill before the Sim-Jake divergence (0090–0091); Jake's name is Jake, not Jacob (0184); the Covenant with Artemis is non-divine and voluntary (0050).
- **Indexing:** `TX-ASC-20261206-002` `semantic_index: done` (callback 459, `FIGHT-ASC-0247`..`0248`, `EXP-ASC-0508`..`0516`). `TX-ASC-20261206-001` remains `pending` (not re-indexed here).


## ALT-CP-20261207-095 — Fundamentals of Party Combat: the duel request (7 Dec, Day 111)
**Status:** MERGED in the same commit as `ALT-SYNC-20261207-191` (state and registry written together). Endpoint `TX-ASC-20261207-001` msg 0839: Phill asks the party-combat instructor for a duel; the instructor agrees and asks the conditions. Location: the Order's party-combat training hall (`LOC-order-party-combat-training-hall`, INFERRED). Present: Phill (Make Make), Umbra (Stab Stab), Jake (Pew Pew), Villy (Mix Mix), Valdemar (Bonk Bonk) and Gudrun (Plan Plan), with the instructor. Time: Day 111, 14:00 MST ESTIMATED by the sync (the chat gives no clock; anchors: the 10:00 lecture and the 19:00 dinner). Registry: `BODY-make-make` moved to the hall, `with` Umbra, Jake, Villy, Valdemar and Gudrun, last message `TX-ASC-20261207-001 0839`. No new bodies.

## ALT-SYNC-20261207-191 — Restoration class, Villi and Pockets, Make Make's first lecture, hexagons, Duskleaf, Team Team (7 Dec)
**Status:** PARTIAL (older source-incomplete entries, the ten named coverage repairs and the transcript indexing backlog remain; every fact below is MERGED). Source `TX-ASC-20261207-001` (839 messages; sixteen export chunks re-joined in order; callback 460; `FIGHT-ASC-0249`, `EXP-ASC-0517`..`0520`). **Targets (all updated):** `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `10_World_Glossary.md`, `03_Relationship_Map.md`, `finances/00_PERSONAL_TREASURY.md`, `finances/01_TRANSACTION_LEDGER.md`, `character_sheets/current/Phill_Character_Sheet.md`, `registry/bodies.yaml`, `registry/locations.yaml`. **No stat, level, Record or title change** was made in this export: the Make Make avatar's 100,000 mana and level 161 are the cover persona (`02` §1.36 persona line), and Phill's real totals are unchanged.
- **Day 110 afternoon (flashback, 0031–0242):** the Order's restoration class (poorly pitched: assumed skill-independent casting); Phill's Make Make avatar took fourteen students aside and taught free-form mana (`EXP-ASC-0517`). Kebabs, **Villi** (purple river serpent, 800 MC, PAY-015, now in the Willowmere lake; Villy was told it was his "cousin"; Villy now looks after it grudgingly and Jake visits) and **Pockets** (hoarder, 1,200 MC, PAY-016, a gift to Art, who keeps him and plans a treasure room). Beers by the lake ("to family"), then a quiet evening and grilled fish with Umbra, Jake, Villy, Art.
- **Day 111 (0243–0839):** breakfast with Novi (she is **not** at the Court; she is trialling an apprenticeship with the Pantheon of Life warden, callback 314, 25 Nov; owner correction at 0263). **Retcon (0249): the foundation class is capped at 30 students, including 20 places for developing students; the fourteen from the restoration class are inside the 30.** The lecture at 10:00 (the 5 Dec entrance plan: two dragons, a staircase of butterflies), with Jake attending openly as Jake Thayne, Villy and Phill as themselves, Umbra as Stab Stab, Duskleaf and the alchemy instructor present; the other students were not told Make Make is Phill.
- **Experiments and teaching:** the hexagon fusion trials with Duskleaf, Villy, Jake and Umbra (`EXP-ASC-0518`); Phill's reproducible-recipe test (a "common grade Elixir", then a full annotated recipe) for the beginner alchemy class. A free, open-enrolment 90-minute seminar, **"How and When to Ask 'Why' — A Beginner's Guide to Independent Reasoning"**, is proposed to the administration with Duskleaf's sponsorship; registration next week.
- **Duskleaf learns Phill is a god (0442–0486):** two days a god, **Fourth Circle** (Duskleaf is Seventh Circle; assistant answer to an owner request); Phill lists his deeds (opt-in resurrection by resuming the last causal state, a System-funded trust that covers all but divine beings, independent realities, Oras, Void-dweller language). Duskleaf will collaborate on ingredient extraction and Phill's self-managing, maintainable constructs and arrays.
- **Team Team (0488–0839):** the real members are Phill (Make Make), Umbra (Stab Stab), Jake (Pew Pew), Villy (Mix Mix), **Valdemar (Bonk Bonk)** and **Gudrun (Plan Plan)**, each a mid-D-grade avatar at the house except Jake (B-grade, restricted). They passed **Fundamentals of Party Combat** (D-grade, six students); a combat-healing workshop for whole parties is to be arranged; the instructor (a warrior, defensive combat, no name given) is invited to a 19:00 dinner of pulled pork at Willowmere. Assessments and the match are in `EXP-ASC-0519`, `FIGHT-ASC-0249` and `EXP-ASC-0520`.
- **Multiverse 2 (0019–0030):** Umbra will choose the picnic place and Phill will bring the food (covenant gem messages); Gudrun gave Valdemar the stone he cannot lift.
- **Owner rulings in the chat:** call Jake "Jake", never "Jacob" (0308); do not make Bonk shout constantly (0746); the foundation class is 30 (0249).
- **Items the assistant invented on request (not Primal Hunter canon):** Duskleaf is Seventh Circle; mana-cost tables for Make Make; the lecture script and exercises; the restoration instructor's course content.
- **Coverage:** the export is continuous from CP094. Message 0001 is a start card.
- **Transcript indexing:** `TX-ASC-20261207-001` is `semantic_index: done` (callback 460). `TX-ASC-20261206-001` remains `pending`.
