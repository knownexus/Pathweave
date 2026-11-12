# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261111-109` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`). The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261112-050`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261112-115` (`PARTIAL — TX-ASC-20261112-022`–`-032` indexed; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `051`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261111-109:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`).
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

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261111-108`)
Archived verbatim: SYNC083–SYNC103 in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`); SYNC104–SYNC108 with `ALT-INDEX-20261109-009` to `ALT-INDEX-20261111-013` and CP042–CP045 in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`). Their safe facts are merged into canon. Their still-open items (`GAP-ASC-20261103-001`, older coverage repairs, CP031 provenance, the currentization bonus question, Jake's title) are carried in `ALT-SYNC-20261111-109` below.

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

## ALT-INDEX-20261111-015 — The rescue of Saelira and Aven; Aven is a girl; the second botany lab
**Status:** MERGED by `ALT-SYNC-20261111-110`.
**Sources:** `TX-ASC-20261111-010`–`-029` (callbacks 195–197). Only `-010` 0001 overlaps. No fights. Experiments `EXP-ASC-0163`–`0166`.
- [family/lore] Pain spared; both chose yes; Saelira and Aven alive in the present; Aven is a girl (she/her, 10), superseding they/them; Tonken not yet told.
- [place] Second guest suite (the family's); second botany lab (Common to two Sacred).
- [relationships] Uncle Phill; Saelira's research role; Eve met the family.
- [rulings] Vex has two amber-brown eyes; Phill out-foxes Villy.

## ALT-CP-20261111-047 — The family in their garden; Phill and Eve step out
**Status:** MERGED by `ALT-SYNC-20261111-110`. Endpoint: `TX-ASC-20261111-029` msg 0010 (Eve asks for her boyfriend to herself).

## ALT-SYNC-20261111-110 — "Branch · The talk" (225 msgs): the rescue
**Status:** PARTIAL (all safe known facts merged; older items remain).
**Targets updated:** `00_CURRENT_STATE.md`, `01` (including the Aven pronoun corrections), `03`, `04`, `05`, `07b`, `08`, `09`, the facility record, the Villy, Phill and Eve sheets, callbacks `195`–`197`, repo `reference/EXPERIMENT_INDEX.md` (and the list), and `transcripts/packages.yaml` (`TX-ASC-20261111-010`–`-029` done).
**Still open:** `GAP-ASC-20261103-001`, older coverage repairs, `ALT-CP-20261031-031` provenance, the currentization bonus question, Jake's title. Semantic-index backlog: zero.

## ALT-INDEX-20261111-016 — Owner-appended tail: back to Jake's lab
**Status:** MERGED by `ALT-SYNC-20261111-111`.
**Source:** `TX-ASC-20261111-030` msgs 0001–0002 (callback 198), pasted by the owner in chat to be appended after `TX-ASC-20261111-029` 0010. No fight or experiment. The full 300:1 dilation is restored; Jake isn't told yet.

## ALT-SYNC-20261111-111 — Owner-appended tail
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md` (endpoint and resume instruction), `04`, `05`, the facility record, callback `198`, and `transcripts/packages.yaml` (`TX-ASC-20261111-030` done). Checkpoint `ALT-CP-20261111-047` retained; next checkpoint sequence `048`.
**Still open:** as `ALT-SYNC-20261111-110`. Semantic-index backlog: zero.

## ALT-INDEX-20261111-017 — Telling Jake; Uncle Jake
**Status:** MERGED by `ALT-SYNC-20261111-112`.
**Source:** `TX-ASC-20261111-031` msgs 0001–0012 (callback 199); continues `-030` 0002; no overlap; no fight or experiment.
- [knowledge] Jake now knows of the rescue (via Phill and Eve).
- [relationship] Aven has adopted Jake as Uncle Jake; he accepts.

