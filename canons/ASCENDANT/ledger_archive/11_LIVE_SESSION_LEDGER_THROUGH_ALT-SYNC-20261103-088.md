# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** the exact active ledger as it stood after `ALT-SYNC-20261102-080` (before this rotation) is preserved verbatim at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`. It holds, in full, `ALT-INDEX-20261101-014`, `ALT-CP-20261101-032`, `ALT-SYNC-20261101-074`/`-075`, `ALT-CP-20261102-033` and `ALT-SYNC-20261102-076` to `-080`, all now MERGED or historical. Earlier archives remain authoritative for their spans.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261103-035`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261103-088` (`PARTIAL — same-day transcript review; TX-ASC-20261103-012 indexed; retirement-cake recipient corrected; GAP-ASC-20261103-001 and older unresolved work remain`)
- Next checkpoint sequence: `036`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`.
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

## ALT-INDEX-20261102-001 — Troublebug range trials and skill disclosure
**Status:** MERGED — promoted at `ALT-SYNC-20261102-079`/`-080` (stat sheet, `07b`, crafting reference); evidence indexed, not promoted. **Sources:** `TX-ASC-20261101-006` shard-001 msgs 0001–0011 and `TX-ASC-20261101-007` shard-001 msgs 0001–0005; overlap: package 007 repeats the Desolation trial from package 006. Phill's first Shadow arrow hits centre, penetrates target and backstop; second Desolation shot damages material along a narrow destructive channel without damaging the bow's limbs. Artemis, Mira, Umbra and Jake observe. Phill names the new bow **Troublebug**, accepted in the scene. Phill tells the group he upgraded the Epic skill and shares its new description; Jake, Caleb, Eve, Mira, Artemis, Art and Umbra react to the consent/compatibility and identity/ownership restrictions. Phill OOC notes first new Profession level but the source provides **no numeric level notification**; check higher-authority stat sheet before changing level. `/reload` is an OOC tooling refresh; `/transcript` is capture, not an event. No on-page combatant fight (stationary targets only). **Target hints:** bow equipment name and trials, skill knowledge boundaries, crafting reference, current state.

## ALT-INDEX-20261102-002 — B-grade racial evolution and skill-rarity audit capture
**Status:** MERGED — promoted at `ALT-SYNC-20261102-079`/`-080`; evidence indexed, not promoted. **Source:** `TX-ASC-20261101-008` shard-001 msgs 0001–0011. Phill declares Profession [Crafter of Unbound Worth]. OOC correction says Race level equals average of Class and Profession; both 350, Race reconciled to 350, triggering B-grade Human evolution. He chooses **[Adaptive Spirit of Man]** and **[Curious Spirit of Man]**; subsequent response corrects premature 'Race Evolution Complete' and depicts System void evolution to [Human (B)], +54 all stats/+135 free per race level, racial skill bonuses, and [Evolution (B)] title. At user's explicit request, [Sovereign of the Hunt] Bloodline evolves with dormant imprints from genuinely earned adaptations, distinct from hypothetical future-self adaptation. Class rarity audit reduces [Arrow of Desolation], [Fangs of Desolation], [Relentless Hunt] Legendary→Ancient; Profession audit reduces [Perfect Harvest of Worthy Prey] Ancient→Epic, while retaining functionality. **Important temporal distinction:** this audit precedes the successor-bow craft in TX-ASC-20261101-005, where the Epic harvesting skill evolves to Sacred [Inheritance Without Possession]; do not revert the later skill. User closes with OOC request to recover missing branch content, not a story event. Check latest stat sheet, title, race, and reconciled skill lists before promoting any mechanics. No fight in this package. **Target hints:** stat sheet, race evolution and skill rarity, Bloodline, current state, mechanics and provenance.


## ALT-INDEX-20261102-003 — Artemis course and Jake's alchemy challenge
**Status:** MERGED — course progress and Art/Jake/Mira portrayal promoted at `ALT-SYNC-20261102-081` (CP034); transcript callback indexed, no long-term canon promotion.
**Sources:** `TX-ASC-20261102-013` shard-001 msgs 0001–0015; `TX-ASC-20261102-014` shard-001 msgs 0001–0016; `TX-ASC-20261102-015` shard-001 msgs 0001–0016. These captures contain overlapping dialogue; treat the same course sections as single events, not multiple repetitions.
**Observations:** Art clears Artemis's first tilting-platform/turning-path section and is congratulated; Phill cheers her on while cuddling and kissing Mira, who reciprocates. Jake designs the next section as a **simulated, non-toxic alchemy stability challenge**, with three vessels, heat/cooling/mixing controls and a narrow target band. Jake states failure vents harmless bright-purple foam, resets the apparatus and costs time, rather than exploding. Art successfully stabilizes the reaction, panel confirms success and exit unlocks; no purple-foam failure occurs. Phill and companions affectionately tease Art as 'smart bean' and 'adorable bean'; Art protests and jokes while concentrating. Jake says he recently made six vials of stabilized venom suspension, two supplied to Caleb, and Caleb says he witnessed the preparation. This is an on-page *claim about an off-page craft*, not a newly depicted alchemy creation or verified equipment inventory. Phill OOC explicitly authorizes characters' independent off-page activity. Jake and Caleb banter about dangerous past lab work; don't invent specific off-page incidents beyond dialogue. **No combat encounter** in this range. End at Phill saying he wants to squish Art after she celebrates.
**Target hints:** Art/Jake/Mira portrayal, course progress, independent character agency, optional Jake alchemy claims, live scene endpoint. Verify against newer current state before promotion.

---

## ALT-CP-20261102-034 — Phill's soul space — obstacle course finished; Art's Alibi; debrief
**Status:** MERGED by `ALT-SYNC-20261102-081`.
**Recorded:** 2026-11-02 from the owner's export "Pathweave Status Update". **Source:** `TX-ASC-20261102-026`/`-027` (266 msgs, exact, continuous from `[[start]]`; the only exact source for 026 0001-0006, 0170-0183 and 0258-0266; contains CAP-ASC-20261102-000066..078); chunks `140`–`142`.

- [scene] After Horizon's naming, the rotating course runs for Art (Artemis, Jake alchemy, Mira, Caleb, Eve, Umbra, Phill), Umbra (Art, Jake, Caleb, Mira, Artemis, Phill's library, Eve; 3:07 left) and Phill (Caleb 26 s, Jake 18 s, Mira 29 s, Artemis 8 s, Umbra 7 s, Art 17 s, Eve 13 s; bell at 8:00, two minutes). Phill's cognitive threads are internal cognition, not a skill. | targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `06_Resolved_Threads.md`
- [relationship] Art: Phill's glass-maze gift is a large Vex fox teddy she names **Alibi**, with a recorded telepathic "I love you, Art"; Phill will stay the night with her tonight; Art may try pottery and the first thing she is proud of is Phill's mug. Phill's taxonomy of partners (Art chaos; Mira nature and patience; Eve logic and systems; Artemis hunting and fighting; Umbra protecting people, exploits, paperwork and reading). | targets: `03_Relationship_Map.md`, `05_`, mirrors
- [relationship] Umbra: the library room (her own books preserved, "Proud of you love"), and her revenge debts to Mira ("Later") and Art; she will not let Mira use "Shadelette". | targets: `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, mirrors
- [correction] Owner OOC: stop the "I liked you better", "good/better" and "there it is" habits; characters may invent things; cognitive threads are not a skill; characters must not know what Phill sees with his threads; the books were not individually sorted in two minutes. | target: `08_Retcons_and_Corrections.md`
- [debrief] Group verdicts; Phill rates Umbra's security room hardest (rerun without the lever: 2:18.74). Phill tells Art, Mira, Eve and Artemis that Jake, Caleb and Umbra, "especially Jake", are bad at poker. | targets: `00_`, `04_`, `10_`

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034
**Status:** PARTIAL; no story advancement.

