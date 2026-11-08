# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** the exact active ledger as it stood after `ALT-SYNC-20261107-098` (before this rotation) is preserved verbatim at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261107-098.md`. It holds, in full, the MERGED entries rotated out here: `ALT-CP-20261105-037`, `ALT-SYNC-20261105-095`, `ALT-INDEX-20261106-001`, `ALT-CP-20261106-038`, `ALT-SYNC-20261106-097`, `ALT-INDEX-20261107-001`. Earlier rotations: `…THROUGH_ALT-SYNC-20261105-094.md`, `…THROUGH_ALT-SYNC-20261103-088.md`, `…THROUGH_ALT-SYNC-20261102-080.md`.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261108-040`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261108-100` (`PARTIAL — 15 November 8 source-index entries merged; index 008, older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `041`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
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

## ALT-CP-20261107-039 — Common room, chess analysis
**Status:** MERGED by `ALT-SYNC-20261107-098`. Endpoint: `TX-ASC-20261107-005` msg 0039. Phill is a duck in Umbra's lap; puppet Jake and the senior trainee are analysing their game.

## ALT-SYNC-20261107-098 — Owner export: pastries, Shadow Realm, Professor Duck
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `reference/Phill_Crafting_Projects.md`, callbacks `159`–`162`, repo `reference/EXPERIMENT_INDEX.md` (+ CI-built list), `transcripts/packages.yaml`. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question. Semantic-index backlog: zero.

## ALT-INDEX-20261108-001 — Night with Umbra; Jake restored; Art; Bram's shadows; Etiquette and Structure classes; Vex fox; ward walk
**Status:** MERGED at `ALT-SYNC-20261108-099`. **Evidence:** owner export "Pathweave Status Check" (6 parts, 551 msgs; packaged by CI at `a7a305c`) → `TX-ASC-20261108-001` (176, 2 shards), `-002` (128), `-003` (55), `-004` (59), `-005` (70), `-006` (63); callbacks `163`–`166`; experiments `EXP-ASC-0111`–`0120`. Continuous from `[[start]]` at the CP039 endpoint. **No on-page fight.** **Contamination:** `-001` msgs 0005, 0008, 0011, 0014 are unrelated messages from another conversation; ignored and not recorded; packages unmodified. Adult content is recorded at relationship level only (`00j`). Does not repair `GAP-ASC-20261103-001`.

## ALT-CP-20261108-040 — Ward orientation walk
**Status:** MERGED by `ALT-SYNC-20261108-099`. Endpoint: `TX-ASC-20261108-006` msg 0063 (the guide begins reasoning about the conductive stick).

## ALT-SYNC-20261108-099 — Owner export: Jake restored, classes, Vex fox, wards
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md` (restoration executed), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, character sheets (Jake Thayne, Artemis, Villy), covers (Jake, Nessa), `court_of_shadows/02_…` and `03_…`, `vex_inc/07_…` and `08_…`, `reference/Phill_Crafting_Projects.md`, callbacks `163`–`166`, repo `reference/EXPERIMENT_INDEX.md` (+ list), `transcripts/packages.yaml`. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261108-002 — Academy ward tracer and proposed instructional follow-up
**Status:** MERGED at `ALT-SYNC-20261108-100` (newly indexed evidence, no direct canon promotion).
**Sources:** `TX-ASC-20261108-007` msgs 0005–0017; `TX-ASC-20261108-008` msgs 0002–0014. Callback `167`, experiments `EXP-ASC-0119` and `EXP-ASC-0121`.
- [scene/safety] Phill (under Academy cover Jake) explains seven misoriented-sigil recirculation faults and visually demonstrates them with a low-input red tracer. Warding instructor sees the eddies; training room closed for inspection and related wards to be examined. Hypothesised explosive/discharge failure was **not** tested or established. Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`.
- [thread] Instructor reviews Phill's private defensive-ward schematic without copying it, and proposes arranging an Academy departmental discussion of principles; **not yet scheduled**. Phill mentions a separate prior Order of the Malefic Viper guest-lecture invitation; check existing canon before promoting as new. Targets: `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/03_Classes_and_Lecturers.md`.

