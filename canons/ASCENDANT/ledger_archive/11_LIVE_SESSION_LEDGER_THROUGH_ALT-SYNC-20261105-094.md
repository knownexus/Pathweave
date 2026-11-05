# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** the exact active ledger as it stood after `ALT-SYNC-20261103-088` (before this rotation) is preserved verbatim at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261103-088.md`. It holds, in full, the MERGED entries rotated out here: `ALT-INDEX-20261102-001`, `ALT-INDEX-20261102-002`, `ALT-INDEX-20261102-003`, `ALT-CP-20261102-034`, `ALT-INDEX-20261103-001`, `ALT-INDEX-20261103-002`, `ALT-INDEX-20261103-003`, `ALT-INDEX-20261103-004`, `ALT-INDEX-20261103-005`, `ALT-SYNC-20261103-085`, `ALT-SYNC-20261103-086`, `ALT-INDEX-20261103-006`. The previous rotation (through `ALT-SYNC-20261102-080`) is at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261105-037`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261105-094` (`PARTIAL — owner export TX-ASC-20261105-001–-003 indexed and merged; GAP-ASC-20261103-001 and older unresolved work remain`)
- Next checkpoint sequence: `038`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261103-088.md`.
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

## ALT-INDEX-20261104-001 — Academy lesson day: lecture, baselines, pond, quartermaster
**Status:** MERGED at `ALT-SYNC-20261104-089`. **Evidence:** owner export `TX-ASC-20261104-001` (138 msgs), `-002` (116), `-003` (100), `-004` (98), `-005` (47), imported by CI from the inbox, 0 repeats removed; callback chunks `146`–`149` give message locators. Continuous from `[[start]]` at the CP035 endpoint. **No on-page fight** (the precision contest is a supervised exercise), so there are no `FIGHT_INDEX` entries. Does **not** repair `GAP-ASC-20261103-001` (the breakfast span precedes `[[start]]`). Discoveries: Three Shadows lecture and Jake's archive proposal; private disclosures to Talwyn (Ori, covering, Desolation) and Talwyn/Sylas (nascent Authority, causal negation, healer clearance); Quill; precision contest and public kiss; Charlie drift correction (OOC); communication baseline; "cookie guy"; the pond memory-sharing; Katie; Vale's Legendary mantle and collaboration; **phasing armour finished and Divine** (owner OOC); **[Assassin Trap]/[Friendly Assassin Trap] Mythical** (owner OOC); workshop models; register loopholes and revised procedures; Court-job disclosure to Vale; trousers/egg; cookie waiver and subscription; **Noodle VEX-CR-017** and courier ward bypass; client claims; Troublebug appraisal; old-bow repair plan; Hubris story; Vi's dagger naming (count discrepancy); endpoint before the armour demonstration. No levels, skills, stats or inventory changes beyond the named items.

## ALT-CP-20261104-036 — Quartermaster's workshop, before the Divine armour demonstration
**Status:** MERGED by `ALT-SYNC-20261104-089`; **endpoint corrected at `ALT-SYNC-20261104-091`** to msg 0045 (see below). Original text: Endpoint: `TX-ASC-20261104-005` msg 0047. Phill (Jake) has offered to demonstrate his Divine phasing armour; Vale has accepted with precautions; Vi and Katie present; not begun.

## ALT-SYNC-20261104-089 — Owner export: Academy lesson day
**Status:** PARTIAL (all safe known facts from this export merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md` (phasing armour Divine; Assassin Trap naming), `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` (CP035 "Immediate classroom" superseded), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `character_sheets/covers/Nessa_cover_of_Art.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `court_of_shadows/03_Classes_and_Lecturers.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `reference/Phill_Crafting_Projects.md`, callbacks `146`–`149`, `transcripts/packages.yaml` (`TX-ASC-20261104-001`–`-005` done). **Open / owner questions:** Umbra's dagger count (three in canon vs OOC "2 knives"); the Vex courier product line needs a corporate write-up. **Still open from before:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, currentization bonus question. Semantic-index backlog: zero.

## ALT-SYNC-20261104-090 — Owner rulings after SYNC089
**Status:** MERGED (owner, 4 November; no new transcript).
- **Daggers:** Umbra has **three** Legendary daggers; the OOC "2 knives" was a slip. Closes the `ALT-SYNC-20261104-089` open question; canon unchanged.
- **Vex courier service:** product record written from on-page facts (`TX-ASC-20261104-004`), with unestablished items marked: `vex_inc/07_DIVISIONS_BRAND_AND_IP.md` → Product lines (also water slides); `vex_inc/08_OPEN_CORPORATE_ITEMS.md` points to it.
- **Schedule:** after the current Vale scene → Keth Varun's tea and cake → Bram's cooking lesson. Phill's Varun class falls in one of his free periods (unscheduled). Charlie forgot the lecture dare; it will be brought up.
**Targets updated:** `00_CURRENT_STATE.md`, `05_Open_Threads_and_Unfinished_Business.md`, `09_Open_Questions.md`, `vex_inc/07_DIVISIONS_BRAND_AND_IP.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`.

