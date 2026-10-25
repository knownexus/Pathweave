# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note:** exact prior active-ledger content through `ALT-SYNC-20261022-033` is preserved at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_SYNC033.md` (same blob). Earlier archives remain in place. This active ledger carries only the metadata, still-open coverage repairs, PARTIAL sync records and the latest checkpoint/sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261022-030`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261025-039` (`PARTIAL — all discovery entries reviewed; only the Shadowed Assembly upgrade (ALT-INDEX-20261025-023) and coverage repairs remain PENDING`)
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

## ALT-SYNC-20261021-028 — Academy currentization and bounded discovery promotion
**Status:** `PARTIAL` (bounded run under `00b` §12).

### Capture / checkpoint
- Verified exact live-tail capture `CAP-ASC-20261021-000032` before the canon transaction.
- Registered `GAP-ASC-20261021-001` / `ALT-COVERAGE-REPAIR-20261021-015` rather than reconstructing the compacted CAP30→CAP31 text.
- Rewrote `00_CURRENT_STATE.md` to the exact current Academy endpoint without advancing the story.
- Added `ALT-CP-20261021-026` as the current checkpoint.

### Authority promotion
- Currentized `reference/Court_of_Shadows_Undercover_Recruit_Exercise.md` from PLANNED to ACTIVE with the live cover identities/disguises, active restricted-Jake knowledge model, completed pre-entry disclosure, current-consent/restoration safeguards, baseline completion, room assignments, issued schedule structure and first-day Academy continuity.
- Promoted `ALT-INDEX-20261020-002` **F001 and F002** and marked those discovery items MERGED.
- Partially represented `ALT-INDEX-20261021-004` in the exercise reference, but left it pending for Timeline/knowledge-line reconciliation.

### Intentionally left PENDING
- `ALT-CP-20261018-023` GAP-bound items.
- All unresolved coverage repairs, including the new CAP30→CAP31 gap.
- `ALT-INDEX-20261020-002` F003–F007.
- Replay-commentary discovery entry sharing the `ALT-INDEX-20261020-002` identifier.
- Circle/fox/Caleb/Umbra-baseline discovery entry sharing the `ALT-INDEX-20261020-003` identifier.
- `ALT-INDEX-20261021-004` remaining Timeline/knowledge reconciliation.
- CP026's remaining Timeline/mirror/family-timetable reconciliation.

`ALT-SYNC-20261018-020` remains the last complete safe-canon sync. No unresolved/source-incomplete item is marked MERGED.


## ALT-SYNC-20261021-029 — bounded Academy currentization
**Status:** PARTIAL — new endpoint checkpointed; no older pending authority entry marked MERGED.
**Capture:** CAP-ASC-20261021-000035 (partial).
**Remaining:** ALT-CP-20261021-027 and older PENDING/PARTIAL entries, ALT-CP-20261021-029 authority targets, GAP-ASC-20261021-001 and transcript-index backlog.

## ALT-SYNC-20261022-030 — 20 October index discoveries
**Status:** `PARTIAL` (bounded run under `00b` §12 / `00h` §3; no story advancement).
**Merged:** `ALT-INDEX-20261020-002` F003–F007; replay-commentary `ALT-INDEX-20261020-002`; circle/fox/Caleb/Umbra-baseline `ALT-INDEX-20261020-003`.
**Targets changed:** `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md`; mirrors for Phill, Artemis, Mira, Umbra and Caleb; `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0185` Mira's circle challenge, `FIGHT-ASC-0186` Umbra's baseline); new `GAP-ASC-20261022-001` / `ALT-COVERAGE-REPAIR-20261022-016`.
**Left PENDING:** `ALT-CP-20261018-023` GAP-bound items; all coverage repairs; `ALT-INDEX-20261021-004`; CP026 remainder; `ALT-INDEX-20261021-005`–`007`; `ALT-CP-20261021-027`; `ALT-CP-20261021-029`; `ALT-INDEX-20261022-008`.

## ALT-CP-20261022-030 — Academy first instruction day (from the canonical transcript)
**Status:** `MERGED` via `ALT-SYNC-20261022-033`. **Source:** `TX-ASC-20261022-001` msgs 0001–1004 (owner-designated canonical export; some assistant replies absent). **Endpoint:** about 15:40, ground-floor corridor of the residence; Jake (Phill), Vi (Umbra), Charlie (Jake Thayne) and Eli (Caleb) heading to the Academy entrance to meet Tessa; duck silent in Charlie's bag. **Key changes:** restricted Phill learned his identity and the exercise, chose to continue under cover with combat memories sealed, relearned connection-movement, recovered his black storage ring, activated Thread Phill; kitchen access recommended (supervised); two revenge coalitions (Mira + Novi, Art + Artemis). **Targets:** current state, Character Bible, Relationship Map, Timeline, Open Threads, mechanics reference, glossary, exercise reference §14, new cover records.

## ALT-SYNC-20261022-033 — Academy first instruction day and cover records
**Status:** `COMPLETE FOR KNOWN SAFE CANON`. Indexed `TX-ASC-20261022-001` (chunks 057–061; no on-page fights) and promoted all 271 facts drawn from it, each quote-checked against the source: real-person facts to their canon targets, cover-only facts to the new per-cover records in `character_sheets/covers/` (74 cover-only, 52 on both). Superseded the exercise reference's knowledge guard (§1 note, new §14). **Owner ruling (2026-10-22), always true:** Phill's cognitive threads are independently thinking minds of his, one data stream each; ~16 for ordinary functioning, over 1,000 makes his thinking extremely fast (trained); not a skill, ability or magic but an inherent bloodline trait; a thread attached to a construct or spell gives single-process bidirectional information and instruction. Recorded in `07b_Mechanics_Reference.md`, `02_Phill_Stat_Sheet.md` and the Jake cover record. Still open, by design: coverage-repair gaps; `TX-ASC-20261022-001`'s absent assistant replies are not reconstructed.



