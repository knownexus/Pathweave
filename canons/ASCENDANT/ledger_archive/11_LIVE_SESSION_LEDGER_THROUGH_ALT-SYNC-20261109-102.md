# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger immediately after `ALT-SYNC-20261108-100` is archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261108-100.md` (Git blob `1aa550bc6613ae90406bd8910a8edf0ca0c12368`). Its MERGED entries and historical context remain authoritative evidence there. Prior rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261107-098.md` and earlier pointers in the archived ledger.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261109-041`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261109-102` (`PARTIAL — five source-grounded 9 Nov deltas merged; prior checkpoint-provenance and named coverage repairs remain unresolved`)
- Next checkpoint sequence: `042`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger archive through ALT-SYNC-20261108-100:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261108-100.md` (exact Git blob `1aa550bc6613ae90406bd8910a8edf0ca0c12368`), containing the full MERGED record and all pre-rotation sections. Older archive pointers preserved therein.
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261107-098.md`.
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

## ALT-CP-20261031-031 — Academy dorm common area — dare game checkpoint after Umbra's nickname dare
**Status:** PENDING (historical checkpoint; later exact sources and `ALT-SYNC-20261101-062` promoted much of this span, but this checkpoint has not been reclassified wholesale because its original UNKNOWN-coverage provenance must remain explicit).
**Capture:** `CAP-ASC-20261031-000054`; original exact body preserved in the pre-sync ledger archive.
**Key retained facts:** corrected dare order Caleb → Jake Thayne → Phill → Umbra → Caleb; Jake's sincere insult-first compliment to Phill; Phill's deliberately bad Academy-rule sales dare; Umbra's dare nicknames Troublebug/Foxling/Button/Shadelet. The provisional endpoint from this checkpoint is superseded by later live play.

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034
**Status:** PARTIAL; no story advancement.

