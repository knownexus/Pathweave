# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact ledger content through `ALT-SYNC-20261025-039`, including the merged `ALT-INDEX-*` discovery entries and `ALT-SYNC-20261021-028`…`038` records, is preserved at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261025-039.md` (same blob). Earlier rotation:  exact prior active-ledger content through `ALT-SYNC-20261022-033` is preserved at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_SYNC033.md` (same blob). Earlier archives remain in place. This active ledger carries only the metadata, still-open coverage repairs, PARTIAL sync records and the latest checkpoint/sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261022-030`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261029-057` (`PARTIAL — all discovery entries promoted, mirrors and indexes currentized; only coverage repairs remain`)
- Next checkpoint sequence: `031`
- Pending/PARTIAL ASCENDANT checkpoints: `0`
- Pending coverage-repair items tracked by ledger: `10`
- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` is the last fully merged safe-canon checkpoint/sync (previously `ALT-CP-20261021-029 / ALT-SYNC-20261022-032`).
- Merged historical work through `ALT-SYNC-20261022-033` (including `ALT-CP-20261018-023`, the CP026–CP029 checkpoints, the ALT-INDEX entries and `ALT-IMPORT-20261022-001`) is preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_SYNC033.md`; earlier work in the older ledger archives.

---

## Coverage repairs still open

### ALT-COVERAGE-REPAIR-20261018-010 — later continuation missing shard
**Status:** `PENDING`.
The user explicitly removed the declared sixth shard of the older candidate source and instructed that it be ignored for CP022 promotion. Never reconstruct it; repair only from a later user-authorized exact source.

### ALT-COVERAGE-REPAIR-20261018-011 — Part8→Part9 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-001`.
Only an exact later export may repair the missing literal span. CP023's compacted glaive/armour/Caleb/family-day facts therefore remain pending.

### ALT-COVERAGE-REPAIR-20261018-012 — Part6→Part7 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-002`.
Package `TX-ASC-20261018-003` preserves exact text from the first recoverable message onward but not the compacted earlier continuation.

### ALT-COVERAGE-REPAIR-20261019-013 — prior `/transcript` completion-message gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-001`.
The exact final assistant completion message at the Part12→13 boundary remains unavailable verbatim. Never reconstruct it from summaries or commit prose.

### ALT-COVERAGE-REPAIR-20261019-014 — Part13→Part14 compacted story gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-002`.
The unavailable literal span includes the B-grade evolution, form/media experiments, flight/proxy work, race and restaurant arrival. Semantic canon may preserve established facts; literal repair requires exact source.

### ALT-COVERAGE-REPAIR-20261021-015 — CAP30→CAP31 compacted residential span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261021-001`.
CAP30 ends exactly at the `/transcript` progress message while the group is locating residential rooms. CAP31 resumes exactly at Jake's Cookie Assassin note. The missing literal span includes the room-number/room-inspection sequence, nearby trainee introductions and common-room cookie socializing. Semantic continuity is checkpointed; exact dialogue/narration must not be reconstructed.

### ALT-COVERAGE-REPAIR-20261022-016 — CAP25→CAP26 Mira-fight span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261022-001`.
`TX-ASC-20261020-006` opens mid-fight, so the opening and body of Mira's circle-boundary fight (`FIGHT-ASC-0185`) are not in the retained transcript. Only an exact later export may repair it.

The older pending coverage repairs `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002` and `ALT-COVERAGE-REPAIR-20261011-005` remain open in their archived ledger/source records and are still counted above.

---

## ALT-CP-20261022-030 — Academy first instruction day (from the canonical transcript)
**Status:** `MERGED` via `ALT-SYNC-20261022-033`. **Source:** `TX-ASC-20261022-001` msgs 0001–1004 (owner-designated canonical export; some assistant replies absent). **Endpoint:** about 15:40, ground-floor corridor of the residence; Jake (Phill), Vi (Umbra), Charlie (Jake Thayne) and Eli (Caleb) heading to the Academy entrance to meet Tessa; duck silent in Charlie's bag. **Key changes:** restricted Phill learned his identity and the exercise, chose to continue under cover with combat memories sealed, relearned connection-movement, recovered his black storage ring, activated Thread Phill; kitchen access recommended (supervised); two revenge coalitions (Mira + Novi, Art + Artemis). **Targets:** current state, Character Bible, Relationship Map, Timeline, Open Threads, mechanics reference, glossary, exercise reference §14, new cover records.