## ALT-INDEX-20261023-001 — Academy training invitation and Umbra's personal freedom discussion
**Status:** MERGED via `ALT-SYNC-20261025-034` (bounded source-verified promotion; no new mechanics or policy).
**Evidence:** `TX-ASC-20261022-002` shard-001 msgs 0001–0009 (CAP-ASC-20261022-000037), and `TX-ASC-20261023-001` shard-001 msgs 0001–0013 (CAP-ASC-20261023-000038).
**Observations:** In Academy dining-hall dialogue, Tessa proposes beginner movement/awareness exercises and eventual light sparring with the undercover trainee, mutually agreeing on serious but safe practice and suggesting a beginner practice room after the next training session. The scene uses 'Jake' as the trainee alias; don't conflate this with Jake Thayne/Charlie. In a later private room scene, Umbra speaks at length to Phill about the Court's institutional pressures, how authority discourages candid disagreement, her desire for more unclaimed personal time and independently chosen interests. Phill offers listening without unsolicited solutions. Umbra explicitly values retaining agency and personal interests beyond Phill and Court responsibilities. Her thoughts are personal reflections, not formal policy changes or settled plans.
**Target hints:** Character Bible (Umbra portrayal), Relationship Map (only already-supported nuance), Academy open threads/timeline (tentative Tessa practice invitation), after checking stronger authority and later developments. Do not infer a completed spar, new Academy policy, or permanent Umbra decision. No on-page combat in either package; no proven GAP repair.


## ALT-INDEX-20261023-002 — Academy grounds / old courtyard exploration (partial transcript)
**Status:** MERGED via `ALT-SYNC-20261025-035` (bounded source-verified promotion; OOC portrayal notes and unverified claims not promoted).
**Source:** `TX-ASC-20261023-002`, shard-001 msgs 0001–0060, imported Academy Grounds Exploration exact export (2026-10-23).
**Evidence:** After the Academy first-day checkpoint, Phill under his Jake cover, Umbra under Vi, Jake Thayne under Charlie and Caleb under Eli meet Tessa and visit an older observation terrace and disused practice courtyard. Tessa describes the Academy academic-wing library (second floor) and possible archives. Phill and Vi playfully race up the stairs, with Phill using a teleport-like movement ability; he later offers Tessa a mundane cover explanation. Phill inspects worn courtyard grooves as possible old magical/formation work and expresses an evidence-preserving, non-destructive investigation approach. He discusses confidentiality with Vi, but any claim about a separate pre-existing Phill/Vi agreement must be checked against authoritative relationship canon rather than taken as new fact. In this range the user explicitly flags an erroneous Vi/Phill relationship portrayal, asks for cross-relationship safeguards, and the assistant reports a rules update; that OOC exchange is not an in-world event and any purported rule changes must be verified separately. Tessa's exact level and the old courtyard's purpose are not established in this indexed range.
**Target hints:** Academy timeline/open threads, old-courtyard investigation and Tessa acquaintance; cover knowledge boundaries. No on-page fight and no proven GAP closure in this range. Resume at msg 0061.


## ALT-INDEX-20261023-003 — Academy courtyard experiment and lunch transition
**Status:** MERGED via `ALT-SYNC-20261025-035` (bounded source-verified promotion; OOC portrayal notes and unverified claims not promoted).
**Evidence:** Phill (undercover as Jake) maps and preserves the worn courtyard grooves with his existing DOUG scanning construct, uses [shadow assembly] to create non-destructive experimental replicas, routes mana threads through variants, and tests pulse/wave/continuous charge and 2D/3D arrangements. The transcript gives suggestive responses, but no confirmed function or resolved mystery; no new permanent skill or equipment gain is established. Phill leaves the original markings undisturbed and retains designs for later reference. The group heads to the dining hall with Tessa. Phill discusses his multiple partners, 17-year-old daughter Novi, and his preference to let Novi choose her own direction with emotional/financial support. Tessa hears about his blessing and Charlie's blessing, but Charlie expressly declines details; preserve that boundary. This is knowledge conveyed to Tessa in the undercover scene, not blanket public knowledge or a new family relationship. **Targets:** Academy old-courtyard investigation/open threads, timeline and Tessa's character-knowledge boundary; validate against higher-authority canon before promotion. **No on-page fight; no proven GAP repair.** Next index msg 0101.


## ALT-INDEX-20261023-004 — Academy dining hall, blessings and Tessa (partial continuation)
**Status:** MERGED via `ALT-SYNC-20261025-035` (bounded source-verified promotion; OOC portrayal notes and unverified claims not promoted).
**Source:** `TX-ASC-20261023-002`, shard-002 msgs 0101–0144.
**Observations:** At the dining hall, Phill under Jake cover explains to Tessa that divine blessings differ according to the patron and their agreement, and that his own patron relationship preserves his right to disagree and choose his path; these are his expressed views, not universal mechanics changes. Tessa says she has no blessing. Phill and Vi playfully exchange food and aircraft jokes; maintain distinct underlying Phill/Umbra identities. Tessa, age 17, explains choosing Court training for preparation, awareness and survival; Phill affirms the Court's commitment to protecting its people while correcting any over-simple assumptions about other factions. Phill describes being invited on this Academy visit by the three companions while making a sandwich and consulting his girlfriends and Novi, and mentions visitor-pass guidelines, subject to undercover knowledge boundaries and later correction. Tessa is told to ask the registrar for definitive visiting rules. No on-page fight; no proven GAP closure.
**Target hints:** Tessa's acquaintance and expressed motives; Academy visitor-pass query; cover knowledge boundaries; possible continuity scrutiny for claims about blessings. Resume at msg 0145.


## ALT-INDEX-20261023-005 — Academy training invitation and library investigation (package completion)
**Status:** MERGED via `ALT-SYNC-20261025-035` (bounded source-verified promotion; OOC portrayal notes and unverified claims not promoted).
**Source:** `TX-ASC-20261023-002` shard-002 msgs 0145–0176. The 0147–0153 dining-hall training exchange overlaps independently captured `TX-ASC-20261022-002`; do not double-count the invitation as two events.
**Observations:** Tessa and Phill discuss possible Academy specializations; Phill is interested in security/vulnerability testing, combat/assassination fundamentals, and shadow manipulation. Tessa offers to practice beginner movement, awareness and eventual safe sparring with Phill, suggesting a beginner room after the next session; this is a prospective arrangement, not a completed fight. After lunch the group goes to the Academy library to investigate markings by the old eastern tower/courtyard. The librarian assists with archival references; Phill uses DOUG to project and isolate the scanned markings, comparing illustrated diagrams for design-language similarities rather than insisting on an exact match. Eli and Tessa assist; partial similarities are noted, but no conclusive identification is established in this range. User OOC notes that characters need not continually seek Phill's permission; this is a portrayal correction, not dialogue or an in-world agreement. Source ends with a `((continue))` and empty assistant block: no additional scene events may be inferred. No on-page fight and no proven GAP repair.
**Target hints:** Academy library/old-courtyard open thread, Tessa practice invitation (deduplicate against `ALT-INDEX-20261023-001`), portrayal agency guidance, and cover knowledge boundaries. Verify against higher-authority canon before promotion.