**Actions:** imported `TX-ASC-20261102-026`/`-027` (commit `86b7984`); indexed (chunks `140`–`142`) and marked `TX-ASC-20261102-016`–`-027` done (`-013`–`-015` were indexed by `ALT-INDEX-20261102-003`); recorded and promoted CP034; rotated the ledger (exact copy: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`) and the state (`state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261102-033.md`). No fights. **Left PENDING:** B-grade Class per-level bonuses (not established); `ALT-CP-20261031-031`; older coverage repairs; index backlog `TX-ASC-20261101-006`–`-008` (content covered by `TX-ASC-20261102-011`).

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced, endpoint advanced
**Status:** PARTIAL; no story advancement.

**Actions:** merged `main` (CAP-079); the CI importer had numbered the CAP-079 package `TX-ASC-20261102-026`, colliding with the owner-export package, so it is renumbered **`TX-ASC-20261102-028`** (package order fixed). Imported `TX-ASC-20261102-029` (8 msgs; follows `-027`; msgs 0001-0005 = CAP-079 msgs 0011-0015); indexed (chunk `143`); marked `-028`/`-029` done. **CP034 endpoint extended (not a new checkpoint):** 1,000-chip buy-in, Umbra about 400, Phill over 7,000 (rebuys), pair-of-2s hand against Jake; Sable introduced to Eve, Art, Artemis and Mira (8,300 chips); Caleb "tried to sue" Sable. | targets: `00_CURRENT_STATE.md`, `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, `09_Open_Questions.md`, `character_sheets/current/Sable_Character_Sheet.md`, mirrors

**Left PENDING:** as `ALT-SYNC-20261102-081`.

## ALT-SYNC-20261103-083 — Art and Phill's private evening
**Status:** PARTIAL. Promoted ALT-INDEX-20261103-001, -002 and -003 to Character Bible, Relationship Map, Timeline, Art's dedicated character sheet, and live scene state. Evidence: TX-ASC-20261103-001 through -007. No story advancement or new checkpoint; this separate maintenance chat has no unsaved in-character scene. Older coverage repairs, CP031 provenance, and unsettled B-grade class bonus remain unresolved. Semantic-index backlog was zero at sync start.

## ALT-SYNC-20261103-084 — Academy arrival, breakfast kitchen and retirement cake
**Status:** PARTIAL; both Academy discoveries promoted into timeline, threads, Art mirror, current state and Phill's crafting-project reference. Original duplicate ledger ID for the second discovery disambiguated as ALT-INDEX-20261103-005. No new in-character activity or checkpoint. Older unresolved coverage, provenance and class-bonus matters remain PENDING. Sources TX-ASC-20261103-008 through -011.

## ALT-CP-20261103-035 — Academy breakfast, cake and pre-lecture classroom
**Status:** SAFE SCENE FACTS MERGED by `ALT-SYNC-20261103-087`; literal transcript provenance **PENDING REPAIR**. Checkpoint and safe sync changes land together in one operation.
**Sources:** active visible conversation after CAP-ASC-20261103-000090; CAP-ASC-20261103-000091 PARTIAL (later OOC owner approval, one non-verbatim assistant timetable block); missing intervening literal messages recorded as `GAP-ASC-20261103-001`. No exact missing dialogue reconstructed.
- [scene] Supervisor **Bram**, after-class culinary class accepted; eight shadows this breakfast, conditional twelve next service; four-person special breakfast. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.
- [craft] Adrian Vale's decorated chocolate cake complete; delivery pending. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `reference/Phill_Crafting_Projects.md`.
- [scene] Four academy covers seated near front of Three Shadows founding lecture before it begins; independent Nessa attendance and secrecy still govern; Nessa's entry into the classroom not yet shown. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.

## ALT-SYNC-20261103-087 — Academy morning continuation
**Status:** PARTIAL. The above safe scene facts were merged into their authority/domain and cover/crafting reference targets. Art's approved Nessa registration, Room 224, separate classroom placement and timetable, and Brynn rename were **already MERGED** at `ALT-SYNC-20261103-085` and `-086`; do not duplicate them. No numerical mechanics, skills, inventory, equipment, or new relationship changes.
**Coverage:** `CAP-ASC-20261103-000091` verified as a file with **PARTIAL** scope, and one assistant message is non-verbatim. `transcripts/gaps/GAP-ASC-20261103-001.yaml` and `reference/TRANSCRIPT_GAP_AUDIT.md` mark the unsolved exact-text issue. Historical coverage repairs and other PENDING/PARTIAL entries remain unchanged. `ALT-CP-20261031-031` stays provenance-pending; the currentization bonus question remains unresolved. Every new target is checked after commit.

## ALT-SYNC-20261103-088 — Same-day transcript review and retirement-cake correction
**Status:** PARTIAL (maintenance only; no story advancement, endpoint unchanged from `ALT-CP-20261103-035`). **Review:** all twelve 3 November packages (`TX-ASC-20261103-001`–`-012`) are now `semantic_index: done`; SYNC083–087 promotions spot-checked in current state, timeline, open threads, cover records, the Academy domain file and the crafting reference. **Correction:** the retirement cake's recipient is **Keth Varun** (mock "retirement" tea), not student Adrian Vale. That name came from assistant narration in `CAP-ASC-20261103-000088` and was carried into `ALT-INDEX-20261103-004`/`-005`, `ALT-CP-20261103-035` and SYNC084/087. Those older entries are kept as written; live targets updated: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `reference/Phill_Crafting_Projects.md`, callback index `141`. **Still open:** `GAP-ASC-20261103-001` (original export needed), older coverage repairs, `ALT-CP-20261031-031` provenance, currentization bonus question. Semantic-index backlog is **zero** (the current-state note that `TX-ASC-20261101-006`–`-008` were pending was stale; corrected).

## ALT-SYNC-20261104-089 — Owner export: Academy lesson day
**Status:** PARTIAL (all safe known facts from this export merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md` (phasing armour Divine; Assassin Trap naming), `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` (CP035 "Immediate classroom" superseded), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `character_sheets/covers/Nessa_cover_of_Art.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `court_of_shadows/03_Classes_and_Lecturers.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `reference/Phill_Crafting_Projects.md`, callbacks `146`–`149`, `transcripts/packages.yaml` (`TX-ASC-20261104-001`–`-005` done). **Open / owner questions:** Umbra's dagger count (three in canon vs OOC "2 knives"); the Vex courier product line needs a corporate write-up. **Still open from before:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, currentization bonus question. Semantic-index backlog: zero.

## ALT-SYNC-20261105-094 — Owner export: Odyssey Suit testing and Varun's tea
**Status:** PARTIAL (all safe known facts from this export merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` (CP036 immediate item and the tea superseded), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/03_Classes_and_Lecturers.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `reference/Phill_Crafting_Projects.md`, callbacks `150`–`152`, `transcripts/packages.yaml` (`TX-ASC-20261105-001`–`-003` done). **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question. Semantic-index backlog: zero.

## ALT-SYNC-20261106-096 — Owner export: Vhalis, Sir Eggward, Villy and Viridia
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md` (ball adjudicated; egg provenance), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, character sheets (Jake Thayne, Villy, Artemis), `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/03_Classes_and_Lecturers.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `reference/Phill_Crafting_Projects.md`, callbacks `153`–`158`, `transcripts/packages.yaml`. **Owner questions:** whether Phill's Academy restriction was re-applied; Jake's possible title; the ball; Eli's 15M. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question. Semantic-index backlog: zero.

## ALT-SYNC-20261107-098 — Owner export: pastries, Shadow Realm, Professor Duck
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `reference/Phill_Crafting_Projects.md`, callbacks `159`–`162`, repo `reference/EXPERIMENT_INDEX.md` (+ CI-built list), `transcripts/packages.yaml`. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question. Semantic-index backlog: zero.

## ALT-CP-20261108-040 — Ward orientation walk
**Status:** MERGED by `ALT-SYNC-20261108-099`. Endpoint: `TX-ASC-20261108-006` msg 0063 (the guide begins reasoning about the conductive stick).

## ALT-SYNC-20261108-099 — Owner export: Jake restored, classes, Vex fox, wards
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md` (restoration executed), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, character sheets (Jake Thayne, Artemis, Villy), covers (Jake, Nessa), `court_of_shadows/02_…` and `03_…`, `vex_inc/07_…` and `08_…`, `reference/Phill_Crafting_Projects.md`, callbacks `163`–`166`, repo `reference/EXPERIMENT_INDEX.md` (+ list), `transcripts/packages.yaml`. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261108-008 — Owner Jake Thayne Strength correction requiring stat reconciliation
**Status:** RESOLVED (owner ruling, 9 Nov, after `ALT-SYNC-20261109-101`): the profile's **45,477** is correct; "45,000" was the owner simplifying. No stat change.
**Source:** `TX-ASC-20261108-014` msg 0013: owner OOC `Jakes is 45,000`; subsequent msg 0014 has Charlie report "Forty-five thousand".
- [mechanics/correction] Owner directly gives **Jake Thayne Strength = 45,000**, while `character_sheets/system_profiles/Jake_Thayne_System_Profile.md` currently lists **45,477** (older level-349 profile). Preserve this exact conflict for reconciliation rather than silently changing a historical/status snapshot or overriding the owner's in-chat correction. No changes to Phill's authoritative stats. Targets: `character_sheets/system_profiles/Jake_Thayne_System_Profile.md` if this is meant as new current Strength, `08_Retcons_and_Corrections.md` if a correction is confirmed; check established stat scope and whether this was an approximation during `[[sync]]`.

## ALT-SYNC-20261108-100 — Academy tour, stealth, archery, prototypes and debrief
**Status:** PARTIAL — the 15 November 8 entries listed here are **MERGED** into their canonical authority targets and subordinate mirrors; older unresolved ledger/provenance remain.
**Merged:** ALT-INDEX-20261108-002, ALT-INDEX-20261108-003, ALT-INDEX-20261108-004, ALT-INDEX-20261108-005, ALT-INDEX-20261108-006, ALT-INDEX-20261108-007, ALT-INDEX-20261108-009, ALT-INDEX-20261108-010, ALT-INDEX-20261108-011, ALT-INDEX-20261108-012, ALT-INDEX-20261108-013, ALT-INDEX-20261108-014, ALT-INDEX-20261108-015, ALT-INDEX-20261108-016, ALT-INDEX-20261108-017.
**Sources:** `TX-ASC-20261108-007`–`-022` (callbacks 167–173). No transcript payloads or package statuses altered. No external source facts silently assumed.
**Still PENDING:** `ALT-INDEX-20261108-008` (Jake Thayne Strength owner 45,000 vs older profile 45,477, unresolved scope), `ALT-CP-20261031-031` evidence status, older named GAP/coverage-repair items. Later transcript-index backlog remains independent.
**Boundaries:** no 1M credit payment observed, new Court contract, tested ward-orb effectiveness, formal Academy enrolment, new System skill, future exercise completion or answer to latest tea/next-stop question. Current checkpoint CP040 retained; live endpoint currentized from indexed source without a new capture.

## ALT-INDEX-20261109-001 — Owner export overlap, tea break, analysis section, pool and billiards
**Status:** MERGED by `ALT-SYNC-20261109-101`.
**Sources:** `TX-ASC-20261108-023`/`-024` (callback 174) and `TX-ASC-20261109-001`–`-005` (callbacks 174–175). Export msgs 3–211 = `TX-ASC-20261108-007`–`-022` (already merged by SYNC100, not re-indexed); 211–237 = `-023`/`-024`; 239–322 new. No fights. Experiments `EXP-ASC-0135`–`0139`.
- [story] Tea break and Vex Inc explanation; disclosure dilemma; "strongly evidenced"; IA-017 and IA-042; analysis-instructor recommendation; pool; guide named Oren Thale; billiards; Phill's private marriage remark to Eli.
- [corrections] pacing (~3 s), "darling" only for Phill, all four fully enrolled, no room-number recitation, ten years = nightly pool.

## ALT-CP-20261109-041 — Billiards room, recreation complex
**Status:** MERGED by `ALT-SYNC-20261109-101`. Endpoint: `TX-ASC-20261109-005` msg 0069 (Eli mid-reply to Phill's marriage remark).

## ALT-SYNC-20261109-101 — Owner export: tea, analysis cases, pool and billiards
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/02_…` and `03_…`, `vex_inc/07_…`, callbacks `174`–`175`, repo `reference/EXPERIMENT_INDEX.md` (+ list), `transcripts/packages.yaml` (`TX-ASC-20261108-023`/`-024`, `TX-ASC-20261109-001`–`-005` done). **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261109-002 — Phill's private domestic/marriage hopes; Umbra overhears
**Status:** MERGED at `ALT-SYNC-20261109-102` (source-indexed, not promoted to relationship authority).
**Sources:** `TX-ASC-20261109-006` msgs 0002–0010, 0017; `TX-ASC-20261109-007` msgs 0001–0004; callback `176`.
- [relationship, privately expressed] Phill quietly tells Eli/Caleb (a married father) that he imagines Umbra as wife and himself as husband, and finds meaning in a shared ordinary life with her: reading, paperwork, their work, conversation, quiet co-presence while respecting her independent Court leadership. He differentiates the distinctive qualities of Artemis, Art, Mira, Eve and Umbra without declaring any other relationship lesser or disposable. Eli responds supportively but makes no decision for them. **There is no actual proposal, engagement, marriage agreement, disclosure to other partners or change in formal status.** Targets: `03_Relationship_Map.md`, `01_Character_Bible.md` only if important, `04_Timeline.md`, Phill/Caleb dedicated mirrors as needed.
- [knowledge, agency] Owner OOC says Umbra, a goddess only about 3 m away, **hears every word**, while successfully masking her reaction. Her inner narrated response suggests she is genuinely moved and privately open to considering such a future, but explicitly distinguishes his hope from a proposal. **Only Umbra acquires overheard knowledge; neither Phill nor others are shown to know she heard, nor does Eli's confidential chat automatically become shared information.** Targets: `03_Relationship_Map.md`, `01_Character_Bible.md` if relevant, Umbra dedicated mirror, `04_Timeline.md`.

## ALT-INDEX-20261109-003 — Proposed Caleb family-home independent teleport link, consent and permissions pending
**Status:** MERGED at `ALT-SYNC-20261109-102` (proposed personal connection; not engineered, tested or installed).
**Sources:** `TX-ASC-20261109-006` msgs 0011–0016; callback `176`; `EXP-ASC-0140`.
- [proposal / mechanism] Phill proposes a reusable self-controlled teleport connection exclusively keyed to Caleb/Eli, that Caleb could activate independently, use for travel to and from his family, and permanently close (requiring Phill to reinstate). Phill states the design would prevent normal following and bypass wards, even Divine-Realm barriers, but **these are untested proposal claims at this source, not a new adjudicated mechanical ability or a working Court installation**. Caleb says it could help him spend ordinary family time but requires home/family consent, endpoint security, operational limits and official Academy/Court permission. He expressly rejects clandestine use just because detection could be avoided. **He intends to seek approval and consult family; no approval, household consultation outcome, commitment or construction occurs.** Targets: `05_Open_Threads_and_Unfinished_Business.md`, `04_Timeline.md`, `reference/Phill_Crafting_Projects.md` **after higher-authority promotion** if treated as active proposal, relevant dedicated Caleb mirror. Mechanics sheet only if later tested/clarified.

## ALT-INDEX-20261109-004 — Vi's pool victory, premature eulogy and Artemis visit request
**Status:** MERGED at `ALT-SYNC-20261109-102` (source-indexed narrative event and captured scene endpoint).
**Sources:** `TX-ASC-20261109-007` msgs 0003–0015; `TX-ASC-20261109-008` msgs 0001–0017; callback `176`.
- [scene] Vi continues playing pool against Charlie and enjoys shot-sequence planning; Phill gives a comedic funeral speech while match is still going. Later, prompted by OOC request, Phill gives a more elaborate fictional eulogy recounting Charlie potting the white and black after an impressive cut; **Vi states she won**. There is no in-between detailed adjudication of the `-007` final prediction of a 2 cm miss, and that prediction should not be upgraded to a confirmed event. Charlie remains **alive**; mock grief, Charlie's grumbling, Eli's laughter and Vi's participation are a prank, not a real death or tragedy. Targets: `04_Timeline.md`, `03_Relationship_Map.md` only if meaningful, Academy recreation references and relevant cover mirrors.
- [contact / scene endpoint] Phill produces a bouquet and privately messages Artemis via Chosen Covenant, asking to visit with Umbra and Jake Thayne because of "news." Artemis says yes and asks whether anything is wrong, unaware from her reply that the subject is the mock pool funeral. Phill's final captured action is using shadows to connect to **Jake Thayne and Umbra**, initiating teleport to Artemis. **No arrival or Artemis reaction occurs in this captured evidence, and Eli is not among the named travellers.** Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `00_CURRENT_STATE.md` only during checkpoint/sync. Do not invent actual death or completed transit.

## ALT-INDEX-20261109-005 — Charlie's mock wake continues; social bar reached
**Status:** MERGED at `ALT-SYNC-20261109-102` (evidence indexed, no long-term promotion).
**Source:** `TX-ASC-20261109-009` msgs 0001–0008; callback `177`; earlier package `TX-ASC-20261109-008` ends on attempted transit to Artemis.
- [scene] The group jokingly calls Charlie dead/resurrected after his pool defeat; Charlie playfully claims he met Artemis and received cue-ball advice. **Not an actual death, resurrection or confirmed afterlife visit.** They debate drinks without on-page payment. Owner OOC explicitly places Phill/Jake, Vi/Umbra, Charlie/Jake Thayne and Eli/Caleb in a bar with Oren Thale guiding them there. A bartender and other patrons are present; no drink purchase is confirmed. **Exact intervening Artemis-visit dialogue/return transit between `-008` and `-009` is uncaptured**, not reconstructed. Vi wants a possible pool rematch with Charlie, not scheduled. Targets: `04_Timeline.md`, Academy recreation references if relevant, `00_CURRENT_STATE.md` only during future checkpoint/sync.

## ALT-INDEX-20261109-006 — Actual witnessed proposal: Phill and Umbra are engaged
**Status:** MERGED at `ALT-SYNC-20261109-102` (source-grounded significant relationship change; not yet long-term promoted).
**Source:** `TX-ASC-20261109-009` msgs 0009–0019 (specifically Phill proposes msg 0017, Umbra's accepted answer msg 0018, Phill kisses msg 0019); callback `177`. Context: private discussion `TX-ASC-20261109-006`, overhearing `-007`.
- [knowledge] Umbra tells Phill she heard his intimate hopes about marriage and happy shared domestic routine while retaining her Court independence; Phill now knows she overheard. She cherishes the idea but initially does not treat the overheard conversation as a proposal. He confirms his feelings; they discuss a **hypothetical** proposal, their other partners, daughter, duties and mutual independence. She says she would accept sincerely.
- [engagement] Then Phill **actually kneels and asks Umbra to marry him**, with the two brothers as witnesses; he mouths her real name instead of speaking it. **Umbra explicitly and unequivocally says yes**, using "Yes, Phill. I will be your wife." They kiss and she is happy; Phill says "Me too" and kisses her. **Engaged, not married**. No ring, date, ceremony, Court announcement, formal title or change to other established partners. Umbra's agency and conditions for an independent married life remain intact. Targets: higher-authority `03_Relationship_Map.md`, `01_Character_Bible.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`; real Phill/Umbra dedicated sheets, then Jake/Vi cover mirrors once high-authority updates verified.
- [knowledge/cover] Brothers Charlie/Jake Thayne and Eli/Caleb witness the proposal and know of their engagement. Vi's answer **speaks the real name "Phill" in a bar with patrons**, although he mouths "umbra" silently. Whether non-group patrons/staff/Oren heard or recognised the cover breach risk is **not established**. Do not infer public identity exposure or perfect secrecy. Keep Art/Nessa's hidden identity separate. Targets: `05_Open_Threads_and_Unfinished_Business.md` and cover/knowledge records at future sync.

## ALT-SYNC-20261109-102 — domestic/marriage hopes, Caleb link, pool and accepted engagement
**Status:** PARTIAL — all five newly selected PENDING source-index entries **MERGED** into authoritative canon, current state and appropriate mirrors; older unresolved provenance/coverage remains.
**Merged:** ALT-INDEX-20261109-002, ALT-INDEX-20261109-003, ALT-INDEX-20261109-004, ALT-INDEX-20261109-005, ALT-INDEX-20261109-006.
**Evidence:** `TX-ASC-20261109-006`–`-009`, callbacks `176`–`177`, `EXP-ASC-0140` (proposal, **not tested**). These source packages are left unchanged.
**Authoritative targets:** `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `00_CURRENT_STATE.md`; related Academy story domain, `reference/Phill_Crafting_Projects.md`; after those, Phill/Umbra/Caleb/Jake Thayne current character mirrors and Jake/Vi/Eli/Charlie cover mirrors. No mechanics or stats changed.
**Outcome:** Phill and Umbra **are engaged**, unequivocally accepted and witnessed by both brothers, but **not yet married**. Family-home connection for Caleb remains **unbuilt** and requires family and institutional permissions. Charlie's "death" was a pool joke; actual Artemis visit intervening dialogue not available. Umbra spoke "Phill" aloud while other patrons were present; no outsider recognition is proven. Other partner statuses/Art=Nessa secret unchanged.
**Historical PENDING:** `ALT-CP-20261031-031` remains pending on original unknown-coverage provenance. Existing older coverage-repair/GAP items remain; do not interpret this PARTIAL status as unmerged new relationship facts.
**Checkpoint boundary:** no fresh formal checkpoint or transcript captured in this OOC maintenance chat; `ALT-CP-20261109-041` remains the last formal checkpoint while `00_CURRENT_STATE.md` is currentized to `TX-ASC-20261109-009` msg 0019.