## ALT-INDEX-20261025-023 — Shadownet translator and subsequent private scene
**Status:** MERGED via `ALT-SYNC-20261027-044` (the Shadowed Assembly upgrade Ancient → Legendary is owner-confirmed in `TX-ASC-20261025-003` and recorded in File 02; the private scene is not promoted).
**Observations:** Phill builds a shadow-resonance translator and receives a narrated rarity upgrade for Shadowed Assembly from Ancient to Legendary; verify the authoritative stat sheet and exact System mechanics before adopting. He gives Umbra the device for Court testing. Phill proposes voluntary shadow reconnaissance; Umbra distinguishes Court intelligence practices from arbitrary intrusion, while Caleb rejects using his room as a test. Ori and Vey remain present in Shadowchat. After returning to Phill's room, Phill and Umbra engage in a private consensual authority-role exercise; this is contextual, not a permanent shift in relationship boundaries. No combat or GAP closure.


## ALT-INDEX-20261025-025 — Recruit role-play conclusion and quiet time
**Status:** MERGED via `ALT-SYNC-20261025-040` (bounded promotion).
**Source:** `TX-ASC-20261025-005` msgs 0001–0036 (callback chunk 085). Continues `TX-ASC-20261025-004`. In-role admission to the Court and Umbra's pride in it; five quiet minutes seated. No fight, no GAP closure.


## ALT-SYNC-20261025-039 — Remaining discovery entries promoted
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261025-007`–`015`, `017`, `019`–`022`, `024`; `016`, `018` reviewed (nothing durable); `023` partly. Checked against `TX-ASC-20261023-007`, `TX-ASC-20261024-001`–`005`, `TX-ASC-20261025-001`–`004`, with spot-checks of names, Tessa's boundary and the translator (not a full reread). **Targets:** Character Bible, Relationship Map, Timeline, Open Threads, ledger. **Left PENDING:** Shadowed Assembly upgrade claim, existing coverage repairs.

## ALT-INDEX-20261025-026 — Guardian danger and Court founders (live capture package)
**Status:** MERGED via `ALT-SYNC-20261025-041` (bounded promotion; simulations and OOC rulings not promoted).
**Source:** `TX-ASC-20261025-006` (callback chunk 086).


## ALT-INDEX-20261025-027 — Court interview, Guardian questions and assessments
**Status:** MERGED via `ALT-SYNC-20261025-041` (bounded promotion; simulations and OOC rulings not promoted).
**Source:** `TX-ASC-20261025-007` (callback chunk 087).


## ALT-INDEX-20261025-028 — Interview discussion, Operational Review Associate offer and senior-meeting plan
**Status:** MERGED via `ALT-SYNC-20261025-041` (bounded promotion; simulations and OOC rulings not promoted).
**Source:** `TX-ASC-20261025-008` (callback chunk 088).


## ALT-INDEX-20261025-029 — Next morning, kitchen service and breakfast
**Status:** MERGED via `ALT-SYNC-20261025-041` (bounded promotion; simulations and OOC rulings not promoted).
**Source:** `TX-ASC-20261025-009` (callback chunk 089).


## ALT-INDEX-20261027-001 — Breakfast banter and noticeboards (live capture packages)
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261025-010`, `-011` (callback chunk 090).


## ALT-INDEX-20261027-002 — Breakfast end, noticeboard and first balance class
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261027-001` (callback chunk 091).


## ALT-INDEX-20261027-003 — Lunch, dance demo, memory release and the first senior meeting
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261027-002` (callback chunk 092).


## ALT-INDEX-20261027-004 — Observer access and Arbiter proposal
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261027-003` (callback chunk 093).


## ALT-INDEX-20261027-005 — Office pranks, System title for Jake, Realm passage
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261027-004` (callback chunk 094).


## ALT-INDEX-20261027-006 — Passage test, shared threads, second senior meeting
**Status:** MERGED via `ALT-SYNC-20261027-042` (bounded promotion; jokes, intimacy detail and simulations not promoted).
**Source:** `TX-ASC-20261027-005` (callback chunk 095).


## ALT-INDEX-20261027-007 — Second senior meeting: review process, retaliation and the Arbiter proposal
**Status:** MERGED via `ALT-SYNC-20261027-045` (bounded promotion).
**Source:** `TX-ASC-20261027-006` (callback chunk 096). Continues `TX-ASC-20261027-005`; ends mid-meeting.


