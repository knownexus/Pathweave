# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest, 18 Dec, after SYNC230):** exact active ledger at `ALT-SYNC-20261218-230` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261218-230.md` (Git blob `d238d0b9a0b73c6b31d389cc99f8b9e908f09f54`). That archive holds the whole previous live file, including the one-line rotated-record pointers for every earlier batch (3 Nov – 14 Dec) and the **chain of earlier rotation notes** (17 Dec back to before 7 Dec, each with its Git blob) in its header line 7. The live file retains current metadata, unresolved coverage, every PENDING/PARTIAL entry and the latest checkpoint and sync entries.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261219-101`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261219-232` (PARTIAL; the 19 Dec export `TX-ASC-20261219-001`…`-050`, indexed by `ALT-INDEX-20261219-001`; checkpointed by `ALT-CP-20261219-101`); earlier `ALT-SYNC-20261218-231` (PARTIAL; the 18 Dec export `TX-ASC-20261218-001`…`-010`, indexed by `ALT-INDEX-20261218-003`; checkpointed by `ALT-CP-20261218-100`); earlier `ALT-SYNC-20261218-230` (PARTIAL; the corrected 20/21 Nov re-exports); earlier `ALT-SYNC-20261217-229` (PARTIAL; owner instruction "index and sync the new transcript"; the 17 Dec export `TX-ASC-20261217-001`…`-031`, indexed by `ALT-INDEX-20261217-001`; checkpointed by `ALT-CP-20261217-099`); earlier `ALT-SYNC-20261216-228` (the 16 Dec export, `-225`…`-228`, checkpointed by `ALT-CP-20261216-098`); earlier `ALT-SYNC-20261214-224` (PARTIAL; checkpointed by `ALT-CP-20261214-097`); earlier syncs back to `-190` (rotated; see the archives). Older source gaps, the ten named coverage repairs and the indexing backlog remain.
- Next checkpoint sequence: `102`
- Pending/PARTIAL ASCENDANT checkpoints: the earlier source-incomplete late-evening entry remains PENDING; GAP-ASC-20261205-001 is resolved; older source gaps remain unresolved. The Day 110 facts are merged (`ALT-SYNC-20261205-189`); exact attribute totals after [The Liberator of Unrecognised Existence] are an open item (`02` §1.36). CP093 and CP094 are merged (`ALT-SYNC-20261206-190`). Only resume point: ALT-CP-20261206-094 in 00_CURRENT_STATE.md.
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`. (`ALT-COVERAGE-REPAIR-20261205-017` was resolved by `ALT-SYNC-20261205-189`.)

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261218-230:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261218-230.md` (Git blob `d238d0b9a0b73c6b31d389cc99f8b9e908f09f54`); it holds every rotated-record pointer batch removed from the live file (3 Nov – 14 Dec).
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

## ALT-CP-20261214-097 — Willowmere kitchen, Day 114, 07:00 MST (`TX-ASC-20261214-001` msg 0348)
**Status:** PENDING (scene-save at Day 114, 07:00 MST; every fact MERGED by `ALT-SYNC-20261214-224` and `ALT-SYNC-20261213-223`; no new facts). Full text in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261216-228.md`. Registry: focus body `BODY-umbra`, `BODY-mira-home`, `LOC-pit-of-minagi`.

## ALT-CP-20261216-098 — the terrace of Villy's divine realm, Day 115 afternoon (`TX-ASC-20261216-050` msg 0025)
**Status:** PENDING (scene-save at Day 115, 15:00 MST, clock time set by the owner; every fact MERGED by `ALT-SYNC-20261216-226`…`-228`; no new facts). Full text in the archive above. Registry: `BODY-primordial-manifestation` focus body (1,000,000 threads), `BODY-umbra` active as "Ash", `LOC-villys-realm-terrace`, six Primordials; thread total 1,493,544. Judgment calls inferred (the regular body is the Ash body; Eric and Harry not registered).

## ALT-SYNC-20261216-228 — 16 Dec export "Branch · Roleplay Paused" (`TX-ASC-20261216-001`…`-050`; `ALT-SYNC-20261216-225`…`-228` / `ALT-INDEX-20261216-001..003`)
**Status:** PARTIAL (checkpointed by `ALT-CP-20261216-098`). Indexed (callbacks 050–099; `EXP-ASC-0597`…`-0628`; `FIGHT-ASC-0278`). Promoted by owner instruction (`-226`, `-227`, `-228`) into `01`–`05`, `10`, `finances/`, `vex_inc/`, the sheets and four files under `reference/continuity/`; not promoted (owner-agreed): the GM's retracted "Grandfather" lines and GM items flagged unverified. Open items moved to `05`. Verified on `main`: the Willowmere kitchen registration (`7be642f`). Player ruling: Umbra does not call Jake "Jacob". Full text: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261216-228.md` (blob in the note above).

