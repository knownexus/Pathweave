# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261109-102` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-102.md` (Git blob `4b5cf6afb71484eb80558adc96831a128c0b3362`). Full MERGED histories and previous rotation pointers are preserved there. The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261109-042`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261109-104` (`PARTIAL — 9 Nov export overlap-indexed against CAP 000110–000114; new facts merged; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `043`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261109-102:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-102.md` (Git blob `4b5cf6afb71484eb80558adc96831a128c0b3362`). Earlier archives are linked in that exact record; do not reconstruct missing provenance.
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

## ALT-SYNC-20261108-099 — Owner export: Jake restored, classes, Vex fox, wards
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md` (restoration executed), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, character sheets (Jake Thayne, Artemis, Villy), covers (Jake, Nessa), `court_of_shadows/02_…` and `03_…`, `vex_inc/07_…` and `08_…`, `reference/Phill_Crafting_Projects.md`, callbacks `163`–`166`, repo `reference/EXPERIMENT_INDEX.md` (+ list), `transcripts/packages.yaml`. **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-SYNC-20261108-100 — Academy tour, stealth, archery, prototypes and debrief
**Status:** PARTIAL — the 15 November 8 entries listed here are **MERGED** into their canonical authority targets and subordinate mirrors; older unresolved ledger/provenance remain.
**Merged:** ALT-INDEX-20261108-002, ALT-INDEX-20261108-003, ALT-INDEX-20261108-004, ALT-INDEX-20261108-005, ALT-INDEX-20261108-006, ALT-INDEX-20261108-007, ALT-INDEX-20261108-009, ALT-INDEX-20261108-010, ALT-INDEX-20261108-011, ALT-INDEX-20261108-012, ALT-INDEX-20261108-013, ALT-INDEX-20261108-014, ALT-INDEX-20261108-015, ALT-INDEX-20261108-016, ALT-INDEX-20261108-017.
**Sources:** `TX-ASC-20261108-007`–`-022` (callbacks 167–173). No transcript payloads or package statuses altered. No external source facts silently assumed.
**Still PENDING:** `ALT-INDEX-20261108-008` (Jake Thayne Strength owner 45,000 vs older profile 45,477, unresolved scope), `ALT-CP-20261031-031` evidence status, older named GAP/coverage-repair items. Later transcript-index backlog remains independent.
**Boundaries:** no 1M credit payment observed, new Court contract, tested ward-orb effectiveness, formal Academy enrolment, new System skill, future exercise completion or answer to latest tea/next-stop question. Current checkpoint CP040 retained; live endpoint currentized from indexed source without a new capture.

## ALT-CP-20261109-041 — Billiards room, recreation complex
**Status:** MERGED by `ALT-SYNC-20261109-101`. Endpoint: `TX-ASC-20261109-005` msg 0069 (Eli mid-reply to Phill's marriage remark).

## ALT-SYNC-20261109-101 — Owner export: tea, analysis cases, pool and billiards
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/02_…` and `03_…`, `vex_inc/07_…`, callbacks `174`–`175`, repo `reference/EXPERIMENT_INDEX.md` (+ list), `transcripts/packages.yaml` (`TX-ASC-20261108-023`/`-024`, `TX-ASC-20261109-001`–`-005` done). **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-SYNC-20261109-102 — domestic/marriage hopes, Caleb link, pool and accepted engagement
**Status:** PARTIAL — all five newly selected PENDING source-index entries **MERGED** into authoritative canon, current state and appropriate mirrors; older unresolved provenance/coverage remains.
**Merged:** ALT-INDEX-20261109-002, ALT-INDEX-20261109-003, ALT-INDEX-20261109-004, ALT-INDEX-20261109-005, ALT-INDEX-20261109-006.
**Evidence:** `TX-ASC-20261109-006`–`-009`, callbacks `176`–`177`, `EXP-ASC-0140` (proposal, **not tested**). These source packages are left unchanged.
**Authoritative targets:** `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `00_CURRENT_STATE.md`; related Academy story domain, `reference/Phill_Crafting_Projects.md`; after those, Phill/Umbra/Caleb/Jake Thayne current character mirrors and Jake/Vi/Eli/Charlie cover mirrors. No mechanics or stats changed.
**Outcome:** Phill and Umbra **are engaged**, unequivocally accepted and witnessed by both brothers, but **not yet married**. Family-home connection for Caleb remains **unbuilt** and requires family and institutional permissions. Charlie's "death" was a pool joke; actual Artemis visit intervening dialogue not available. Umbra spoke "Phill" aloud while other patrons were present; no outsider recognition is proven. Other partner statuses/Art=Nessa secret unchanged.
**Historical PENDING:** `ALT-CP-20261031-031` remains pending on original unknown-coverage provenance. Existing older coverage-repair/GAP items remain; do not interpret this PARTIAL status as unmerged new relationship facts.
**Checkpoint boundary:** no fresh formal checkpoint or transcript captured in this OOC maintenance chat; `ALT-CP-20261109-041` remains the last formal checkpoint while `00_CURRENT_STATE.md` is currentized to `TX-ASC-20261109-009` msg 0019.

## ALT-INDEX-20261109-007 — Engagement first toast, Last Word cocktail and Umbra's happy surprise
**Status:** MERGED at `ALT-SYNC-20261109-103` (source indexed; no long-term-canon promotion).
**Source:** `TX-ASC-20261109-010` msgs 0001–0014; callback `178`; predecessor `TX-ASC-20261109-009` msgs 0017–0019.
- [relationship/scene] Immediately after Umbra accepts Phill's proposal, both call each other fiancé/fiancée and anticipate being married in future; **status stays engaged, not married**. Charlie warmly thanks them as a witness and anticipates Vi as his future sister-in-law; Eli offers a toast. Charlie says first round is on him, then orders Phill a **Last Word** cocktail, which bartender brings. Charlie toasts the couple's long, happy marriage, Eli uses Academy cover names **"Jake and Vi"**, and the four raise/clink glasses. No bill-payment completion is evidenced. Vi is genuinely delighted and mildly stunned that Phill surprised her and she need not orchestrate everything; they trade tenderness and jokes about future shared evenings, paperwork and kisses. No wedding date, ring, celebration beyond scene, legal name, status change to other partners or newly conferred ability. Targets: `03_Relationship_Map.md`, `04_Timeline.md`, `01_Character_Bible.md` only if portrayal clarification needed; relevant Phill/Umbra/Jake Thayne/Caleb mirrors and Academy cover mirrors after higher-authority update.

## ALT-INDEX-20261109-008 — Phill announces Caleb has accepted him as a brother
**Status:** MERGED at `ALT-SYNC-20261109-103` (announcement indexed; original prior acceptance exchange not shown in this package).
**Source:** `TX-ASC-20261109-010` msg **0015**; callback `178`.
- [family/knowledge] After several quiet minutes Phill turns to Eli/Caleb and Charlie/Jake Thayne and says there is further news they had been waiting to tell Charlie: **"Eli has officially accepted me as his brother too."** It is an explicit statement of a chosen-brother relationship, consistent with the prior canon's chosen-family framing, **not** new biological or legal kinship. Phill's utterance and directed revelation to Charlie are shown; the **original act of Caleb's acceptance and Charlie's response are not on page here** and must not be reconstructed. Do not assume surname adoption, signed agreement, Court rank, or other effects. Targets: `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` if needed, Caleb/Jake Thayne/Phill mirrors and cover references (only after authority update). Latest captured endpoint is Phill's announcement.

## ALT-SYNC-20261109-103 — engagement toast and accepted-brother announcement
**Status:** PARTIAL (all two new indexed entries safe-merged; legacy coverage and checkpoint provenance remain unresolved).
**Merged:** ALT-INDEX-20261109-007, ALT-INDEX-20261109-008.
**Sources:** `TX-ASC-20261109-010` msgs 0001–0015, callback 178; prior actual accepted engagement `TX-ASC-20261109-009`. No alteration to immutable transcripts/packages; no formal checkpoint or story advancement from this maintenance conversation.
**Updated targets:** `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `00_CURRENT_STATE.md`, Court Academy student-life file, real-person mirrors Phill/Umbra/Caleb/Jake Thayne and their Academy cover records Jake/Vi/Eli/Charlie. High-authority relationship facts added before corresponding portrayal mirrors.
**Result:** Phill and Umbra remain **fiancés**, not married; Charlie's warm witness support, a delivered **Last Word**, and engagement toast are documented, **no payment completed on page**. Phill announced to Charlie that Caleb had officially accepted Phill as a brother too. This establishes the announcement and Phill's claim of chosen-brother acceptance, not the exact original conversation, a new legal/biological relationship, or Charlie's response.
**Still PENDING:** `ALT-CP-20261031-031` original UNKNOWN provenance, pre-existing coverage repair/GAP issues. Unverified third-party cover recognition, Caleb family-home connection approval, wedding details/other-partner notifications remain open in long-term threads; no invented resolution.