## ALT-INDEX-20261108-003 — Umbra's Academy assessment and corrected portrayal
**Status:** MERGED at `ALT-SYNC-20261108-100` (newly indexed evidence; owner OOC correction controls erroneous lines).
**Sources:** `TX-ASC-20261108-009` msgs 0010–0019. Callback `167`. No story advancement beyond transcript evidence.
- [scene] The four undercover students observe a stealth assessment from the gallery: a guard spots the trainee via reflection from a polished panel. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`.
- [correction] Phill explicitly rejects generic/non-grounded Vi portrayal. In response, assistant acknowledges that the assertions Phill would forget the objective or hate waiting six hours were unsupported; they are **not** canonical Umbra opinions. Re-ground portrayal in her earlier assessment of unrestricted Phill and independent professional agency. Targets: `01_Character_Bible.md` (only if a clarification is needed), `08_Retcons_and_Corrections.md`, `character_sheets/current/Umbra_Character_Sheet.md` (resolve actual sheet path on sync).
- [relationship/opinion] Umbra expresses the view that Phill would not kill **solely** because commanded, without his own acceptable rationale; she separates competence from readiness to take arbitrary orders. Phill then asks whether she would recruit him **on skill alone**; answer is beyond this package and remains unresolved here. Targets: `03_Relationship_Map.md` and Umbra's dedicated sheet only if subsequent source/context confirms no later correction; do not universalise this qualified opinion.

## ALT-INDEX-20261108-004 — Phill's conditional interest in Court assassin work
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not direct canon promotion).
**Sources:** `TX-ASC-20261108-010` msgs 0001–0008; callback `168`.
- [relationship/opinion] Phill says he could genuinely consider Court assignments **if he could choose which missions to accept**; rejects slaughter assignments, places moral justification above opponent capability, and also expresses interest in a consensual-feeling dangerous fight against a prepared capable opponent. Umbra, answering professionally rather than by virtue of their relationship, says she would recruit or train him based on his skills, but he still lacks specialised tradecraft; she would respect his right to refuse and notes that some contracts she approves would not meet his standards. **No contract, rank, employment or binding commitment is made.** Targets: `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, Umbra and Phill dedicated sheets as needed.
- [uncertainty] The Darkwood Chimera example is voiced in conversation in `-010` msg 0008. Phill's OOC request to check source lore does **not** establish its detailed facts. Reopen the appropriate historical/source reference before placing any unverified detail into long-term canon. Targets: `09_Open_Questions.md` only if historical verification remains unavailable.

## ALT-INDEX-20261108-005 — Academy gallery stealth assessments completed
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not direct canon promotion).
**Sources:** `TX-ASC-20261108-010` msgs 0009–0015, `TX-ASC-20261108-011` msgs 0002–0015, `TX-ASC-20261108-012` msgs 0002–0015; callback `168`; assessments `EXP-ASC-0123`–`0125`.
- [scene] Earlier infiltration trainee's second attempt ends with detection and failed objective but successful withdrawal; instructor commends extracting from compromised position. Training brief explicitly requires entering objective unseen **without engaging guards**; raising no alarm alone is insufficient. Instructor allows Phill and Umbra one attempt each on the same rules. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`.
- [scene] Phill reaches objective undetected with no engagement. He consciously uses separately tasked cognitive threads (not a new skill), waits for multiple reliable patrol observations after sleeve-adjustment timing change; instructor praises his judgment. His shadow step precedes starting signal and is **not** a shortcut around the course. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.
- [scene] Umbra/Vi succeeds via an alternate route, manipulating patrol positioning with a faint sound and lifting a dragging door to prevent scraping. Instructor confirms no detection; she and Phill share light teasing afterward. Her memories and independent professional competence remain, while restricted Academy combat habits are not automatically restored by this test. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `character_sheets/covers/Vi_cover_of_Umbra.md` (verify actual path during sync).