## ALT-CP-20261217-099 — the restorative consultation space, Day 115 afternoon into evening (`TX-ASC-20261217-031` msg 0060)
**Status:** PENDING (scene-save; every fact is already MERGED by `ALT-SYNC-20261217-229`; no new facts). The export gives no clock time; the owner set **Day 115, 20:00 MST** after the checkpoint. Saved: `00_CURRENT_STATE.md` (resume instruction, roster, Scene IDs; exact prior state at `state_archive/00_CURRENT_STATE_THROUGH_ALT-SYNC-20261217-229.md`), `registry/bodies.yaml` (focus body `BODY-primordial-manifestation` now with Clara; `BODY-umbra` (Ash) paused), `registry/locations.yaml` (`LOC-restorative-consultation-space`, inferred). **Judgment calls (inferred):** the regular Phill is the focus body; Vex, the porgs and the intervention manifestations are not registered (thread counts unstated). Thread total 1,493,544.

## ALT-SYNC-20261217-229 — 17 Dec export "Resume saved scene" (`TX-ASC-20261217-001`…`-031`; `ALT-INDEX-20261217-001`; Day 115 afternoon to evening)
**Status:** PARTIAL (checkpointed by `ALT-CP-20261217-099`). Indexed (callbacks 486–516; `EXP-ASC-0626` completed, `-0629`…`-0637`; `FIGHT-ASC-0279`…`-0281`; all 31 packages `done`; the 16 Dec chunk numbers 050–099 duplicate older files and were left as they are). **Promoted by owner instruction ("index and sync the new transcript", the 16 Dec exclusion rules applied)** into `01`–`05`, `10`, `registry/characters.yaml` (Inmortau, Yggdrasil), the Primordials, Umbra and Clara sheets, `reference/phill/Phill_Crafting_Projects.md` and two files under `reference/continuity/` (`Day_115_Stormild_…`, `Day_115_Restorative_Choice_…`): the windfriend oath, Umbra's public announcement, Pip, Yggdrasil, **the Egg won (Terry the Egg)**, JSG, the Restorative Choice trials and architectures, the amended Accords (Phill the thirteenth guarantor), the drone, three gods stripped to E-grade (marbles), the first restorations. **Recorded as GM-provisional:** the drone's S-grade/Divine rating; 46.8 trillion MC; the Titan's 2.84 billion Strength (owner-authorised model). **No retractions or conflicts found** (1.155 quadrillion is per attribute). **Later (17 Dec):** the live captures `TX-ASC-20261216-051`…`-053` (`CAP-…000192`…`000194`) were indexed (callback 517) as an alternate branch of the same chat (different concession order, an invented egg Identify); not promoted. **Open (`05`):** Inmortau unaware the porgs were Phill and Stormild; Ash unknown to Yggdrasil and Inmortau; interventions, restitution, the Pantheon consultation, the Risen individual trial, the Matron's choice, the Dina date; `ALT-CP-20261214-097` and `ALT-CP-20261216-098` PENDING.