## ALT-SYNC-20261104-091 — Owner-requested trim of TX-ASC-20261104-005
**Status:** MERGED (owner, 4 November). The last two messages of the 4 November export (user msg 0046 offering a demonstration of the Divine phasing armour, with OOC notes; assistant msg 0047, Vale accepting) **were not meant to be captured**. At the owner's explicit request they were removed from the package shard (renamed `shard-001_messages-0001-0045.md`) and from the preserved raw upload. The manifest records the original sha256, size and count; `12_TRANSCRIPT_INDEX.md` is updated. This is a deliberate owner exception to package immutability; git history keeps the original bytes. **Canon:** CP036's endpoint moves to msg 0045 (Vi: "I want to see whether it happens naturally"). No demonstration was offered or agreed. Phasing armour is still finished and Divine (source `TX-ASC-20261104-003` msg 0042, unaffected). **Targets updated:** `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `reference/Phill_Crafting_Projects.md`, callback `149`, the package manifest/shard/raw source, `12_TRANSCRIPT_INDEX.md`.

## ALT-SYNC-20261104-092 — Owner ruling: the Odyssey Suit
**Status:** MERGED (owner, 4 November; no new transcript). The finished Divine phasing armour is **[Odyssey Suit] (Divine; Soulbound)**, with six enchantments: Selective Phasing, Remembered Form, Stasis of Harm, Emergency Reserve, Bound Contingency and Anchor of Return. It responds to intent with no independent decision-making authority. Remembered Form cannot reverse established death or Truesoul damage. Anchor of Return is a last resort costing a substantial share of the Emergency Reserve and can be blocked by spatial isolation or superior Authority. Owner's design principle and full specification recorded verbatim in substance. **Knowledge:** only Phill knows the name and capabilities; Vi and Vale know only that a Divine survival/infiltration armour exists. **Targets updated:** `reference/Phill_Crafting_Projects.md` (full record), `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`, `skill_sheets/Phill_Current_Mechanics.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`.

## ALT-SYNC-20261105-093 — Owner clarification: Odyssey Suit and interference
**Status:** MERGED (owner, 5 November; no new transcript). The Odyssey Suit resists or ignores magical interference unless that interference is backed by Authority; only Authority-backed interference can stop its functions, including Anchor of Return. Clarifies `ALT-SYNC-20261104-092`, where "other sufficiently powerful interference" now means interference backed by Authority. **Targets updated:** `reference/Phill_Crafting_Projects.md`, `02_Phill_Stat_Sheet.md`, `08_Retcons_and_Corrections.md`.

## ALT-INDEX-20261105-001 — Odyssey Suit testing; Varun's retirement tea; envelope prediction
**Status:** MERGED at `ALT-SYNC-20261105-094`. **Evidence:** owner export "Pathweave Connection Status" (3 parts, 223 msgs; uploaded in chat and imported locally with `control/tools/import_transcripts.py --apply`, 0 repeats removed) → `TX-ASC-20261105-001` (131), `-002` (76), `-003` (16); callbacks `150`–`152`. Continuous from `[[start]]` at the CP036 endpoint; the armour-demonstration offer removed from `TX-ASC-20261104-005` at SYNC091 appears here as msg 0003 of the new session. **No on-page fight** (consented equipment tests by apparatus), so no `FIGHT_INDEX` entries. Does not repair `GAP-ASC-20261103-001`. Discoveries: Odyssey Suit test results and mechanism details; the Umbra-cover slip; Charlie and the video; 2,048 threads disclosed to Vale and Charlie; Bram kept the cake (class in a couple of hours); owner style correction; the party re-grounded; Seris and Teren at the tea; medic approval claim; standard-issue proposal; Varun's envelope game and Phill's causal copy; Phill and Umbra's exchange; endpoint question.

## ALT-CP-20261105-037 — Faculty common room, envelope mechanism question
**Status:** MERGED by `ALT-SYNC-20261105-094`. Endpoint: `TX-ASC-20261105-003` msg 0016 (Varun's mechanism question, unanswered). Next: Bram's kitchen class.

## ALT-SYNC-20261105-094 — Owner export: Odyssey Suit testing and Varun's tea
**Status:** PARTIAL (all safe known facts from this export merged; older items remain). **Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md` (CP036 immediate item and the tea superseded), `08_Retcons_and_Corrections.md`, `09_Open_Questions.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `court_of_shadows/03_Classes_and_Lecturers.md`, `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `reference/Phill_Crafting_Projects.md`, callbacks `150`–`152`, `transcripts/packages.yaml` (`TX-ASC-20261105-001`–`-003` done). **Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question. Semantic-index backlog: zero.