## ALT-INDEX-20261108-006 — Academy stealth training: Charlie and Eli detected under sealed movement habits
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not direct canon promotion).
**Sources:** `TX-ASC-20261108-013` msgs 0008–0018; callback `169`; `EXP-ASC-0126`, `EXP-ASC-0127`.
- [correction/mechanics] Owner explicitly confirms all four Academy covers have the **usual movement knowledge, instincts and muscle memory sealed**. Umbra consciously applies ancient theoretical understanding; Phill compensates through independent cognitive threads; Jake Thayne and Caleb lack those specific compensating advantages. Theoretical understanding does not guarantee trained physical execution. This is an owner OOC clarification, not witnessed dialogue or a new skill gain. Targets: `07b_Mechanics_Reference.md` if needed, `08_Retcons_and_Corrections.md`, `character_sheets/covers/Jake_cover_of_Phill.md` and appropriate cover mirrors.
- [scene] Charlie's stealth run ends with guard detecting him after a noisy heel step and missed reflected sightline; Eli's run ends in detection after a guard's unexpected stop forces an awkward step and partition knock. Both want to improve; the four-person total is Phill and Umbra successful, Charlie and Eli detected. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, relevant cover mirrors.

## ALT-INDEX-20261108-007 — Ranged Court first-target wager and bow instruction
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed; no cash-transfer or System skill claimed).
**Sources:** `TX-ASC-20261108-014` msgs 0002–0015 and `TX-ASC-20261108-015` msgs 0002–0015; callback `169`; `EXP-ASC-0128`.
- [scene/wager] Phill and Charlie agree a 1,000,000-credit first-marked-target-hit challenge in the Academy's Ranged Court. Instructor sets identical reinforced training bows and arrows after the light beginner bows are unsuitable, and fifteen-metre marked targets. Phill applies remembered archery instruction through conscious body control (three girlfriends had taught him; no muscle-memory recovery), shoots first and strikes the upper-left marked area; Charlie misses right. Phill wins. **Payment/transfer not depicted**; do not silently deduct or credit balances. Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` if debt remains open, `court_of_shadows/02_The_Academy_and_Student_Life.md`, relevant character mirrors.
- [uncertainty] This lesson does not show acquisition of a System archery skill, permanent restoration of instinctive movement, or a formal change of level/class. Phill's **69,432 effective Strength** is already explicit in `02_Phill_Stat_Sheet.md`; do not recalculate.

## ALT-INDEX-20261108-008 — Owner Jake Thayne Strength correction requiring stat reconciliation
**Status:** PENDING (specific owner correction; conflicting existing profile retained until a source-scoped sync).
**Source:** `TX-ASC-20261108-014` msg 0013: owner OOC `Jakes is 45,000`; subsequent msg 0014 has Charlie report "Forty-five thousand".
- [mechanics/correction] Owner directly gives **Jake Thayne Strength = 45,000**, while `character_sheets/system_profiles/Jake_Thayne_System_Profile.md` currently lists **45,477** (older level-349 profile). Preserve this exact conflict for reconciliation rather than silently changing a historical/status snapshot or overriding the owner's in-chat correction. No changes to Phill's authoritative stats. Targets: `character_sheets/system_profiles/Jake_Thayne_System_Profile.md` if this is meant as new current Strength, `08_Retcons_and_Corrections.md` if a correction is confirmed; check established stat scope and whether this was an approximation during `[[sync]]`.

## ALT-INDEX-20261108-009 — Range-session archery refinements and controlled shooting experiments
**Status:** MERGED at `ALT-SYNC-20261108-100` (newly indexed evidence; no direct canon promotion).
**Sources:** `TX-ASC-20261108-016` msgs 0002–0014; callback `170`, experiment `EXP-ASC-0129`.
- [scene/research] Phill continues supervised training after his wager victory. He tests deliberately even release, marked nocking-point geometry, relaxed bow hand and use of a **finger sling**. The observed group shifts; with sling he hits inner scoring ring about one centimetre left of bullseye. Instructor explicitly treats isolated impacts as provisional evidence rather than claiming a single proven cause. This is new technical practice, not a System skill, crafting result, replacement bow or restoration of sealed habits. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `character_sheets/covers/Jake_cover_of_Phill.md` if appropriate.