## ALT-INDEX-20261024-001 — Academy library formation reconstruction and Court founding archives
**Status:** MERGED via `ALT-SYNC-20261025-036` (bounded source-verified promotion; OOC notes, jokes and unverified items not promoted).
**Source:** `TX-ASC-20261023-003` shard-001 msgs 0001–0060 (Academy Grounds Exploration upload part 02/05).
**Observations:** Phill uses parallel cognitive threads to scan multiple library volumes, collect diagrams and notes, and reconstruct principles from historical formation examples. Library plans and registers inform the old tower/courtyard investigation; the source discusses possible integrated architectural formation designs but does not justify treating a conjecture as a verified canonical mechanism. User OOC notes that Phill was being sidelined despite leading the research; this is a portrayal correction, not a scene event. Phill draws a functioning paper-based levitation formation and powers it with mana, suspending a small book; as power fades, support weakens progressively and the book descends safely. Phill explicitly says the source books contain no complete sigil and he derived the principles; this is an on-page demonstration, not evidence of a new named system skill. Phill asks about the Court's founding, the Central Archive, personal writings by Umbra and historical accounts of the founder. The librarian discusses why divergent historical interpretations can be preserved even when Umbra herself can comment. Phill asks Vi what she would ask Umbra, including whether she regrets aspects of the Court and what she might personally want; Vi's response is thoughtful and reserved. Treat librarian claims as in-story testimony, not automatically established archive policy, and maintain undercover knowledge boundaries. No on-page fight or proven GAP closure.
**Target hints:** Academy library/courtyard open thread; Phill's formation-learning event (subject to stat/mechanics authority); Umbra's private reflections/relationship nuance and Court founding archival interest; portrayal guidance. Resume at msg 0061.


## ALT-INDEX-20261024-002 — Academy library exit and Umbra's quiet personal time (package completion)
**Status:** MERGED via `ALT-SYNC-20261025-036` (bounded source-verified promotion; OOC notes, jokes and unverified items not promoted).
**Source:** `TX-ASC-20261023-003` shard-001 msgs 0061–0098 (Academy Grounds Exploration export part 02/05).
**Observations:** The group concludes its Academy library visit and plans a break; Charlie discovers his duck plush in his bag and jokes with Phill. Phill and Umbra (undercover Jake and Vi) choose to spend time in her room. Phill asks about her reaction to the hypothetical question concerning Umbra's regrets and desires. Umbra speaks about the strain of institutional authority and wanting more self-directed time; Phill offers to listen without solutions. The private conversation and its `[[refresh]]`/`/transcript` controls overlap the separately captured `TX-ASC-20261023-001` (`CAP-ASC-20261023-000038`); do not count as an independent second conversation. Subsequent messages show Phill and Umbra quietly sitting together, the shadow-fox plush nuzzling her, and Phill expressing pride that she recognised a need of her own; no further answer to his last statement is preserved (final assistant block empty). This is personal reflection and present behaviour, not a new Court policy or permanent formal decision. No on-page fight or proven GAP closure.
**Target hints:** Umbra portrayal and relationship nuances subject to Character Bible/Relationship Map, Academy library timeline, continuity deduplication and current-state checks. OOC control commands remain OOC.


## ALT-INDEX-20261024-003 — Umbra and Phill discuss reputation, disagreement and hypothetical counsel
**Status:** MERGED via `ALT-SYNC-20261025-036` (bounded source-verified promotion; OOC notes, jokes and unverified items not promoted).
**Source:** `TX-ASC-20261023-004` shard-001 msgs 0001–0044 (Academy Grounds Exploration export part 03/05).
**Observations:** In Umbra's private room, Phill affectionately teases her about being cute and jokes about the shadow-fox plush attending official audiences. Phill asks whether Umbra would ever want him beside her in a formal Court setting; the ensuing discussion addresses his potential public presence, reputation, and their differing identities/roles. Phill describes a hoped-for future divine reputation emphasising observation, intelligence, patience, freedom of choice, unpredictability and willingness to hear criticism. Umbra and Phill discuss the importance of disagreement and admitting mistakes. They play-act a Court audience in which Phill challenges an imagined policy and then roleplay an economic/licensing dispute; Phill proposes a temporary licensing compromise and explicitly values protecting the legitimacy of the adviser's objections rather than elevating himself by diminishing them. **The mock audience, licensing proposal and fictional budgetary negotiations are playful hypotheticals, not actual Court proceedings or enacted policy.** Do not infer that a formal adviser appointment is completed in this indexed range; later messages must be reviewed. No on-page fight or proven GAP closure.
**Target hints:** Umbra/Phill relationship and leadership-values portrayal, possible advisor open thread only after later evidence is checked; no new political mechanics or institutional policy from hypotheticals. Resume at msg 0045.


## ALT-INDEX-20261024-004 — Umbra offers Phill a personal Shadow Adviser title
**Status:** MERGED via `ALT-SYNC-20261025-036` (bounded source-verified promotion; OOC notes, jokes and unverified items not promoted).
**Source:** `TX-ASC-20261023-004` shard-001 msgs 0045–0099.
**Observations:** In a private conversation, Umbra and Phill move from mock courtly banter to a substantive advisory arrangement. They jokingly negotiate a public kiss per useful contribution, subject to mutual consent and the freedom to disagree; Phill and Umbra shake hands on the playful terms. Umbra proposes an independent personal adviser rather than a Court hierarchy role. At msg 0083 she explicitly offers formal recognition as her **Shadow Adviser**, a personal appointment independent of Court administration: Phill may give counsel and attend proceedings by invitation, but cannot issue orders in her name. She says a distinct personal advisory seal can be commissioned, and the appointment must be made known to appropriate officials before official use. Phill sketches a smug Vex alongside the Court crest as a prospective seal, not a completed authorised seal. The 'Department of Affection' and 'Department of Stoic Acceptance', Carl, unpaid Academy interns and related titles are playful inventions, **not established Court offices, staff, labour policies or appointments**. Umbra and Phill discuss avoiding apparent executive authority, redirecting staff to proper decision makers, transparent accreditation, conflict-of-interest concerns, and distinguishing Phill's partner role from his independent counsel. Phill explicitly takes the offer seriously. **Status nuance:** the private offer/agreement is on-page; the public announcement, seal commissioning and official activation are not shown in this range. Later messages may clarify. No fight or proven GAP repair.
**Target hints:** Phill personal-adviser open thread, Umbra/Phill relationship and institutional boundaries, eventual announcement/seal pending later verification; do not promote fictional departments. Resume at msg 0100.