**Actions:** imported `TX-ASC-20261102-026`/`-027` (commit `86b7984`); indexed (chunks `140`–`142`) and marked `TX-ASC-20261102-016`–`-027` done (`-013`–`-015` were indexed by `ALT-INDEX-20261102-003`); recorded and promoted CP034; rotated the ledger (exact copy: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`) and the state (`state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261102-033.md`). No fights. **Left PENDING:** B-grade Class per-level bonuses (not established); `ALT-CP-20261031-031`; older coverage repairs; index backlog `TX-ASC-20261101-006`–`-008` (content covered by `TX-ASC-20261102-011`).

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced, endpoint advanced
**Status:** PARTIAL; no story advancement.

**Actions:** merged `main` (CAP-079); the CI importer had numbered the CAP-079 package `TX-ASC-20261102-026`, colliding with the owner-export package, so it is renumbered **`TX-ASC-20261102-028`** (package order fixed). Imported `TX-ASC-20261102-029` (8 msgs; follows `-027`; msgs 0001-0005 = CAP-079 msgs 0011-0015); indexed (chunk `143`); marked `-028`/`-029` done. **CP034 endpoint extended (not a new checkpoint):** 1,000-chip buy-in, Umbra about 400, Phill over 7,000 (rebuys), pair-of-2s hand against Jake; Sable introduced to Eve, Art, Artemis and Mira (8,300 chips); Caleb "tried to sue" Sable. | targets: `00_CURRENT_STATE.md`, `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, `09_Open_Questions.md`, `character_sheets/current/Sable_Character_Sheet.md`, mirrors

**Left PENDING:** as `ALT-SYNC-20261102-081`.


## ALT-INDEX-20261103-001 — Phill and Art's private evening, consent and bedroom
**Status:** MERGED at `ALT-SYNC-20261103-083`; original evidence and observations retained.
**Observations:** Art and Phill privately discuss wanting to take their relationship into sexual intimacy; both express affirmative desire, no deadline, and freedom to change their minds. Phill teleports them while kissing from his soul space to Art's living room. Art invites Phill upstairs and shows him her personal bedroom; on-page design: warm pale plaster, dark wood, muted greens/rust/cream, low broad bed, layered blankets, cushioned window seat, practical desk, personal shelves, bow/field-gear stand, hardy plants, no goddess iconography. Art describes it as a home she chose for herself. They share repeated affectionate kisses, mutual declarations of love, and move onto her bed. Art actively takes the lead at moments, asks whether Phill is comfortable, and he affirms. They remove some clothing and rest close together; the last indexed user line is 'Me too my love'. **No consummation is established in this indexed range.** `/reload`, `[[refresh]]` and transcript-status comments are OOC maintenance, not in-story actions; refresh explicitly reports an unsaved bedroom scene versus older durable soul-space endpoint. Avoid inferring later outcomes or promises beyond the evidence. **Target hints:** Art portrayal and agency, relationship, bedroom description, current-state reconciliation; check later captures before promotion.


## ALT-INDEX-20261103-002 — Art and Phill's first intimate night and aftermath
**Status:** MERGED at `ALT-SYNC-20261103-083`; original evidence and observations retained.
**Observations:** In Art's bedroom, Phill and Art continue their consensual private evening. Art playfully takes initiative, explores a more mischievous and adventurous side, checks Phill's comfort repeatedly, and he explicitly affirms consent. Art's confidence develops and the pair proceed to their first sexual intimacy together, followed by affectionate conversation and cuddling. Art is pleased, playful and emotionally engaged; both affirm wanting continued closeness. They joke about Alibi's disrupted bedtime and about Art being mischievous. Their dialogue establishes mutual enjoyment, but should not be extrapolated into commitments or facts not shown. The narrative endpoint of this batch is Phill joking that he is not recommending 'his naughty elf' to anyone. **Important:** This supersedes the *intermediate endpoint* of index 138, which stopped before consummation. The source is intimate and private: integrate discreetly at the relationship/timeline level, avoiding unnecessary explicit details. OOC requests are direction, not separate in-story dialogue. No fight, level, item, or mechanical changes. **Target hints:** relationship map, Art portrayal, timeline, live scene state, later `TX-ASC-20261103-007` before final endpoint reconciliation.


## ALT-INDEX-20261103-003 — Phill and Art's affectionate aftermath, agency and teasing
**Status:** MERGED at `ALT-SYNC-20261103-083`; original evidence and observations retained.


## ALT-SYNC-20261103-083 — Art and Phill's private evening
**Status:** PARTIAL. Promoted ALT-INDEX-20261103-001, -002 and -003 to Character Bible, Relationship Map, Timeline, Art's dedicated character sheet, and live scene state. Evidence: TX-ASC-20261103-001 through -007. No story advancement or new checkpoint; this separate maintenance chat has no unsaved in-character scene. Older coverage repairs, CP031 provenance, and unsettled B-grade class bonus remain unresolved. Semantic-index backlog was zero at sync start.


## ALT-INDEX-20261103-004 — Nessa's Academy arrival and Phill's kitchen clearance
**Status:** MERGED at `ALT-SYNC-20261103-084`; original evidence retained. **Sources:** `TX-ASC-20261103-008` (15 messages), `-009` (18), `-010` (22); consecutive captures; no on-page fight. **Sequence:** Phill and Art dress and teleport near Academy admissions. Art adopts the undercover trainee name **Nessa**; OOC explicitly corrects the mistakenly reused name Tessa (an existing trainee). She convincingly plays a stranger to Phill's Academy cover Jake, accepts a cookie, and heads alone into admissions to inquire about enrollment; **no admission or enrollment result is shown**. At 06:10 Phill heads to Academy kitchens to help with breakfast and bake a cake for Adrian Vale's retirement. Supervisor tests Phill's shadow arms for knife work, heat, obstacle handling and safe emergency stop, then approves their use under kitchen supervision. Phill demonstrates 50 arms, reduces to **eight permitted active arms**; normally no more than **two cutting tools** simultaneously, heat/staff safety, immediate compliance with stop orders. Ceiling routing is expressly approved; higher arm limits may be reconsidered after several mornings. During breakfast, two arms are assigned service-window duties, others prep/support; cake work is done in parallel. Phill states he typically uses around 100 shadow arms for home gatherings of 14 plus possible Minagas; this is a character claim, not a mechanical cap. Cake is baked; a shadow inside the oven monitors crumb, and at the last indexed action Phill orders another shadow to remove the ready cake to a cooling rack, while the probe shadow turns off/cleans oven. **Do not invent cake decoration/completion or retirement-party delivery.** OOC corrections clarify cake already ready for baking and service assignment already answered; no new skills, stats or equipment. **Target hints:** Academy cover identities and Art portrayal, relationship knowledge boundaries, kitchen permission and safety limits, Adrian retirement cake project, current state, timeline, Phill crafting-project reference if tracked. `TX-ASC-20261103-011` remains pending for subsequent outcome.


## ALT-INDEX-20261103-005 — Academy kitchen breakfast instruction and retirement cake
**Status:** MERGED at `ALT-SYNC-20261103-084`; original evidence retained. **Evidence:** `TX-ASC-20261103-011` shard-001 messages 0001–0016 (16 captured; 2 leading messages overlap previous package; 14 new). **Observations:** At the Academy kitchen under the cover name Jake (Phill), his eight permitted shadows maintain breakfast service and prepare a chocolate retirement cake. A shadow monitors baking by sensing cake structure, removes it intact and cleans the oven; other shadows prepare chocolate filling, ganache, tempered swirls and a 'Happy Retirement' plaque. The cake is cooling and components are ready, but final assembly is not shown. The supervisor initially insists on an eight-shadow limit. Phill teaches cooks to shape fried eggs and control heat, steam, sticking, and texture; then demonstrates soft scrambled eggs and French omelettes and omurice. Staff improve, supervisor praises the instruction and conditionally raises the shadow allowance to **twelve for the next service**, provided the current service continues smoothly and safety rules remain. The supervisor says omurice will go on the menu. Phill offers to return after classes and before dinner for more teaching; **no acceptance is captured**. **Exact endpoint:** Phill's offer. **No combat, mechanics, inventory, or confirmed cake completion.** **Target hints:** Academy kitchen interactions, teaching reputation, cake preparation, supervisor's conditional allowance, scene endpoint. Check later captures and existing canon before promotion.


## ALT-SYNC-20261103-084 — Academy arrival, breakfast kitchen and retirement cake
**Status:** PARTIAL; both Academy discoveries promoted into timeline, threads, Art mirror, current state and Phill's crafting-project reference. Original duplicate ledger ID for the second discovery disambiguated as ALT-INDEX-20261103-005. No new in-character activity or checkpoint. Older unresolved coverage, provenance and class-bonus matters remain PENDING. Sources TX-ASC-20261103-008 through -011.

## ALT-SYNC-20261103-085 — Owner ruling: Art registered at the Academy as Nessa
**Status:** MERGED (owner canon ruling, 3 November; no new transcript). **Resolves:** OT `ALT-SYNC-20261103-084` "Art's Nessa cover and admissions". **Supersedes:** the proposed Room 218 and shared-seating arrangement (never canon).
**Ruling:** Art's admissions succeed; she is registered and will attend as **Nessa**, independently — not joining Phill, Umbra, Jake Thayne and Caleb's group. Her relationship with Phill and her familiarity with the others are concealed. **Only Phill and Art know.** Placement: Room **224** (same residential wing, further down the corridor; not between Vi 217 and Eli 219); same intake; experienced-transfer pathway after excellent entrance assessments; most core classes overlap; seating independently chosen; publicly strangers except her brief admissions introduction to Jake (Phill) and his cookie; memories and abilities fully retained, no artificial restriction. Art knows exactly who everyone is; her unfamiliarity is a deliberate performance, not amnesia. In genuine privacy she may drop the act with Phill; their relationship is unchanged. Immediate scene: the four sit near the front; Nessa, enrolled in the same lecture, arrives separately and sits elsewhere without approaching them, exchanging familiar looks or showing interest in Phill.
**Identity rule:** Nessa follows the same cover-layer rules as Jake/Vi/Charlie/Eli — same person, not a new character; cover facts on `character_sheets/covers/Nessa_cover_of_Art.md`, real facts on Art's records. Not the pre-existing trainee **Nessa (second year)** (`ALT-CP-20261021-027`).
**Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `character_sheets/00_Character_Sheets_INDEX.md`, `character_sheets/covers/` (new Nessa record, index and the four cover records), both Art sheets, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `control/00b_Project_Instructions_and_Session_Rules.md`.

## ALT-SYNC-20261103-086 — Owner ruling: second-year trainee renamed Brynn; Nessa (Art) timetable
**Status:** MERGED (owner request, 3 November; no new transcript).
**Rename:** the second-year trainee the four met while exploring classrooms (`ALT-CP-20261021-027`), previously recorded as **Nessa**, is renamed **Brynn**. "Nessa" at the Academy now means Art's cover only. Live canon records are updated; transcripts, ledger archives and older ledger entries keep the original wording as evidence (see `08_Retcons_and_Corrections.md`). Resolves OT "Name clash" (`ALT-SYNC-20261103-085`).
**Timetable:** Nessa (Art) is given a timetable on the same framework as the four: `reference/Court_of_Shadows_Training_Academy_Nessa_Timetable.md` (images `reference/images/family_intake_timetables/nessa_*.png`). Same cohort section for core classes; her split periods are with cohort or transfer trainees; she is on a different team for every team exercise; her own study table; a transfer-pathway advanced-standing slot in place of the four's path-specific slot; entrance assessments at admissions stand in for the Week-1 baselines. An easy-to-read comparison of all five is in `reference/Academy_Timetables_Quick_Reference.md`. No scores, partners, team-mates or intake-week dates are established.
**Targets updated:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `character_sheets/covers/` (index, Nessa and the four cover records), `court_of_shadows/02_The_Academy_and_Student_Life.md`, `reference/Court_of_Shadows_Undercover_Recruit_Exercise.md`, `reference/Court_of_Shadows_Training_Academy_Family_Intake_Timetables.md`, `control/00b_Project_Instructions_and_Session_Rules.md`.

## ALT-CP-20261103-035 — Academy breakfast, cake and pre-lecture classroom
**Status:** SAFE SCENE FACTS MERGED by `ALT-SYNC-20261103-087`; literal transcript provenance **PENDING REPAIR**. Checkpoint and safe sync changes land together in one operation.
**Sources:** active visible conversation after CAP-ASC-20261103-000090; CAP-ASC-20261103-000091 PARTIAL (later OOC owner approval, one non-verbatim assistant timetable block); missing intervening literal messages recorded as `GAP-ASC-20261103-001`. No exact missing dialogue reconstructed.
- [scene] Supervisor **Bram**, after-class culinary class accepted; eight shadows this breakfast, conditional twelve next service; four-person special breakfast. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `court_of_shadows/02_The_Academy_and_Student_Life.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.
- [craft] Adrian Vale's decorated chocolate cake complete; delivery pending. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `reference/Phill_Crafting_Projects.md`.
- [scene] Four academy covers seated near front of Three Shadows founding lecture before it begins; independent Nessa attendance and secrecy still govern; Nessa's entry into the classroom not yet shown. Targets: `00_CURRENT_STATE.md`, `04_Timeline.md`, `character_sheets/covers/Jake_cover_of_Phill.md`.

## ALT-SYNC-20261103-087 — Academy morning continuation
**Status:** PARTIAL. The above safe scene facts were merged into their authority/domain and cover/crafting reference targets. Art's approved Nessa registration, Room 224, separate classroom placement and timetable, and Brynn rename were **already MERGED** at `ALT-SYNC-20261103-085` and `-086`; do not duplicate them. No numerical mechanics, skills, inventory, equipment, or new relationship changes.
**Coverage:** `CAP-ASC-20261103-000091` verified as a file with **PARTIAL** scope, and one assistant message is non-verbatim. `transcripts/gaps/GAP-ASC-20261103-001.yaml` and `reference/TRANSCRIPT_GAP_AUDIT.md` mark the unsolved exact-text issue. Historical coverage repairs and other PENDING/PARTIAL entries remain unchanged. `ALT-CP-20261031-031` stays provenance-pending; the currentization bonus question remains unresolved. Every new target is checked after commit.

## ALT-INDEX-20261103-006 — OOC Nessa placement proposal, correction and approval
**Status:** MERGED (no new deltas); every approved fact was already merged at `ALT-SYNC-20261103-085`/`-086`. **Evidence:** `TX-ASC-20261103-012` shard-001 msgs 0001–0007 (`CAP-ASC-20261103-000091`), PARTIAL coverage, msg 0002 non-verbatim (`GAP-ASC-20261103-001`, still unresolved). Room 218 and shared seating (msg 0002) superseded by the user's correction (msg 0003) and approval (msg 0005) of Room 224, independent seating and stranger cover. No fight, mechanics or items. Callback index `145`.

## ALT-SYNC-20261103-088 — Same-day transcript review and retirement-cake correction
**Status:** PARTIAL (maintenance only; no story advancement, endpoint unchanged from `ALT-CP-20261103-035`). **Review:** all twelve 3 November packages (`TX-ASC-20261103-001`–`-012`) are now `semantic_index: done`; SYNC083–087 promotions spot-checked in current state, timeline, open threads, cover records, the Academy domain file and the crafting reference. **Correction:** the retirement cake's recipient is **Keth Varun** (mock "retirement" tea), not student Adrian Vale. That name came from assistant narration in `CAP-ASC-20261103-000088` and was carried into `ALT-INDEX-20261103-004`/`-005`, `ALT-CP-20261103-035` and SYNC084/087. Those older entries are kept as written; live targets updated: `00_CURRENT_STATE.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`, `character_sheets/covers/Jake_cover_of_Phill.md`, `reference/Phill_Crafting_Projects.md`, callback index `141`. **Still open:** `GAP-ASC-20261103-001` (original export needed), older coverage repairs, `ALT-CP-20261031-031` provenance, currentization bonus question. Semantic-index backlog is **zero** (the current-state note that `TX-ASC-20261101-006`–`-008` were pending was stale; corrected).