## ALT-INDEX-20261108-010 — Practice-acquired movements despite restricted prior muscle memory
**Status:** MERGED at `ALT-SYNC-20261108-100` (newly indexed evidence; owner statement preserved explicitly).
**Sources:** `TX-ASC-20261108-016` msg 0015; `TX-ASC-20261108-017` msgs 0002–0015; callback `170`, experiment `EXP-ASC-0130`.
- [mechanics/correction] Phill explicitly describes his Academy restriction as blocking his old instincts and trained movement memory **without removing his physical strength or ordinary coordination**. His consciously practised sequence becomes smoother by learning new movements; this is **not** recovery of sealed former movement expertise. Preserve the distinction and the previously established disadvantage for Charlie and Eli without claiming their physical strength is erased. Targets: `07b_Mechanics_Reference.md` if clarification is necessary, `08_Retcons_and_Corrections.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.
- [scene] Phill experiments with a deliberate muscle contraction followed by release and correct restoration of required back tension, achieving several near-centre shots and a close four-arrow grouping. Charlie develops a more consistent stance and lands inside the inner scoring ring on the **second of two shots** Phill predicted. The range instructor praises both; the guide returns to continue orientation. The package ends with Phill asking whether the Mistress is good at archery, **before an answer**. No new skill, level, bow ownership, credit transfer or contract commitment shown. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, Jake Thayne cover/current sheet as appropriate.

## ALT-INDEX-20261108-011 — Academy founder, guide's question and leadership accessibility
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not direct canon promotion).
**Sources:** `TX-ASC-20261108-018` msgs 0001–0012; callback `171`.
- [relationship/portrayal] Phill (under Jake cover) expresses genuine admiration for Umbra/the Mistress's intelligence, values and achievements in building the Court, not solely her killing expertise. Vi privately responds warmly and distinguishes leadership from combat prowess. Ranged Court instructor **does not know** whether the Mistress is an accomplished archer, and has only heard accounts of her using guns; no new archery skill or preference can be inferred. Targets: `03_Relationship_Map.md`, relevant dedicated character sheets only if useful; preserve her hidden identity from Academy staff.
- [institution/open thread] The guide wishes to ask the Mistress whether Academy graduates understand **what their skills are for**, not merely how to use them. He worries hierarchy has discouraged sharing genuine institutional concerns. Phill says he owns a company and values approachable leadership with appropriate communication channels; Vi warns against leadership only hearing flattering reports. The guide says he **intends to write a letter**, not that it was sent. Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`; verify actual path during sync.

## ALT-INDEX-20261108-012 — Unverified ward-frequency drift orb prototype and operational discussion
**Status:** MERGED at `ALT-SYNC-20261108-100` (on-page description; deployment/test pending, not established).
**Sources:** `TX-ASC-20261108-018` msgs 0013–0015; `TX-ASC-20261108-019` msgs 0002–0006; callback `171`; `EXP-ASC-0131`.
- [item/proposal] Phill physically produces a small blue orb said to induce gradual mana-frequency drift in **single-layer non-modulating wards** over approximately five minutes. He estimates applicability to ~80% of wards and explicitly states he has **not** tested it on Court wards. These figures and functionality are **claims, not verified performance**. Vi says a controlled trial, failure conditions and possibly an authorised ward demonstration are needed. No authorised demonstration is booked or performed. The idea of carefully restricting Court team use is **discussion only**, not adoption, operational deployment or release of device details. Vi hands the blue orb back to Phill. Targets: `reference/Phill_Crafting_Projects.md` only after higher-authority grounding, `05_Open_Threads_and_Unfinished_Business.md`, `04_Timeline.md`, relevant item/skill sheet if established; no new ability/system-item description should be fabricated.