## ALT-INDEX-20261024-005 — Shadow Adviser boundaries, private quarters and personal wager (package completion)
**Status:** MERGED via `ALT-SYNC-20261025-036` (bounded source-verified promotion; OOC notes, jokes and unverified items not promoted).
**Source:** `TX-ASC-20261023-004` shard-002 msgs 0100–0167 (Academy Grounds Exploration export part 03/05).
**Observations:** Phill proposes a tricorn 'hat of office' as a private signal when speaking professionally rather than as Umbra's partner; they agree a private marker is useful, not a public Court insignia. They explicitly commit to separating difficult professional disagreement from their personal relationship. Phill hypothetically raises recommending Umbra step down if evidence ever warranted it, promises to raise emerging concerns early, and expressly says he currently has no concerns about her leadership; **no actual resignation proposal or leadership crisis occurs**. They discuss adviser access to restricted materials on a case-specific need-to-know basis and independent assessment, with Phill's memory compartmentalisation offered as an advantage. They agree Court participation should be by invitation, with Phill free to accept/decline; Vex-chat and teleportation can help logistics. Phill and Umbra discuss maintaining Academy disguises while attending to Court duties. An OOC correction clarifies Umbra remembers prior shared visits, even though Phill's current memory is restricted; another OOC prompt requests source re-grounding. Phill teleports them from the Academy to Umbra's private accommodation and they tour work and private rooms. They joke about a tricorn stand/bust, 'Carl', Caleb and Jake, and make a playful wager involving getting Jake to suggest his own bust, Umbra wearing the hat to class or Phill wearing an outfit of her choice. The wager is an interpersonal agreement, **not a Court appointment or office**. Phill privately Vex-messages Jake about commissioning a friend's bust; respect the private chat's visibility. Final message 0167 is Phill speaking and sending follow-up messages, with no assistant reply shown. No on-page fight or proven GAP closure.
**Target hints:** Phill's personal Shadow Adviser terms and limits; Umbra/Phill character and relationship knowledge boundaries; prior visit continuity; private Vex-chat visibility and wager; validate against higher-authority canon before promotion.


## ALT-INDEX-20261024-006 — Umbra private quarters: wager, affection and remembered combat claims
**Status:** MERGED via `ALT-SYNC-20261025-037` (bounded source-verified promotion; OOC portrayal notes, jokes and unverified combat claims not promoted).
**Source:** `TX-ASC-20261023-005` shard-001 msgs 0001–0060 (Academy Grounds Exploration export part 04/05).
**Observations:** In Umbra's private accommodation, Phill exchanges private Vex messages with Jake about a tricorn hat and a proposed bust of Caleb; Jake responds and expresses interest in the idea, leading Phill and Umbra to discuss the playful wager from the preceding package. Do not infer Jake definitively volunteered for a bust without reviewing the exact wording; the wager's outcome is contested in dialogue. Phill and Umbra exchange affection; user OOC flags that Umbra should recognise the established nickname 'Umby'. They jokingly call their combined hypothetical power 'Phibra' and tease about Court work while cuddling; no actual multiversal conquest or financial report occurs. Phill offers to accommodate Umbra reading work documents during shared time and asks to see her Shadow Realm. Umbra makes claims about Phill's blocked combat memories, earlier spars against her and Artemis, shadow armour and combat techniques. **Treat these as dialogue claims requiring verification against the fight index, stat sheets and chapters before canon promotion; user OOC specifically requests reviewing the fight history and warns Phill has beaten more than Umbra.** Phill expresses surprise about early B-grade and blessings; do not overwrite explicit stat sheet mechanics based on conversation alone. No new on-page fight in this range.
**Target hints:** Umbra/Phill portrayal, 'Umby' nickname, private Vex visibility, wager, future Shadow Realm visit, historic fight claims only after source re-grounding. Resume at msg 0061.


## ALT-INDEX-20261024-007 — First Shadow Realm visit and Umbra's private garden
**Status:** MERGED via `ALT-SYNC-20261025-037` (bounded source-verified promotion; OOC portrayal notes, jokes and unverified combat claims not promoted).
**Source:** `TX-ASC-20261023-005` shard-001 msgs 0061–0099.
**Observations:** Phill and Umbra continue discussing remembered combat history, shadow armour, grades and blessings; the user explicitly requests verifying fights and mechanics, so dialogue claims are not independent proof of specific victories, skill names or current stats. Umbra opens passage to her Shadow Realm and brings Phill inside. Phill admires its living quality and gently interacts with a small curious shadow wisp, which follows and curls around his finger/wrist. Umbra describes access as governed by her and identifies places unsuitable for guests, including experiments and personal spaces; her descriptions are character testimony, not a blanket system rule. Phill promises to respect areas she wishes private, including not pressing for explanations. Umbra voluntarily invites him to a more personal, quiet garden with a pond and reading space, which he appreciates as peaceful rather than grand. Phill suggests a small statue depicting Umbra reading as a person rather than a sovereign; he explains it as recognition of her own desires and identity. Umbra begins responding at msg 0099. **No statue has been created or installed** in this indexed range. No fight or proven GAP closure.
**Target hints:** Umbra's personal spaces, agency and privacy; Phill/Umbra relationship; shadow-wisp encounter; review actual mechanics and combat sources before promoting claims. Resume at msg 0100.


## ALT-INDEX-20261025-001 — Shadow garden statuettes, continuity correction and first owl transformation
**Status:** MERGED via `ALT-SYNC-20261025-037` (bounded source-verified promotion; OOC portrayal notes, jokes and unverified combat claims not promoted).
**Source:** `TX-ASC-20261023-005` shard-002 msgs 0100–0148 (Academy Grounds Exploration export part 04/05).
**Observations:** Phill creates two shadow statuettes in Umbra's private garden: one of Umbra reading contentedly in his arms, another of a happy group gathering at the inn with Novi, Artemis, Jake and partners. Umbra accepts both as gifts and chooses to keep them in the garden; the exchange emphasizes her independent private space and both characters' enjoyment of companionship. OOC corrections identify serious portrayal drift: Umbra was made to forget Phill's established fox preference and then assigned that preference herself without grounded evidence, despite a recent refresh. The assistant retracts the unsupported fox answer and discusses a targeted fact-specific pre-dialogue continuity gate; do not treat the erroneous dialogue as character canon. On renewed questioning, Umbra chooses an owl; Phill supplies a Vex transformation collar and explains that skills and affinities persist in animal form. Umbra voluntarily transforms into a charcoal/silver barn owl, learns owl flight, and Phill transforms into his familiar fox form (Vex). They play affectionately and exchange private Vex messages; the owl form is nicknamed Owlbra. No fight, combat test, or proven GAP closure in this indexed range. Subsequent meeting and wildlife proposals remain beyond this indexed boundary.
**Target hints:** Umbra and Phill character/relationship portrayal; garden gifts; transformation collar capabilities and consent; owl form and nickname; targeted continuity-check procedure. Confirm exact mechanics and any later retcons before promotion.


