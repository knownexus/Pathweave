# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261109-104` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-102.md` (Git blob `4b5cf6afb71484eb80558adc96831a128c0b3362`). The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261111-046`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261111-109` (`PARTIAL — "Branch · The talk" indexed; new facts merged; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `047`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261109-104:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`).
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

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261109-103`)
Archived verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`). They include CP035, CP041, `ALT-INDEX-20261109-007`/`-008` and SYNC083–SYNC103. Their safe facts are merged into canon. Their still-open items (`GAP-ASC-20261103-001`, older coverage repairs, CP031 provenance, the currentization bonus question, Jake's title) are carried in `ALT-SYNC-20261109-104` below.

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

## ALT-INDEX-20261110-010 — Excessive proposal; telling Eve; library night; Pancrete; Order of the Malefic Viper; beep cubes; antidote
**Status:** MERGED by `ALT-SYNC-20261110-105`.
**Sources:** `TX-ASC-20261110-001`–`-005` (callbacks 182–186). No overlap with captures; no fights. Experiments `EXP-ASC-0144`–`0154`. Stray pool-chat user messages `-003` 0094, 0097, `-004` 0002, 0005, 0008, 0011 are flagged as not story.
- [relationship] Second proposal in Umbra's Realm; children only if both truly want them (nothing decided). Eve told (no hierarchy; marriage matters to her). Art, Artemis and Novi still to be told.
- [item] Umbra's ring: corridor from her Realm to Phill (untested). Villy's personal-blend bottle to Phill. Twelve antidote vials (Villy holds one plus test copies).
- [place/org] Order of the Malefic Viper: Viridia's office, Villy's chambers; Specimen 001 in the Materials Archive; Phill's guest lecture in a millennium; Phill's hydroponics lab revealed.
- [craft/research] Causal state-copying; causal feeding; redirected sensation; causally severed box; thousand-year causally separate tests; beep cubes; relationship-routed teleport; interface antidote. Phill's book *The Persistence of Self*.

## ALT-CP-20261110-043 — Outside Phill's hydroponics lab with Villy, Viridia, Jake and Eve
**Status:** MERGED by `ALT-SYNC-20261110-105`. Endpoint: `TX-ASC-20261110-005` msg 0057 (Villy: "Lead the way.").

## ALT-SYNC-20261110-105 — Owner export: excessive proposal, Eve, Pancrete, the Order of the Malefic Viper
**Status:** PARTIAL (all safe new facts merged; older items remain).
**Targets updated:**
- `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `09_Open_Questions.md`, `10_Glossary.md`;
- `reference/Phill_Private_Library_and_Research_Facility.md`, `reference/Phill_Crafting_Projects.md`;
- current sheets for Phill, Umbra, Nevermore Eve, Jake Thayne and Villy (if present), plus Mira;
- callbacks `182`–`186`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (and the list);
- `transcripts/packages.yaml` (`TX-ASC-20261110-001`–`-005` done).

**Still open:** as `ALT-SYNC-20261109-104`. Semantic-index backlog: zero.

## ALT-INDEX-20261110-011 — Villy meets the Eclipseheart Asphodel and Filo
**Status:** MERGED by `ALT-SYNC-20261110-106`.
**Source:** `TX-ASC-20261110-006` msgs 0001–0021 (CAP 000115; callback 187). Continues from CP043; no overlap with the 10 Nov export. No fight; no experiment (a competition assessment, not a test).
- [competition] Filo is Phill's first entry, with a provisional "very strong" mark from Villy (final mark pending records and verification).
- [knowledge] Villy, Viridia and Eve now know about Filo. Viridia: no Order record without Phill's agreement. The notes are a copy (the original stays in the facility), offered on loan to Villy.

## ALT-SYNC-20261110-106 — CAP 000115: Villy meets Filo
**Status:** PARTIAL (all safe known facts merged; older items remain).
**Targets updated:** `00_CURRENT_STATE.md` (endpoint currentized; also fixes the resume instruction, which SYNC105 had left at SYNC104's endpoint), `01`, `04`, `05`, `09`, `reference/Phill_Private_Library_and_Research_Facility.md`, the Villy and Eve current sheets, callback `187`, and `transcripts/packages.yaml` (`TX-ASC-20261110-006` done). Checkpoint `ALT-CP-20261110-043` retained; next checkpoint sequence stays `044`.
**Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261110-012 — Lotus, engagement news, intruder test, Legacies, Transcendence costs, Abyss test, Villy's request
**Status:** MERGED by `ALT-SYNC-20261110-107`.
**Sources:** `TX-ASC-20261110-007`–`-011` (callbacks 188–190).
- **Overlap:** `-007` 0003–0021 = CAP 000115 (`TX-ASC-20261110-006`), checked message for message and not re-indexed. New from `-007` 0022.
- No fights. Experiments `EXP-ASC-0155`–`0158`.
- [knowledge] Villy and Viridia now know of the engagement, the Lotus shadow, the intruder system, the library's size and the Legacy books, and how Phill dealt with his Transcendence costs (also Jake and Eve).
- [mechanics] Transcendence cost handling, the Shroud loop, and the Abyss mechanism (owner, on page).
- [thread] **Villy initiates the private conversation** offered at `TX-ASC-20261007-002` msgs 0053–0060. The topic is unknown.
- [correction] Jake's surprise at the Legacy books (`-009` 0016) is a portrayal slip; he saw them on 9 Nov (callback 180).

## ALT-CP-20261110-044 — Phill's study, inside the Desolation dome; Villy asks for the private conversation
**Status:** MERGED by `ALT-SYNC-20261110-107`. Endpoint: `TX-ASC-20261110-011` msg 0022.

## ALT-SYNC-20261110-107 — Owner export "Pathweave connected" and SYNC105/106 coverage repairs
**Status:** PARTIAL (all safe new facts merged; older items remain).
**Targets updated:**
- `00_CURRENT_STATE.md` (endpoint and resume instruction), `01`, `02_Phill_Stat_Sheet.md` (Price of Severance disclosure, the loop/sever note, Abyss clarification), `03`, `04`, `05` (the Villy private-conversation thread is now opened by Villy), `06`, `07b`, `08`, `09`, `10_World_Glossary.md`, `skill_sheets/Phill_Current_Mechanics.md`;
- current sheets for Phill, Villy, Jake Thayne, Nevermore Eve, Umbra and Caleb;
- `reference/Phill_Private_Library_and_Research_Facility.md`, `reference/Phill_Crafting_Projects.md`, the reverse-provenance and knowledge-boundary maps;
- callbacks `188`–`190`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (and the list);
- `transcripts/packages.yaml` (`TX-ASC-20261110-007`–`-011` done).

**Coverage repairs folded in:**
- SYNC105 had not updated `07b` (the new causal techniques), `06` (Mira's question answered) or the Caleb sheet. SYNC106 had not updated `03`, the Phill and Jake sheets, the glossary, the crafting record, or the maps (who knows about Filo).
- The 10 Nov skill insertion (`1315cec`) was not mirrored to the Phill sheet, `07b` or `01`.

**Still open:** as `ALT-SYNC-20261109-104`. Semantic-index backlog: zero.

## ALT-INDEX-20261111-013 — Villy's talk: Saelira, Aven and the bucket
**Status:** MERGED by `ALT-SYNC-20261111-108`.
**Sources:** `TX-ASC-20261111-001` (CAP 000116) and `TX-ASC-20261111-002`–`-004` (callback 191). Export #1–21 = the capture; new from `-003` 0007; `-004` 0012–0015 are stray repeats (not story). No fight; no experiment.
- [family/lore] Villy's late wife Saelira (Tonken's daughter) and child Aven (they/them); the two stones; the brass serpent. Owner-authorised invention.
- [relationship] Villy–Phill private trust. Phill's memory of how he and Mira got together (six years; the bucket).
- [mechanics] The Desolation dome holds 300:1 while the facility outside is set to 1:1.

## ALT-CP-20261111-045 — Phill's study, Villy's talk
**Status:** MERGED by `ALT-SYNC-20261111-108`. Endpoint: `TX-ASC-20261111-004` msg 0011 (Phill asks whether there's anything specific Villy wants to talk about).

## ALT-SYNC-20261111-108 — CAP 000116 and "The talk"
**Status:** PARTIAL (all safe known facts merged; older items remain).
**Targets updated:** `00_CURRENT_STATE.md`, `01`, `03`, `04`, `05`, `08`, `09`, the Villy and Mira current sheets, `reference/Phill_Private_Library_and_Research_Facility.md`, callback `191`, and `transcripts/packages.yaml` (`TX-ASC-20261111-001`–`-004` done).
**Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261111-014 — The offer, the memorial stones, and Saelira and Aven in the soul space
**Status:** MERGED by `ALT-SYNC-20261111-109`.
**Sources:** `TX-ASC-20261111-005`–`-009` (callbacks 192–194). `-005` 0001–0035 = callback 191 (not re-indexed); `-005` 0003/0005/0008 are strays; some replies were lost in the export. No fights. Experiments `EXP-ASC-0159`–`0162`.
- [family/lore] Saelira and Aven met; both chose to come; the rescue (Option 2) is pending; Villy knows how they died (private); Tonken is alive.
- [mechanics] Causal tracing and weights; Options 1 and 2; temporary diversion; counterfactual precognition (collapse and save-state restore; on hold).
- [memories] Owner-directed Mira scenes (burrowers, journals, two flowcharts, baking); Villy's irrigation story.
- [plans] The cooking contest and hunt-and-cook outing; a Villy flowchart.

## ALT-CP-20261111-046 — Phill's soul space: Saelira and Aven choose
**Status:** MERGED by `ALT-SYNC-20261111-109`. Endpoint: `TX-ASC-20261111-009` msg 0013 (Saelira: "What irrigation system?").

## ALT-SYNC-20261111-109 — "Branch · The talk"
**Status:** PARTIAL (all safe known facts merged; older items remain).
**Targets updated:** `00_CURRENT_STATE.md`, `01`, `03`, `04`, `05`, `07b`, `08`, `09`, `reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md`, the Villy, Phill and Mira current sheets, callbacks `192`–`194`, repo `reference/EXPERIMENT_INDEX.md` (and the list), and `transcripts/packages.yaml` (`TX-ASC-20261111-005`–`-009` done).
**Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.