## ALT-INDEX-20261108-013 — Harmless beep-cube and watched second-year infiltration failure-in-progress
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed; outcomes limited to captured evidence).
**Sources:** `TX-ASC-20261108-019` msgs 0005–0015; callback `171`; `EXP-ASC-0132`, `EXP-ASC-0133`.
- [item/prank] Phill hands Vi a metal cube with a red button. Owner OOC explicitly establishes that pressing it **beeps and has no other effect**; Vi discovers this by pressing it several times. She says she will keep it, with **no return shown**; guide notices a beep but is told it is a personal device. Do not invent any hidden threat or dangerous operation. Targets: `04_Timeline.md`, optional dedicated Umbra/Phill sheets if this becomes a recurring item.
- [scene/assessment] In the practical observation/infiltration training gallery, a three-person second-year team tries to retrieve a document anonymously after an unscheduled change to guard patrols. One trainee improvises a weak cover story; guard alerts control, which activates extra patrol checks. Phill observes lack of prepared contingencies and risk to the whole team; in response to OOC request for low-stakes Phill dialogue, he articulates plausible cover, natural retreat, abort conditions and communication. Guide asks how to train decision discipline; Phill answers by pointing to the team and saying "by letting them fuck up." **The team's final mission outcome is not yet known**. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md` and possibly `05_Open_Threads_and_Unfinished_Business.md`.

## ALT-INDEX-20261108-014 — Second-year infiltration exercise failed and formal debrief followed
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not promoted).
**Sources:** `TX-ASC-20261108-020` msgs 0001–0006; `TX-ASC-20261108-021` msgs 0001–0006 as largely duplicate witness; callback `172`; `EXP-ASC-0133` (now completed) and `EXP-ASC-0134`.
- [scene/assessment] The three-person second-year infiltration exercise finishes when guards challenge the two operatives on their attempted withdrawal: Exercise Control rules **objective incomplete, operational cover compromised**. The third member had been positioned near the service entrance. The guide helps Phill, Umbra, Charlie and Eli join the resulting debrief as observing junior recruits. Trainees initially blame altered patrol intelligence, then admit the absence of an unscheduled-guard contingency. No actual combat, injury, or retrieved document. Targets: `04_Timeline.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md` (verify location during sync).
- [provenance/duplicate] `TX-ASC-20261108-020` and `-021` carry the same first ten retained messages, with only the last message differing (`Oh?` versus `On?`). Manifest `-021` nevertheless reports overlap_with_previous=0; maintain both immutable records, index as one story occurrence, and preserve the divergent final line rather than assuming correction or separate events. This does not by itself resolve a historical GAP. Targets: retrieval/callback notes only unless future correction.

## ALT-INDEX-20261108-015 — Phill's contingency and reflective-training views; abort authority left open
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed, not promoted).
**Sources:** `TX-ASC-20261108-020` msgs 0003–0011 and `TX-ASC-20261108-021` msgs 0003–0011 (duplicate aside from final wording); callback `172`; `EXP-ASC-0134`.
- [personal/institutional view] Phill advocates learning from a **safe failure followed by a challenging two-way debrief**: ask students to identify their mistakes, defend their reasoning, consider alternatives, then offer his own perspective without claiming it is necessarily the only correct answer. He expects instructors to withstand critique and trainees to revise conclusions in response to evidence, not rationalise away mistakes. The guide and Vi discuss that failure without understanding can erode confidence. Targets: `04_Timeline.md`, `03_Relationship_Map.md` or `01_Character_Bible.md` only if genuinely relevant, appropriate Phill/Vi dedicated sheets after higher authority.
- [team operations] Phill says a leader should plan around fallible intelligence, using pre-agreed responses (**adapt, regroup/reassess, abort**), flexible limits, teammate coordination and safe exit conditions. The second-year trainee reconsiders his prior belief in relying on the briefing; team admits missing communication and cover contingencies. Vi agrees while cautioning against rigid decision trees. Instructor assigns a **future** contingency-based exercise, not yet held. Debate ends on whether **any operative or only the team leader** should be able to call withdrawal; the lead trainee favours leader-only authority, Vi objects, and **no settled answer** is recorded. Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md` after checking file existence.

## ALT-INDEX-20261108-016 — Academy debrief concludes: distributed halt authority and informed risk
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed; not a permanent doctrine change).
**Sources:** `TX-ASC-20261108-022` msgs 0002–0008; callback `173`; extended `EXP-ASC-0134`.
- [personal / relationship / leadership view] Vi/Umbra argues an operative who discovers credible immediate danger should be able to **halt forward progress** even if the team leader cannot be reached. She distinguishes pausing an operation, requesting reassessment, personally refusing an untenable risk and formally cancelling the whole mission; she does not endorse silently disappearing or automatically overriding everyone else. Phill prioritises communication and coordinated leadership whenever time permits, with pre-briefed risk categories and contingency responses; he wants safety not to depend on an individual being compelled to bear unknown risk. Vi challenges the absolute attainability of this goal under unforeseen emergencies and distinguishes deliberate informed sacrifice from treating personnel as disposable. They disagree constructively, retaining independent positions and agency. **No official Court policy was enacted**. Targets: `04_Timeline.md`, `03_Relationship_Map.md` or `01_Character_Bible.md` only where genuinely warranted, relevant dedicated sheets and Academy references.
- [scene / follow-up] The second-year trainee thanks Phill for initially unwelcome feedback; instructor assigns the trainee team to **review the recording, amend their plan and defend it tomorrow**. An invitation for the visiting recruits to observe future exercises is not acceptance or a booking. The failed original exercise remains completed; the new exercise/homework is not depicted as finished. Targets: `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, Academy reference (verify path during sync).

