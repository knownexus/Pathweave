# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** the exact active ledger as it stood after `ALT-SYNC-20261102-080` (before this rotation) is preserved verbatim at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`. It holds, in full, `ALT-INDEX-20261101-014`, `ALT-CP-20261101-032`, `ALT-SYNC-20261101-074`/`-075`, `ALT-CP-20261102-033` and `ALT-SYNC-20261102-076` to `-080`, all now MERGED or historical. Earlier archives remain authoritative for their spans.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261102-034`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261102-082` (`PARTIAL — owner exports TX-ASC-20261102-026/-027/-029 imported and indexed; CP034 promoted and extended; B-grade Class per-level bonuses not established; older coverage repairs and ALT-CP-20261031-031 remain`)
- Next checkpoint sequence: `035`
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
**Status:** PENDING discovery only, no canon promotion. **Sources:** `TX-ASC-20261103-001` shard-001 msgs 0001–0019; `TX-ASC-20261103-002` shard-001 msgs 0001–0028; `TX-ASC-20261103-003` shard-001 msgs 0001–0016. Adjacent captures overlap; count repeated exchanges once.
**Observations:** Art and Phill privately discuss wanting to take their relationship into sexual intimacy; both express affirmative desire, no deadline, and freedom to change their minds. Phill teleports them while kissing from his soul space to Art's living room. Art invites Phill upstairs and shows him her personal bedroom; on-page design: warm pale plaster, dark wood, muted greens/rust/cream, low broad bed, layered blankets, cushioned window seat, practical desk, personal shelves, bow/field-gear stand, hardy plants, no goddess iconography. Art describes it as a home she chose for herself. They share repeated affectionate kisses, mutual declarations of love, and move onto her bed. Art actively takes the lead at moments, asks whether Phill is comfortable, and he affirms. They remove some clothing and rest close together; the last indexed user line is 'Me too my love'. **No consummation is established in this indexed range.** `/reload`, `[[refresh]]` and transcript-status comments are OOC maintenance, not in-story actions; refresh explicitly reports an unsaved bedroom scene versus older durable soul-space endpoint. Avoid inferring later outcomes or promises beyond the evidence. **Target hints:** Art portrayal and agency, relationship, bedroom description, current-state reconciliation; check later captures before promotion.


## ALT-INDEX-20261103-002 — Art and Phill's first intimate night and aftermath
**Status:** PENDING discovery only; no canon promotion. **Evidence:** `TX-ASC-20261103-004` (18 messages), `TX-ASC-20261103-005` (23 messages), `TX-ASC-20261103-006` (16 messages). Adjacent captures overlap; repeated messages represent one event.
**Observations:** In Art's bedroom, Phill and Art continue their consensual private evening. Art playfully takes initiative, explores a more mischievous and adventurous side, checks Phill's comfort repeatedly, and he explicitly affirms consent. Art's confidence develops and the pair proceed to their first sexual intimacy together, followed by affectionate conversation and cuddling. Art is pleased, playful and emotionally engaged; both affirm wanting continued closeness. They joke about Alibi's disrupted bedtime and about Art being mischievous. Their dialogue establishes mutual enjoyment, but should not be extrapolated into commitments or facts not shown. The narrative endpoint of this batch is Phill joking that he is not recommending 'his naughty elf' to anyone. **Important:** This supersedes the *intermediate endpoint* of index 138, which stopped before consummation. The source is intimate and private: integrate discreetly at the relationship/timeline level, avoiding unnecessary explicit details. OOC requests are direction, not separate in-story dialogue. No fight, level, item, or mechanical changes. **Target hints:** relationship map, Art portrayal, timeline, live scene state, later `TX-ASC-20261103-007` before final endpoint reconciliation.


## ALT-INDEX-20261103-003 — Phill and Art's affectionate aftermath, agency and teasing
**Status:** PENDING discovery only. **Evidence:** `TX-ASC-20261103-007` shard-001 messages 0001–0015, with one leading message overlapping the preceding capture. **Observations:** In Art's bedroom after their first intimate night, Phill jokes about keeping Art to himself. Art explicitly says she chooses to be his girlfriend and 'naughty little elf' by her own agency, not because he 'called dibs'; she playfully claims him for the night too. Both reaffirm love and adoration. Art says the evening could have been frightening but felt loving even while she was nervous, playful and vulnerable. They trade playful nose-licking and nose-kissing, and Art jokes that Mira already knows she is affectionate. The final indexed user line is 'Oh Mira definitely knows'; **do not invent Art's response or later endpoint.** This package completes the current semantic-index backlog at time of indexing. **No combat, mechanics or item changes.** **Target hints:** Art character portrayal, Phill–Art relationship map, timeline, current scene endpoint, independent choice and emotional agency; verify against newer state before promoting.