## ALT-INDEX-20261109-009 — Export overlap; pool finale; ring; Phill's facility; Maja; gossip competition; telling Mira
**Status:** MERGED by `ALT-SYNC-20261109-104`.
**Sources:** `TX-ASC-20261109-011`–`-015` (callbacks 179–181).
- **Overlap:** `-011` 0003–0033, 0080–0091, 0106–0124 and 0128–0142 = captures `-006`–`-010` (already merged by SYNC102/103, not re-indexed). New: `-011` 0035–0079, 0093–0105, 0126–0127, and `-012` 0001 – `-015` 0081. No fights. Experiments `EXP-ASC-0141`–`0143`.
- [relationship] Engaged couple: the ring; Umbra's stance on his other partners; names (Phill Thayne); home plans; Mira told (future talk agreed); Art, Artemis, Eve and Novi still to be told. Marriage is not a hierarchy (owner).
- [place/craft] Phill's private library and research facility; new record `reference/Phill_Private_Library_and_Research_Facility.md`.
- [family] Maja confirmed as Caleb's wife; family suite; Jake's lab.
- [rulings] Real-name labels and dialogue (owner); Caleb addresses Phill directly; Legacy books are full; the Lotus shadow is not the crescent; owner-delegated designs accepted.

## ALT-CP-20261109-042 — Mira's living room, telling Mira
**Status:** MERGED by `ALT-SYNC-20261109-104`. Endpoint: `TX-ASC-20261109-015` msg 0077 (Mira asks what exactly Phill told Artemis).

## ALT-SYNC-20261109-104 — Owner export: ring, Phill's facility, Maja, telling Mira
**Status:** PARTIAL (all safe known facts merged; older items remain).
**Targets updated:**
- `00_CURRENT_STATE.md` (including the naming rule), `01_Character_Bible.md`, `03_Relationship_Map.md` (the Phill ↔ Umbra current lock now says engaged), `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`;
- the new `reference/Phill_Private_Library_and_Research_Facility.md`, plus `reference/Phill_Crafting_Projects.md`;
- current sheets for Phill, Umbra, Caleb, Jake Thayne and Mira; covers for Jake and Vi; `court_of_shadows/02_…`;
- callbacks `179`–`181`; repo `reference/EXPERIMENT_INDEX.md` (and the list);
- `transcripts/packages.yaml` (`TX-ASC-20261109-011`–`-015` done).

**Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.