## ALT-INDEX-20261025-002 — Owlbra's Court-meeting joke and continued Realm tour
**Status:** MERGED via `ALT-SYNC-20261025-037` (bounded source-verified promotion; OOC portrayal notes, jokes and unverified combat claims not promoted).
**Source:** `TX-ASC-20261023-005` shard-002 msgs 0149–0172.
**Observations:** Phill and Umbra, in fox and owl forms, joke over private Vex-chat about Owlbra avoiding mundane Court meetings, substituting an ordinary owl, and potentially outfitting wildlife with transformation collars. These are playful hypotheticals, not actual Court policy, appointments, devices built, or implemented plans. Umbra retains her own judgement, explicitly values consent and competent administration, and says Caleb must freely choose whether to join any future animal-form meeting. Phill proposes a voice-capable collar and an eventual meeting involving Vex, Owlbra and Caleb, but no such device or meeting is created here. They return to human/elf forms to continue Umbra's private Shadow Realm tour; Umbra indicates interest in later being pampered as Owlbra, while choosing to finish the walk first. The final assistant message 0172 is empty in this export. No fight, combat test, or proven GAP closure.
**Target hints:** Umbra agency and Court responsibilities, private Vex-chat visibility, temporary animal transformations, proposed future collar and meeting, Shadow Realm visit. Distinguish plans and jokes from completed events.


## ALT-INDEX-20261025-003 — Shadow Realm resonance
**Status:** MERGED via `ALT-SYNC-20261025-038` (bounded source-verified promotion; no new skill or permanent mechanic adopted).
**Source:** TX-ASC-20261023-006 shard-001 messages 0001–0045.
**Observations:** Umbra shows Phill her private garden pool. Phill meditates and aligns his shadow affinity and cognitive threads with the Realm's resonance; shadows form a seamless covering and his perception changes. He shares the harmony with Umbra, and they dance together. Do not infer a new skill or permanent mechanical change. No fight or GAP closure.
**Target hints:** Phill mechanics; Umbra's Realm; relationship continuity.


## ALT-INDEX-20261025-004 — Shadow form, privacy and relationship discussion
**Status:** MERGED via `ALT-SYNC-20261025-038` (bounded source-verified promotion; no new skill or permanent mechanic adopted).
**Source:** TX-ASC-20261023-006 shard-001 msgs 0046–0084.
**Observations:** Phill and Umbra discuss whether their private shared resonance experience could demonstrate compatibility when their relationship becomes public, including likely scrutiny of Phill's C-grade status. They continue dancing and joking about their shadow-covered appearances. Phill hopes to reproduce his temporary living-shadow appearance outside the Realm for his advisory role; this is an aspiration, not a demonstrated capability. The shadows also cover Umbra closely and respond to her direction, leading to consensual private experimentation with the appearance and tactile properties of the covering. The pair explicitly negotiate comfort and permission for further touch. Preserve Umbra's agency and privacy. No System skill upgrade, combat encounter, or proven GAP closure.
**Target hints:** Phill/Umbra relationship and boundaries, Shadow Realm resonance, advisor role, mechanical limitations of temporary shadow covering. Do not treat speculation as demonstrated permanent powers.


## ALT-INDEX-20261025-005 — Shadow resonance persists beyond the Realm
**Status:** MERGED via `ALT-SYNC-20261025-038` (bounded source-verified promotion; no new skill or permanent mechanic adopted).
**Source:** TX-ASC-20261023-006 shard-001 msgs 0085–0099 and shard-002 msgs 0100–0113.
**Observations:** Phill and Umbra privately explore the living-shadow second-skin effect with explicitly negotiated consent. Their shared affection and comfort are expressed, and they prepare to leave Umbra's private garden. Phill restores his clothes via storage ring. They leave the Shadow Realm for Umbra's room; Phill's living-shadow covering and altered voice persist at first outside the Realm, although his perception of connections diminishes. Umbra's covering flows back to Phill on contact. They extinguish the room lights to compare resonance and voice effects, and Phill reports richer connections in darkness, still less than inside the Realm. These are observed experiments, not evidence of a new named skill, permanent upgrade or unrestricted capability. No fight or proven GAP closure.
**Target hints:** Shadow resonance and environmental dependence, Phill's cognitive-thread mechanics, Umbra's personal agency, consensual intimacy. Recheck higher-authority stat/rule canon before promotion.


## ALT-INDEX-20261025-006 — Shadow resonance tests and proposed Court disclosure
**Status:** MERGED via `ALT-SYNC-20261025-038` (bounded source-verified promotion; no new skill or permanent mechanic adopted).
**Source:** TX-ASC-20261023-006 shard-002 msgs 0114–0146.
**Observations:** Outside the Shadow Realm, Phill quiets the resonance, then uses cognitive threads to reawaken the shadow covering under ordinary lighting and experiments with channeling shadow affinity through speech. These are demonstrated temporary effects, not a named skill upgrade. Phill and Umbra discuss making their relationship public through a planned senior-Court briefing, and potential conflict-of-interest boundaries. Phill considers temporarily restoring his separated memories so he can participate as himself. He activates the contingency Thread Phill, who discusses established restoration routes; user OOC explicitly corrects that Thread Phill retains all memories until separation and flags assistant uncertainty incorrectly assigned to Phill. Umbra proposes arranging the officials' meeting in several days; this is planning, not a completed announcement, restoration or meeting. The final message explicitly identifies Vex Inc affiliations and clarifies that partnership does not automatically confer Court membership. No fight or proven GAP closure.
**Target hints:** Phill's resonance mechanics, memory separation and Thread Phill knowledge, Court disclosure and conflicts of interest, character knowledge boundaries. Validate against stat sheets, retcons and later session before promotion.