## ALT-INDEX-20261027-008 — Second meeting conclusion and courtyard chase
**Status:** MERGED via `ALT-SYNC-20261027-046` (bounded promotion).
**Source:** `TX-ASC-20261027-007` (callback chunk 097).


## ALT-INDEX-20261027-009 — Courtyard fight result, operatives and Villy
**Status:** MERGED via `ALT-SYNC-20261027-046` (bounded promotion).
**Source:** `TX-ASC-20261027-008` (callback chunk 098).


## ALT-INDEX-20261027-010 — Causal rejection experiments and medical wing
**Status:** MERGED via `ALT-SYNC-20261027-046` (bounded promotion).
**Source:** `TX-ASC-20261027-009` (callback chunk 099).


## ALT-INDEX-20261027-011 — Save state, mana, soul pressure and title
**Status:** MERGED via `ALT-SYNC-20261027-046` (bounded promotion).
**Source:** `TX-ASC-20261027-010` (callback chunk 100).


## ALT-INDEX-20261027-012 — Night, 2,048 threads and re-block plan
**Status:** MERGED via `ALT-SYNC-20261027-046` (bounded promotion).
**Source:** `TX-ASC-20261027-011` (callback chunk 101).


## ALT-SYNC-20261025-040 — Latest transcript added, indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported `TX-ASC-20261025-005` (36 msgs, supplied by Phill as an export; raw file named without milliseconds), indexed it (chunk 085, `ALT-INDEX-20261025-025`) and promoted it to the Character Bible and Timeline. `00_CURRENT_STATE.md` provisional endpoint moved to its last message. **Left PENDING:** Shadowed Assembly upgrade claim, coverage repairs.

## ALT-SYNC-20261025-041 — "Refresh status" export and CAP 000043 added, indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported the three-part export (`TX-ASC-20261025-007`–`009`) beside the already packaged `CAP-ASC-20261025-000043` (`-006`), indexed all four (chunks 086–089, `ALT-INDEX-20261025-026`–`029`), promoted to Relationship Map, Timeline, Open Threads, and moved the provisional endpoint in `00_CURRENT_STATE.md`. `-006` and `-007` msgs 0025–0036 are the same exchange (count once). The export's part 3 header states 7 messages while 44 role blocks parse; the raw files are unchanged. The CAP receipt itself reports PARTIAL coverage. **Left PENDING:** Shadowed Assembly upgrade claim, coverage repairs.

## ALT-SYNC-20261027-042 — "Startup verification status" export and CAP 000044/000045 indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported the five-part export (`TX-ASC-20261027-001`–`005`, 762 messages) beside the already packaged `CAP-ASC-20261025-000044`/`000045` (`TX-ASC-20261025-010`/`-011`), indexed all seven (chunks 090–095, `ALT-INDEX-20261027-001`–`006`), promoted to Relationship Map, Timeline, Open Threads and Character Bible, and moved the provisional endpoint in `00_CURRENT_STATE.md`. The two captures duplicate `TX-ASC-20261027-001` msgs 0003–0040 (count once). **Left PENDING:** Shadowed Assembly upgrade claim, Jake's [Long-Suffering Companion] title sheet check, coverage repairs. Promotion drew on a digest read plus full reads of the key passages, not a line-by-line reread of 762 messages.

## ALT-SYNC-20261027-043 — Mirrors, sheets and indexes currentized to 27 October
**Status:** PARTIAL; no story advancement or checkpoint. Folded the 22–27 October promotions into the lower layers: `07b_Mechanics_Reference.md`, `02_Phill_Stat_Sheet.md` (no stat change), both Phill skill sheets, the current mirrors for Phill, Umbra, Jake Thayne and Caleb Thayne, new current sheets for Tessa and for Ori and Vey (index updated), all four Academy cover records (section 8), the glossary, `reference/Court_of_Shadows_Training_Academy.md` §23 and the calendar, the callback knowledge-boundary guard and reverse provenance map, `06`/`08`/`09`, superseded markers on stale `03`/`05` lines, and `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0187`, `-0188`). **Not changed:** Mira, Art, Artemis and other mirrors (no new facts), Vex Inc files, visual identity locks (no new appearance facts beyond the barn-owl and shadow skin forms already noted as unlocked). **Left PENDING:** Shadowed Assembly upgrade claim, Jake's title sheet check, coverage repairs.