## ALT-SYNC-20261111-112 — Telling Jake
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md` (endpoint and resume instruction), `03`, `04`, `05`, the Jake Thayne current sheet, callback `199`, and `transcripts/packages.yaml` (`TX-ASC-20261111-031` done). Checkpoint `ALT-CP-20261111-047` retained; next checkpoint sequence `048`.
**Still open:** as `ALT-SYNC-20261111-110`. Semantic-index backlog: zero.

## ALT-INDEX-20261112-018 — "They're back" (390 msgs): Umbra and Artemis told; the Court wager; the Technique Tournament
**Status:** MERGED by `ALT-SYNC-20261112-113`.
**Source:** `TX-ASC-20261112-001`–`-020` (owner export 2026-11-12T03:02Z; callbacks 200–208). Continues from `TX-ASC-20261111-031` 0012; **no overlap** (only generic `[[start]]`/`((continue))`/image matches). Owner OOC at `-001` 0006 (complaint about pace and accuracy; reply regenerated) recorded as a note only. Owner rulings: enrolled trainees confirmed (`-008` 0010); "[[Jake is still peak C-grade]]" (`-012` 0001); corridor-ward spec (`-010` 0011); lotus exceeds Umbra's control (`-007` 0005).
- [knowledge] Umbra told of the rescue and that the family is in the facility; Artemis told of the engagement only. Only Jake, Umbra and Eve know the family is back.
- [relationship] Umbra proposed back; wedding to be planned together.
- [world] Formal Phill–Court security wager (deadline the wedding; Artemis adjudicates) — `EXP-ASC-0167`; Umbra's attempt failed — `EXP-ASC-0168`.
- [mechanics] Corridor wards — `EXP-ASC-0169`; umbral lotus — `EXP-ASC-0170`; immersive replays — `EXP-ASC-0171`; Pretty Great Planet (proposal) — `EXP-ASC-0172`; combat-model refinement — `EXP-ASC-0173`.
- [combat] `FIGHT-ASC-0194`–`0202` (ward spars, Valhal warm-ups, tournament QF1–4, SF1; SF2 in progress).

## ALT-CP-20261112-048 — Technique Tournament SF2: Phill vs Umbra in progress
**Status:** MERGED by `ALT-SYNC-20261112-113`. Endpoint: `TX-ASC-20261112-020` msg 0008 (Umbra steps into range: "Let's see whether I can assassinate a few of your options, shall we, sweetheart?"). Facility training hall, 300:1, hall wards on all but Saelira and Aven. Caleb awaits the final.

## ALT-SYNC-20261112-113 — "They're back"
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md` (checkpoint, endpoint, resume instruction), `03`, `04`, `05`, `07b`, the facility record, `court_of_shadows/05_Phills_Role_at_the_Court.md`, the Umbra, Jake Thayne, Caleb, Valdemar, Villy, Artemis, Mira and Phill current sheets, callbacks `200`–`208`, repo `reference/EXPERIMENT_INDEX.md` (`EXP-ASC-0167`–`0173`) and `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0194`–`0202`) with their lists, and `transcripts/packages.yaml` (`TX-ASC-20261112-001`–`-020` done). New checkpoint `ALT-CP-20261112-048`; next checkpoint sequence `049`.
**Still open:** as `ALT-SYNC-20261111-110`. Semantic-index backlog: zero.

## ALT-INDEX-20261112-019 — SF2 ends; the final begins
**Status:** MERGED by `ALT-SYNC-20261112-114`.
**Source:** `TX-ASC-20261112-021` msgs 0001–0006 (callback 209; owner export 03:15Z added on request); continues `-020` 0008; no overlap.
- [combat] `FIGHT-ASC-0202` completed: Phill beats Umbra (the push). The final, Phill vs Caleb, begins.

## ALT-CP-20261112-049 — The Technique Tournament final about to begin
**Status:** MERGED by `ALT-SYNC-20261112-114`. Endpoint: `TX-ASC-20261112-021` msg 0006 (Artemis: "Gentlemen. Whenever you're ready.").

## ALT-SYNC-20261112-114 — SF2 and the final's start
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md`, `04`, `05`, the Umbra, Caleb and Phill current sheets, callback `209`, repo `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0202` completed) and its list, and `transcripts/packages.yaml` (`TX-ASC-20261112-021` done). New checkpoint `ALT-CP-20261112-049`; next checkpoint sequence `050`.
**Still open:** as `ALT-SYNC-20261111-110`. Semantic-index backlog: zero.

## ALT-INDEX-20261112-020 — CAP 117 and "Resume Pathweave Roleplay": the final retcon, the family meets Mira, Aven's apprenticeship, the Lantern District
**Status:** MERGED by `ALT-SYNC-20261112-115`.
**Source:** `TX-ASC-20261112-022` (CAP 000117, 15 msgs) and `TX-ASC-20261112-023`–`-032` (owner export 18:47Z, 138 msgs; callbacks 210–216). **Overlap:** export msgs 0002–0015 = CAP 117 msgs 0002–0015 (exact); indexed once via the capture. Export msg 0016 onward is new.
- [retcon] Final Phill vs Caleb replaced (owner ruling `-022` 0015); Caleb > Valdemar kept.
- [owner OOC] Bloodline (`-022` 0005); re-grounding of Umbra and Caleb (`-028` 0015); Aven she/her drift corrected.
- [owner ruling, chat] Baking compilation step by step is canon (supersedes the old guard).
- [relationship] Mira meets Saelira and Aven; Aven becomes Phill's apprentice.
- [mechanics] Bloodline unsuppressed under wards; facility training systems — 07b.
- [index] `EXP-ASC-0174`–`0177`; `FIGHT-ASC-0203`–`0204`.
- [open question] Mira's "never told me" about the sourdough vs `TX-ASC-20261018-004` (`09`).

## ALT-CP-20261112-050 — Lantern District debrief
**Status:** MERGED by `ALT-SYNC-20261112-115`. Endpoint: `TX-ASC-20261112-032` msg 0004 (Valdemar asks where each came closest to losing). Phill is tournament champion.

## ALT-SYNC-20261112-115 — CAP 117 and "Resume Pathweave Roleplay"
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md`, `03`, `04`, `05`, `07b`, `08`, `09`, the facility record, `reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md`, the Caleb, Umbra, Villy, Mira and Phill current sheets, callbacks `210`–`216`, repo `reference/EXPERIMENT_INDEX.md` (`EXP-ASC-0174`–`0177`) and `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0203`–`0204`) with their lists, and `transcripts/packages.yaml` (`TX-ASC-20261112-022`–`-032` done). New checkpoint `ALT-CP-20261112-050`; next checkpoint sequence `051`.
**Still open:** as `ALT-SYNC-20261111-110`, plus the sourdough-disclosure question. Semantic-index backlog: zero.