## ALT-INDEX-20261025-007 — Jake's hypothetical best-man request and Owlbra plan
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261023-007 shard-001_messages-0001-0028.md, live capture CAP-ASC-20261023-000039.
**Observations:** Phill privately messages Jake over Vex-chat with a deliberately hypothetical request that Jake serve as best man; Jake repeatedly says yes while suspecting hidden context. Umbra establishes a boundary against exploiting Jake's affection or allowing genuine distress; Phill agrees. Umbra and Thread Phill discuss a future senior-officials briefing about Phill and Umbra's relationship, independence from Court membership, Vex Inc separation, advisor-role clarity, and optional temporary memory restoration before the meeting. These remain plans, not completed announcements or memory restoration. Thread Phill is released from projection. Phill and Umbra plan to surprise Caleb with Umbra in owl form on Phill's shoulder, choosing Phill's normal appearance; the visit and transformation have not yet occurred in this capture. Phill catches Umbra with an owl/who pun. No fight or GAP closure.
**Target hints:** Jake relationship and private Vex-chat, Umbra's agency and Court boundaries, Thread Phill and memory safeguard, proposed public disclosure, Owlbra plan. Distinguish hypothetical wedding and best-man request from engagement.


## ALT-INDEX-20261025-008 — Shadow-blade dummy test and Owlbra dinner queue
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-001 shard-001_messages-0001-0064.md (CAP-ASC-20261024-000040).
**Observations:** Phill demonstrates his newly acquired shadow covering and affinity-infused voice to Jake and Caleb while Umbra is perched on his shoulder in owl form. He shapes the shadow covering into an arm blade, tests passive versus actively channeled stability against a training dummy, penetrates and slices the dummy, and briefly tries rapid blade extension. Umbra calls a halt to indoor experimentation. This is an equipment/construct test on an inert dummy, not a duel or combat with an opponent; no skill upgrade is announced. They proceed to the Academy dining queue, Phill retracts the shadow covering, and presents Umbra publicly as an owl called Owlbra. Tessa and other trainees react without learning the owl's true identity in the visible excerpt. Preserve character knowledge boundaries and Umbra's independent consent and limits.
**Target hints:** Phill shadow resonance and construct mechanics; Jake/Caleb witness knowledge; Umbra owl-form concealment; Academy dining interactions and Tessa knowledge. No proven GAP closure.


## ALT-INDEX-20261025-009 — Owlbra at dinner and Tessa's Block Four residence
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-002 shard-001_messages-0001-0024.md, CAP-ASC-20261024-000041.
**Observations:** At Academy dinner, Umbra remains in owl form, speaking only through the private teamShadow Vex group with Phill, Jake, Caleb and Umbra. Tessa sees an expressive owl and is not informed of Umbra's identity or Vex messages. User explicitly authorizes establishing Tessa's residence, and Tessa states Block Four, second floor. Phill proposes a casual group gathering with cards or pool; Tessa offers to check visitor and gathering rules and shared Academy space. These are plans, not a booked gathering. Charlie participates in the conversation and likes pool. Umbra privately jokes about her pampering and possible participation in classes. Preserve Vex group visibility and no spoken owl dialogue.
**Target hints:** Tessa residence and knowledge boundaries, Academy social plans, teamShadow membership and private messaging, Umbra's owl portrayal. No fight or GAP closure.