## ALT-INDEX-20261108-017 — Twelfth press boops: harmless cube stays with Umbra
**Status:** MERGED at `ALT-SYNC-20261108-100` (source-indexed item/prank and relationship detail, not new mechanics).
**Sources:** `TX-ASC-20261108-022` msgs 0008–0013; callback `173`; extended `EXP-ASC-0132`.
- [item / scene] The small red-button metal cube Phill handed Vi continues making ordinary **beeps**, but Phill explicitly clarifies OOC that **on the twelfth press it says "Boop!"**, which is demonstrated on-page; the next press returns to "Beep!". This is a harmless prank, with **no hidden danger or other effect shown**, rather than a contradiction or new weapon. Vi expresses a firm wish to keep the cube permanently and teasingly promises a future prank in return; no later prank has yet happened. Charlie reacts apprehensively to the apparent risk. Vi separately says she would object if Phill actually gave her something dangerous without communicating risks, emphasizing reciprocal trust. Targets: `04_Timeline.md`, `03_Relationship_Map.md` only if important, appropriate character sheets and `reference/Phill_Crafting_Projects.md` only if an existing project entry calls for the item.
- [endpoint] Phill follows the guide and asks where the group is headed and whether tea and biscuits are available. **No answer is captured** in this package; do not invent a next stop or a completed refreshment break. Targets: `04_Timeline.md` only if useful; authoritative live current state is separately controlling.

## ALT-SYNC-20261108-100 — Academy tour, stealth, archery, prototypes and debrief
**Status:** PARTIAL — the 15 November 8 entries listed here are **MERGED** into their canonical authority targets and subordinate mirrors; older unresolved ledger/provenance remain.
**Merged:** ALT-INDEX-20261108-002, ALT-INDEX-20261108-003, ALT-INDEX-20261108-004, ALT-INDEX-20261108-005, ALT-INDEX-20261108-006, ALT-INDEX-20261108-007, ALT-INDEX-20261108-009, ALT-INDEX-20261108-010, ALT-INDEX-20261108-011, ALT-INDEX-20261108-012, ALT-INDEX-20261108-013, ALT-INDEX-20261108-014, ALT-INDEX-20261108-015, ALT-INDEX-20261108-016, ALT-INDEX-20261108-017.
**Sources:** `TX-ASC-20261108-007`–`-022` (callbacks 167–173). No transcript payloads or package statuses altered. No external source facts silently assumed.
**Still PENDING:** `ALT-INDEX-20261108-008` (Jake Thayne Strength owner 45,000 vs older profile 45,477, unresolved scope), `ALT-CP-20261031-031` evidence status, older named GAP/coverage-repair items. Later transcript-index backlog remains independent.
**Boundaries:** no 1M credit payment observed, new Court contract, tested ward-orb effectiveness, formal Academy enrolment, new System skill, future exercise completion or answer to latest tea/next-stop question. Current checkpoint CP040 retained; live endpoint currentized from indexed source without a new capture.