## ALT-SYNC-20261027-044 — Shadowed Assembly upgrade and Jake's title confirmed
**Status:** PARTIAL; no story advancement or checkpoint. Owner pointed to the transcripts: `TX-ASC-20261025-003` carries Phill's out-of-character confirmation that [Shadowed Assembly] upgraded (Ancient → Legendary, on building the Shadownet translator), and `TX-ASC-20261027-004` carries the System text of Jake's [Long-Suffering Companion] title. Recorded in `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, Phill skill sheet and mirror, Jake's current sheet, glossary, Open Threads, Open Questions and `00_CURRENT_STATE.md`; `ALT-INDEX-20261025-023` marked MERGED. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-045 — Transcript added to the end, indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported `TX-ASC-20261027-006` (16 msgs, a continuation export), indexed it (chunk 096, `ALT-INDEX-20261027-007`), promoted it to Relationship Map, Timeline, Open Threads, Umbra mirror, glossary and provenance map, and moved the provisional endpoint in `00_CURRENT_STATE.md`. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-046 — "Refresh canon status" export indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported the five-part export (`TX-ASC-20261027-007`–`011`, 734 messages), indexed all five (chunks 097–101, `ALT-INDEX-20261027-008`–`012`), promoted to Relationship Map, Character Bible, Timeline, Open Threads, resolved/corrections/questions, glossary, 07b, File 02 (title, 2,048 threads), skill sheets, Phill/Umbra/Villy/Jake mirrors, Jake cover, callback guards and provenance map, added `FIGHT-ASC-0189`–`0192`, and moved the provisional endpoint. Promotion drew on a digest of all messages plus full reads of the key passages, not a line-by-line reread. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-047 — extent of causal rejection and save state; thread rulings
**Status:** PARTIAL; no story advancement or checkpoint. Owner added: every thread is about twice as fast, it survives the memory re-block, and the knowledge of how and why it increased does not. Recorded the full extent (mechanism, difficulty, consent effects, tested range, untested limits) of causal rejection and the modular save state in the new `skill_sheets/Phill_Causal_Rejection_and_Save_State.md`, with rulings in File 02, `07b`, both Phill skill sheets, the Phill mirror, Jake's cover, glossary, callback guard, open questions and state. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-048 — Personal Authority: causal authority recorded in the stat sheet
**Status:** PARTIAL; no story advancement or checkpoint. Added to `02_Phill_Stat_Sheet.md` a consolidated Personal Authority record with the new **causal authority** aspect, its boundaries (standing, consent, understanding first, not universal) and the observed uses of his Authority; cross-referenced in `07b`, Phill's skill sheets and mirror, the Bible, glossary and open questions. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-049 — shadow armour with shadow skin; shadow and travel experiments
**Status:** PARTIAL; no story advancement or checkpoint. Updated the shadow armour entries (File 02, `07b`, Phill skill sheet and mirror) to reference its combination with shadow skin; added the new `skill_sheets/Phill_and_Umbra_Shadow_Armour_Skin_and_Travel.md` covering the shadow-strand control experiments and the shadow-connection travel and passage experiments Phill and Umbra ran; mirrored in Umbra's sheet, glossary and provenance map. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-050 — dedicated Court of Shadows folder
**Status:** PARTIAL; no story advancement or checkpoint. Added `court_of_shadows/` (index plus nine files): Court and Umbra, Academy and student life, classes and lecturers, senior officials and administration, Phill's role (Shadow Adviser designation and Operational Review Associate trial), Office of the Arbiter, aware shadows and Shadownet, operations and medical wing, open items and knowledge boundaries. Officials and instructors unnamed on page were given **owner-requested provisional names**, flagged `PROVISIONAL-NAME`. Registered in `control/branch_registry.yaml`; cross-referenced in the Academy reference, glossary, provenance map, timeline and open threads. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-051 — Umbra's Yes/No/Maybe form recorded
**Status:** PARTIAL; no story advancement or checkpoint. Added the owner-supplied completed form as the restricted reference `reference/Umbra_Yes_No_Maybe_Private_Preferences.md` (Sex & Kink, Language, Feelings), a pointer and headline in Umbra's sheet, knowledge guard (Phill and Umbra only) and provenance row, and a note in the Relationship Map. Consent stays contextual. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-052 — Phill's Yes/No/Maybe form recorded
**Status:** PARTIAL; no story advancement or checkpoint. Added the owner-supplied completed form as the restricted reference `reference/Phill_Yes_No_Maybe_Private_Preferences.md` (companion to Umbra's), with a pointer in Phill's sheet, knowledge guard and provenance row. Consent stays contextual. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-053 — Yes/No/Maybe indicator legend
**Status:** PARTIAL; no story advancement. Owner supplied the indicator legend (T = top/giver, B = bottom/receiver, X = never tried, ! = favourite/very interested); added to both private preference references. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-054 — standing rule: Adult Intimacy and Romance
**Status:** PARTIAL; no story advancement. Owner added a standing narration rule (no automatic fade-to-black for consenting adults; stay present, non-graphic detail, keep characterisation, remain in the aftermath) to `07_Rules_and_System_Mechanics.md`, refining B.1 item 2. **Left PENDING:** coverage repairs only.

## ALT-SYNC-20261027-055 — "Umby" recorded as established
**Status:** PARTIAL; no story advancement. Cause of repeated "new/unconfirmed" treatment: the nickname was absent from every startup-loaded rule/state file and appeared only in scattered Relationship Map/Glossary/Retcons lines worded as "allowed restricted Phill" (the 22 Oct re-affirmation), plus an 11 Oct chunk caveat about negotiation. Added an authoritative "Established address terms" section to `07a` with the full history (11 Oct proposal; 16 Oct acceptance; 22 Oct re-affirmation; ongoing use) and scope, a line in `00_CURRENT_STATE.md`, and reworded the misleading entries. **Left PENDING:** coverage repairs only.

## ALT-INDEX-20261029-013 — Last night, marks, Sable, re-block
**Status:** MERGED via `ALT-SYNC-20261029-056` (bounded promotion).
**Source:** `TX-ASC-20261029-001` (callback chunk 102).

## ALT-INDEX-20261029-014 — Thread test, breakfast, Sable's court
**Status:** MERGED via `ALT-SYNC-20261029-056` (bounded promotion).
**Source:** `TX-ASC-20261029-002` (callback chunk 103).

## ALT-INDEX-20261029-015 — Shared perception, favour, taught class
**Status:** MERGED via `ALT-SYNC-20261029-056` (bounded promotion).
**Source:** `TX-ASC-20261029-003` (callback chunk 104).

## ALT-INDEX-20261029-016 — Hypothetical mission, cabinet, cake, book
**Status:** MERGED via `ALT-SYNC-20261029-056` (bounded promotion).
**Source:** `TX-ASC-20261029-004` (callback chunk 105).

## ALT-INDEX-20261029-017 — Lunch, decision method, identity correction
**Status:** MERGED via `ALT-SYNC-20261029-056` (bounded promotion).
**Source:** `TX-ASC-20261029-005` (callback chunk 106).

## ALT-SYNC-20261029-056 — 29 Oct "Branch · Pathweave refresh" export indexed and promoted
**Status:** PARTIAL; no story advancement or checkpoint. Imported `TX-ASC-20261029-001`–`-005` (607 msgs), indexed them (chunks 102–106, `ALT-INDEX-20261029-013`…`017`) and promoted them to the Character Bible, stat sheet, Relationship Map, Timeline, Open Threads, Retcons, Open Questions, glossary, character mirrors (Phill, Umbra, Jake Thayne, Caleb; new Sable, Keth Varun, Lysa and Daren), covers, skill sheets, `07b`, the Court folder, the Academy reference and `00_CURRENT_STATE.md` (provisional endpoint: lunch in the dining hall). Owner ruling recorded: Umbra cannot manipulate memories (stale lines marked). **Left PENDING:** coverage repairs only.

## ALT-INDEX-20261029-018 — Vex Inc, Vex-chat invites, start of Response to Compromise
**Status:** MERGED via `ALT-SYNC-20261029-057` (bounded promotion).
**Source:** `TX-ASC-20261029-006` (callback chunk 107).

## ALT-SYNC-20261029-057 — Owner corrections and the sixth 29 Oct package
**Status:** PARTIAL; no story advancement or checkpoint. Imported `TX-ASC-20261029-006` (14 msgs, chunk 107, `ALT-INDEX-20261029-018`) and promoted it. Applied owner corrections: Umbra cannot manipulate memories but restores them via the emergency-restoration routes (so the 27 Oct release by Umbra stands; the earlier "Corrected" markers reworded); Lysa's attraction to Jake is canon again; the Reasoning Under Uncertainty instructor is **Keth Varun**, not the assistant's "Professor Aldren Vale" (renamed throughout, sheet renamed `Keth_Varun_Character_Sheet.md`); Charlie and Eli's knowledge of the job confirmed. **Left PENDING:** coverage repairs only.