## ALT-INDEX-20261025-010 — Academy dinner banter and Tessa's upcoming lesson
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-003 shard-001_messages-0001-0024.md (CAP-ASC-20261024-000042).
**Observations:** At Academy dinner, Phill, Tessa and Charlie (Jake Thayne's Academy alias) banter about dramatic behaviour, snacks for a possible group hangout, and Owlbra's supposed opinions. Umbra remains in owl form, making ordinary hoots and communicating intelligible remarks privately through Vex-chat. Tessa comments on the owl's apparent intelligence and appreciation of praise, without learning Umbra's identity. Tessa refers to a teaching session planned for the next day and teases Phill about believing she intends to harm him; the lesson does not occur in this capture. No new character identity, relationship shift, fight, or GAP closure.
**Target hints:** Charlie/Jake alias continuity; Tessa's lesson and character portrayal; Umbra owl-form Vex-chat privacy; Academy hangout remains prospective.


## ALT-INDEX-20261025-011 — Tessa's invitation, clarification and Block Four pool night
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-004 shard-001_messages-0001-0100.md.
**Observations:** Tessa invites Phill for a one-on-one walk and frames it as a date. Phill initially misses the romantic implication; privately discusses it with Umbra and Jake/Caleb through Vex-chat. Phill subsequently clarifies respectfully to Tessa that he intended a platonic walk, values their friendship, and does not want to lead her on. Tessa accepts the clarification. They inspect Block Four second-floor common room for a group gathering and confirm its availability, then Jake (alias Charlie) and Caleb (alias Eli) join for pool. User supplies a historical callback to playing pool with Jake and Villy in Artemis's realm, but Umbra had not met Phill then and must not be given knowledge of that history. A [[refresh]] occurs in the source. An assistant alias error calling Phill by his real name in front of Tessa is explicitly corrected OOC: Eli should use Phill's Academy alias Jake. Preserve all alias and character knowledge boundaries; treat the correction as authoritative, not the mistaken line. No fight or proven GAP closure.
**Target hints:** Tessa boundaries and friendship, Academy Block Four common room, Jake/Charlie and Caleb/Eli aliases, private Vex-chat, Umbra knowledge limits, pool-game callbacks.


## ALT-INDEX-20261025-012 — Owlbra's nap and Block Four pool games
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-004 shard-002_messages-0101-0200.md.
**Observations:** In Block Four's common room, Tessa defeats Charlie (Jake Thayne) at pool after extended friendly teasing; the user explicitly requests that the scene stop stalling before the result. Umbra, still publicly Owlbra, falls asleep in Phill's arms; Phill makes a small bed and blanket with shadow crafting and tucks her in. Phill then plays pool against Eli (Caleb). He deliberately performs below his true ability; user OOC specifies only Jake has seen him play before and can recognize the deliberate restraint. A private Vex-chat chess joke to Jake occurs during the match. No actual combat, skill upgrade or GAP closure. Preserve Owlbra identity concealment and Academy aliases.
**Target hints:** Pool-game result, Phill's intentionally concealed skill, Jake/Charlie knowledge, Caleb/Eli and Tessa ignorance, Umbra owl-form care and shadow crafting.


## ALT-INDEX-20261025-013 — Eli defeats Phill at pool after tactical endgame
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-004 shard-003_messages-0201-0300.md.
**Observations:** Phill and Eli (Caleb) play a tactical pool match with defensive safeties, a foul and two-visit recovery under the rules used in-scene. Phill calls the top-left corner for the eight ball, but it hangs on the pocket lip; Eli subsequently finishes and wins. Phill congratulates Eli and accepts the loss. Tessa previously defeated Charlie (Jake), and the group jokes about comparative rankings and whether Tessa and Eli should play. The user corrects assistant misunderstandings of pool turn order and stalemate rules; preserve those corrections, not the erroneous claims. A private Vex exchange between Phill and Jake revisits older pool games without establishing Umbra's knowledge of them. No combat, System advancement or proven GAP closure.
**Target hints:** Pool game outcome and sportsmanship, Caleb/Eli competitiveness, Jake/Charlie teasing and private messages, pool-rule corrections.


## ALT-INDEX-20261025-014 — Pool tournament concludes and Team Owl farewell
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-004 shard-004_messages-0301-0394.md.
**Observations:** In Block Four's common room, the group jokes about Charlie's (Jake Thayne's) pool losses and awards a shadow-crafted novelty trophy for being 'most better than Charlie.' Tessa and Eli (Caleb) play additional games and split them one win each; no single champion is established. Owlbra (Umbra in concealed owl form) wakes after sleeping in a shadow-crafted bed and is designated temporary custodian of the trophy, which Phill then stores. The group agrees to end the evening; Tessa returns to her room after saying goodnight to Phill under his Academy alias Jake. Phill, Jake/Charlie, Caleb/Eli and Umbra privately discuss how Phill handled Tessa's earlier romantic invitation, maintaining the platonic boundary. User OOC explicitly notes Tessa already knows Vi from an afternoon group meeting; do not erase that acquaintance or infer she knows Vi's secret identity. Owlbra's intelligible remarks remain private Vex-chat, not public owl speech. No fight, skill upgrade or GAP closure.
**Target hints:** Tessa and Vi acquaintance, Academy aliases and privacy, Tessa's platonic relationship with Phill, pool tournament outcome, temporary trophy custody, Umbra's owl-form agency.


## ALT-INDEX-20261025-015 — Dorm return and Owlbra evening
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-005 shard-001_messages-0001-0100.md.
**Observations:** After pool, the group jokes about romantic communication, a hypothetical best-man question and a deliberately impossible Minaga contract. These are hypothetical jokes, not actual events. Umbra elects to remain in owl form when the group reaches the dorm corridor. Tessa privately reflects on her attraction to Phill's Academy persona Jake while respecting his stated platonic boundary; this is not information Phill knows. After a short goodnight Vex exchange, Phill goes to his room with Owlbra. They share affection and discuss an imagined future scenario, not enacted. Preserve aliases, knowledge boundaries, and Umbra's agency. No combat or GAP closure.


## ALT-INDEX-20261025-016 — Umbra and Phill discuss boundaries, past, and future-sight claim
**Status:** REVIEWED via `ALT-SYNC-20261025-039`: private preference/consent content not promoted; precognition claim recorded in Relationship Map only.
**Source:** TX-ASC-20261024-005 shard-002_messages-0101-0199.md.
**Observations:** In private, Phill and Umbra discuss hypothetical adult roleplay preferences, autonomy, boundaries, stop signals and aftercare; they separately complete and exchange preference questionnaires. The exact questionnaire contents must be checked in source before future callbacks and are not independently validated by this discovery note. They discuss extreme fictional scenarios without enacting them. Phill and Umbra discuss the moral complexity of her history, her agency, and a future of candid partnership rather than demanding a sanitized account. They joke about hypothetical Court contract efficiency and Phill not actually working for the Court. Near the end Phill tells Umbra that he can see the future with perfect accuracy given the right question, and says Aeon has tested this; treat this as a character claim requiring mechanical canon verification, not a new confirmed skill. Umbra reacts seriously. No actual combat or skill upgrade.


## ALT-INDEX-20261025-017 — Precognition demonstration and privacy promise
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Source:** TX-ASC-20261024-005 shard-003_messages-0200-0247.md.
**Observations:** Phill demonstrates his claimed exact-answer precognition to Umbra using twelve d20 dice and her next spoken sentence, then asks about a Court contract target's future vulnerability. The scene supplies an eleven-day, four-hour, twenty-seven-minute offset and a thirty-eight-second window; these are transcript-local details, not a newly verified canonical timetable. He gives Umbra a written note; she intends to contact the contract handler. They discuss secrecy, strategic use and offering three candidate answers with one correct. Phill promises not to use precognition to bypass his partners' emotional privacy, arguments, secrets or decisions; Umbra explicitly values this. They discuss possible exam cheating, viewing future causal paths and concerns about restored combat memories. A further die test appears to self-correct to the predicted face despite deliberate intervention; Phill reports Aeon previously tested similar effects with stopped time. Mechanical scope and Aeon history require authoritative verification before canon promotion. No combat, skill upgrade or GAP closure.


## ALT-INDEX-20261025-018 — Phill and Umbra review preferences in private
**Status:** REVIEWED via `ALT-SYNC-20261025-039`: private consent-scoped scene; nothing promoted.
**Source:** TX-ASC-20261025-001 shard-001_messages-0001-0027.md.
**Observations:** Phill and Umbra clarify that a preference questionnaire describes general openness rather than perpetual consent; Umbra separately affirms interest in intimacy at that moment. They privately explore preferences, with Umbra voicing adjustments and retaining her agency. Afterwards they joke about peer review, express affection and tease each other about playful power dynamics. Do not infer blanket consent, permanent preferences or unrecorded acts. No combat, advancement or GAP closure.


## ALT-INDEX-20261025-019 — Shadow realm resonance exploration
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Observations:** Phill and Umbra discuss hypothetical family plans, Court organization, and music. Umbra recounts a theatre performance; they sing together. Phill experiments with entering Umbra's shadow realm and asks its resonance to create a return doorway. A small shadow coil responds to Phill's attempts to mirror its patterns with pure mana. Phill uses threads to analyze the exchange and begins testing communication without assuming human-like cognition. Mechanical implications require higher-authority canon verification. No combat or confirmed advancement.


## ALT-INDEX-20261025-020 — Ori
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Observations:** Phill and Umbra establish communication with a responsive shadow, which chooses the name Ori. Phill creates the Vex group Shadowchat. The conversation explores intent, resonance, and experimental shadow-skin hearing. Phill respects Umbra's boundaries; she welcomes the discovery. Confirm mechanics separately. No combat or advancement.


## ALT-INDEX-20261025-021 — Ori and Vey
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Observations:** Ori voluntarily stays within Phill's shadow skin, and Phill checks comfort. Phill and Umbra introduce Ori to Jake and Caleb using Shadowchat. A second responsive shadow at Caleb's doorway joins Shadowchat after an invitation and chooses the name Vey. Vey likes the doorway. Shadow ontology and mechanics require canon verification. No combat or advancement.


## ALT-INDEX-20261025-022 — Court shadow welfare and Shadownet proposal
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Observations:** Phill, Umbra, Jake and Caleb discuss treating aware shadows with dignity, possible Court announcements and suitable accommodations. Ori and Vey describe preferences including safety and stability. Ideas about welcome signs, reception and migration are speculative, not implemented policy. Umbra agrees Phill may attend a future discussion with senior officials. Phill proposes a resonance-to-text translator because Vex loses nuances; he suggests the name Shadownet. No device has been built in this package. No combat or advancement.


## ALT-INDEX-20261025-023 — Shadownet translator and subsequent private scene
**Status:** PARTIAL via `ALT-SYNC-20261025-039`: translator and reconnaissance discussion promoted; **Shadowed Assembly Ancient→Legendary upgrade remains PENDING** (needs sheet/System verification).
**Observations:** Phill builds a shadow-resonance translator and receives a narrated rarity upgrade for Shadowed Assembly from Ancient to Legendary; verify the authoritative stat sheet and exact System mechanics before adopting. He gives Umbra the device for Court testing. Phill proposes voluntary shadow reconnaissance; Umbra distinguishes Court intelligence practices from arbitrary intrusion, while Caleb rejects using his room as a test. Ori and Vey remain present in Shadowchat. After returning to Phill's room, Phill and Umbra engage in a private consensual authority-role exercise; this is contextual, not a permanent shift in relationship boundaries. No combat or GAP closure.


## ALT-INDEX-20261025-024 — Recruit role-play and Umbra's authority lesson
**Status:** MERGED via `ALT-SYNC-20261025-039` (bounded promotion; OOC notes, jokes, private-scene details and unverified mechanics not promoted).
**Observations:** After a prior private authority-role scene, Phill proposes a Court-recruit role-play and Umbra questions the persona on loyalty, refusing orders and reporting breaches; the persona is a game, not a new character. In the lesson, Umbra explains that a shadow construct resists hostile mana by pressure, intent by coherence and authority by identity, and demonstrates this with shadow blades. Phill forms a blade from overlapping definitions backed by his personal authority; Umbra's mana, intent, redefinition and authority pressure does not break it, and she recognises a claim of ownership she did not teach. Phill then tells her it is his personal authority, practised with a friend, and lists uses including resisting a god-queen's authority-backed dismantling until suppressed (the action resumed afterwards). Umbra concludes his authority survives losing a contest and advises studying legitimacy of claims, varied objections and keeping records. Phill's OOC note says Umbra did not previously know his training or that he has a personal authority.
**Target hints:** Relationship Map and Character Bible (Umbra's new knowledge of Phill's personal authority, with its extent limited to what Phill told her), Phill stat sheet/mechanics (only if authoritative sheets do not already record these uses; do not adopt Umbra's inferences as mechanics), Open Threads (Umbra's offered teaching, her request to be warned before authority contests). Verify the sheet before adding; Umbra's interpretation is not mechanics. No fight entry (lesson exercise), no GAP closure.


## ALT-SYNC-20261025-034 — Bounded Academy and Umbra discovery promotion
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261023-001` only, source-verified against `TX-ASC-20261022-002` msgs 0001–0009 and `TX-ASC-20261023-001` msgs 0001–0013. **Targets:** Character Bible, Timeline, Open Threads, ledger. **Left PENDING:** all subsequent discovery entries (`ALT-INDEX-20261023-002` onward), transcript package `TX-ASC-20261025-004`, existing literal-source coverage repairs and unverified mechanics. No completed Tessa spar, Court policy change, or permanent personal decision inferred.

## ALT-SYNC-20261025-035 — Academy courtyard, dining hall and library promotion; latest transcript indexed
**Status:** PARTIAL; no story advancement or checkpoint. **Indexed:** `TX-ASC-20261025-004` (82 msgs, chunk 084, `ALT-INDEX-20261025-024`; no fight). **Merged:** `ALT-INDEX-20261023-002`–`005`, quote-checked against `TX-ASC-20261023-002`. **Targets:** Character Bible, Timeline, Open Threads, ledger. **Not promoted:** the 002 notes on Vi/Phill agreement and rule updates (OOC or unverified), Tessa's exact age. **Left PENDING:** `ALT-INDEX-20261023-006` onward including `024`, coverage repairs, unverified mechanics.

## ALT-SYNC-20261025-036 — Library formation and Shadow Adviser promotion
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261024-001`–`005`, checked against `TX-ASC-20261023-003` and `-004`. **Targets:** Relationship Map, Timeline, Open Threads, ledger. **Not promoted:** joke departments/staff, kiss and wager terms, OOC corrections, the hypothetical step-down discussion. **Left PENDING:** `ALT-INDEX-20261024-006` onward (and `ALT-INDEX-20261025-001`…`024`), coverage repairs, unverified mechanics.

## ALT-SYNC-20261025-037 — Realm garden and Owlbra promotion
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261024-006`, `007`, `ALT-INDEX-20261025-001`, `002`, checked against `TX-ASC-20261023-005`. **Targets:** Relationship Map, Timeline, Open Threads, ledger. **Not promoted:** wager, remembered-combat and grade claims (need fight-index/sheet verification), OOC continuity corrections. **Left PENDING:** `ALT-INDEX-20261025-003` onward, coverage repairs, unverified mechanics.

## ALT-SYNC-20261025-038 — Shadow resonance and disclosure planning promotion
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261025-003`–`006`, checked against `TX-ASC-20261023-006`. **Targets:** Relationship Map, Timeline, Open Threads, ledger. **Not promoted:** details of the private intimate experimentation; any stat-sheet change (no upgrade shown). **Left PENDING:** `ALT-INDEX-20261025-007` onward, coverage repairs, unverified mechanics.

## ALT-SYNC-20261025-039 — Remaining discovery entries promoted
**Status:** PARTIAL; no story advancement or checkpoint. **Merged:** `ALT-INDEX-20261025-007`–`015`, `017`, `019`–`022`, `024`; `016`, `018` reviewed (nothing durable); `023` partly. Checked against `TX-ASC-20261023-007`, `TX-ASC-20261024-001`–`005`, `TX-ASC-20261025-001`–`004`, with spot-checks of names, Tessa's boundary and the translator (not a full reread). **Targets:** Character Bible, Relationship Map, Timeline, Open Threads, ledger. **Left PENDING:** Shadowed Assembly upgrade claim, existing coverage repairs.