## ALT-SYNC-20261218-230 — corrected re-exports of 20 and 21 Nov (`TX-ASC-20261120-025`…`-054`, `TX-ASC-20261121-025`…`-054`; `ALT-INDEX-20261218-001`, `-002`)
**Status:** PARTIAL (no live scene change; last checkpoint `ALT-CP-20261217-099`). Owner: "Do a full [[sync]] to promote the corrected transcript facts." The re-exports replace the scrambled `TX-ASC-20261120-001`…`-024` and `TX-ASC-20261121-001`…`-023` (kept, superseded); 60 packages `done`, callbacks 272–286 and canon citations re-pointed. **MERGED** into `01`, `03`, `04`, `05`, `08` and the Dina/Umbra mirrors: Dina has never kissed anyone and wants her first kiss with Phill (`TX-ASC-20261120-027` 0020, 0022); Art excludes Villy as overseer (Dina's uncle by marriage; `-026` 0016); Dina wrote to Minaga (`-040` 0004); Novi's introduction is optional (`-052` 0012); the Matron's last words are "You really… …meant it." (`TX-ASC-20261121-027` 0008); the 20 Nov export ends in a **not-canon** `/noncanon` sandbox (`-054`). Mechanics already matched.

## ALT-CP-20261218-100 — the circle around Terry the Egg, Day 115 evening (`TX-ASC-20261218-010` msg 0032)
**Status:** PENDING (scene-save; every fact is already MERGED by `ALT-SYNC-20261218-231`; no new facts). The export gives no clock time and the owner has not set one, so the owner set the **Time to Day 115, 21:00 MST** after the checkpoint. Saved: `00_CURRENT_STATE.md` (resume instruction, roster row, Scene IDs; the exact prior state is in git and `state_archive/00_CURRENT_STATE_THROUGH_ALT-SYNC-20261218-230.md`), `registry/bodies.yaml` (focus body `BODY-primordial-manifestation` now at `LOC-terry-the-egg-circle` with Clara, Jake, Artemis, Stormild, Villy, Minaga, Valdemar, Umbra, Rigoria, Eversmile and Aeon), `registry/locations.yaml` (`LOC-terry-the-egg-circle`, inferred; parent Villy's divine realm). **Judgment calls (inferred):** the regular Phill is the focus body (as at CP099); "present" is limited to the Primordials the export names; Gwyndyr has left; the Wyrmgod, the Holy Mother, the Daofather, the Titan, Inmortau and Yggdrasil are not named in the circle.

## ALT-SYNC-20261218-231 — 18 Dec export "storrrryyyy" (`TX-ASC-20261218-001`…`-010`; `ALT-INDEX-20261218-003`; Day 115 evening)
**Status:** PARTIAL (checkpointed by `ALT-CP-20261218-100`). Owner instruction: "Review each file, index, sync and update the repo." All ten parts (550 messages as exported; 548 after the owner removed #549–#550, 18 Dec) were read in full, imported (`TX-ASC-20261218-001`…`-010`, orders 1188–1197), indexed (callbacks 518–527; `EXP-ASC-0638`…`-0643`; `FIGHT-ASC-0282`…`-0285`; all `semantic_index: done`). **MERGED** into `01`, `02` (§1.44), `03`, `04`, `05`, `08`, `10`, the Jake, Artemis, Clara, Primordials and Phill mirrors, the new `character_sheets/current/Gwyndyr_Character_Sheet.md` (with its registry entry, index line and provisional voice block), `reference/phill/Phill_Crafting_Projects.md` and `reference/continuity/Day_115_Gwyndyr_the_Biggerest_Bestest_Bow_and_the_Archery_Contest.md`: the Biggerest Bestest Bow (numbers open), Gwyndyr's first meeting and the Decent Bow, the arena, Jake's win and Phill's three wins, the contest, Phill's own accounts, Gwyndyr learning Phill is the Unbound, the owner rulings, the completed initial intervention phase. **Recorded as GM-provisional:** every contest score; Gwyndyr's voice; the bow's properties (GM design, accepted in play, numbers unresolved); Stormild's forms (GM lore check). **Flagged, not promoted:** voice drift (Jake's 🦊 Vex icon, Clara's swearing, Jake's and Clara's "Lu"); the GM's web-sourced bowyer lore; the removed replay (#549–#550); the pasted recap; a second Godqueen kill ("first" is wording); Gwyndyr's relationship status. **Othar (owner ruling, 18 Dec):** a combination of Authority and Desolation, so no discrepancy. **Not cross-checked:** Phill's recollection of how he first severed a relationship (chapters). **Open (`05`):** Jake's bow reveal; the Gwyndyr recordings and a rematch; the Accords debrief and restitution; the Accords debrief is the next beat (the owner set the Time to Day 115, 21:00 MST after CP100).

## ALT-CP-20261219-101 — Phill's personal botanical laboratory, Day 115 night (`TX-ASC-20261219-050` msg 0062)
**Status:** PENDING (scene-save; every fact is MERGED by `ALT-SYNC-20261219-232`; no new facts). The export gives no clock time and the owner has not set one, so the **Time stays Day 115, 21:00 MST** (flagged: two dilated preparation hours and the duels have passed in-scene). Saved: `00_CURRENT_STATE.md` (resume instruction, roster row, Scene IDs; the exact prior state is in git and `state_archive/00_CURRENT_STATE_THROUGH_ALT-SYNC-20261218-230.md`), `registry/bodies.yaml` (focus body `BODY-primordial-manifestation` now at `LOC-phill-personal-botanical-laboratory` with Umbra, Mira, Dina, Yggdrasil, Stormild, Jake, Villy, Minaga, the Wyrmgod, Aeon, the Titan and Eversmile), `registry/locations.yaml` (`LOC-phill-personal-botanical-laboratory`, inferred; parent `LOC-phill-facility`). **Judgment calls (inferred):** the regular Phill is the focus body (as at CP099 and CP100); "present" is limited to those the export names on the tour; Clara, Artemis, Valdemar, Rigoria, the Holy Mother, the Daofather and Inmortau are not named; the Genesis manifestation and Mira's assistant manifestation are not registered (thread counts unstated).

## ALT-SYNC-20261219-232 — 19 Dec export "Pathweave connection" (`TX-ASC-20261219-001`…`-050`; `ALT-INDEX-20261219-001`; Day 115 evening to night)
**Status:** PARTIAL (checkpointed by `ALT-CP-20261219-101`). Owner instruction: "Review these transcripts, sync them. Ensure they are properly processed and canon updated." All 50 parts (1,828 messages; no repeats removed) were read in full, imported (`TX-ASC-20261219-001`…`-050`, orders 1198–1247), indexed (callbacks 528–542; `EXP-ASC-0644`…`-0664`; `FIGHT-ASC-0286`, `-0287`; all `semantic_index: done`). **MERGED** into `01`–`05`, `08`, `10`, the Phill, Primordials, Clara, Dina, Mira, Jake, Umbra and Villy sheets, `reference/phill/Phill_Crafting_Projects.md` and two new files under `reference/continuity/`: the replays and plushies; the Accords restitution (eight marbles, 1,694.01 trillion RU; Case 003, five gods reduced to E-grade); Phill's Eidolon disclosure and auditor role; the System's independence; the duel and rematch against the Twelve Primordials; the research collaborations; Genesis (10²¹:1, facility 10²⁴:1); Axiomorph, the potion prototype, elemental languages; the facility tour, restored flora, the Dina date, Mira and the reproductive diagnostics. **Recorded as GM-provisional:** every valuation, recovery percentage, research timing and System result; the new flora, dryad and elemental reproduction lore, the midwifery profession's ladder; the Case 003 numbers. **Reconstructions kept out of source evidence (flagged):** the sealed bets (owner: "yes, do so"); the topiary warden recording (owner request; the original reply is a transcript gap in `TX-ASC-20261120-035`); "The last herd" (owner-authored backstory). **Flagged, not promoted:** the 🦊 Vex icon used for Clara, Dina, Stormild and Valdemar; the GM's masculine pronouns for Rigoria and Yggdrasil; the fox ears given to Mira (owner: wood elf); Mira's "I married your sense of humour" (wording only); the GM's mid-scene pauses to re-ground. **Not cross-checked:** Villy's "ninety-two eras" for Valdemar; Eversmile's 19 intermediaries against the earlier 17 + 2. **Open (`05`):** the Dina date (Day 116 evening); restitution delivery; a third round; the research projects; Umbra's bow; the Vaelis meeting and the elemental tea party; the pygmy world tree; the Time (no clock time given).
