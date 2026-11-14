# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261113-126` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`). Previous rotations: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`) and `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`); older archives are linked there. The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261114-053`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261114-131` (`PARTIAL — Adam Thayne character entry; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `054`
- Pending/PARTIAL ASCENDANT checkpoints: `0` resumable. `ALT-CP-20261031-031` is **historical (not a resume point)** with open UNKNOWN-coverage provenance. **The only resume point is `ALT-CP-20261114-053` in `00_CURRENT_STATE.md`.**
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261113-120:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`).
- **Verbatim ledger through ALT-SYNC-20261112-115:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`).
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

## ALT-CP-20261031-031 — HISTORICAL, NOT A RESUME POINT — dare-game checkpoint (31 Oct)
**Status:** HISTORICAL — superseded for resumption; provenance still UNKNOWN (open). Scene: the Academy dorm common area, 31 Oct; long past. (Historical checkpoint; later exact sources and `ALT-SYNC-20261101-062` promoted much of this span, but this checkpoint has not been reclassified wholesale because its original UNKNOWN-coverage provenance must remain explicit).
**Capture:** `CAP-ASC-20261031-000054`; original exact body preserved in the pre-sync ledger archive.
**Key retained facts:** corrected dare order Caleb → Jake Thayne → Phill → Umbra → Caleb; Jake's sincere insult-first compliment to Phill; Phill's deliberately bad Academy-rule sales dare; Umbra's dare nicknames Troublebug/Foxling/Button/Shadelet. The provisional endpoint from this checkpoint is superseded by later live play.

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034 (historical, not a resume point)
**Status:** PARTIAL; no story advancement.

**Actions:** imported `TX-ASC-20261102-026`/`-027` (commit `86b7984`); indexed (chunks `140`–`142`) and marked `TX-ASC-20261102-016`–`-027` done (`-013`–`-015` were indexed by `ALT-INDEX-20261102-003`); recorded and promoted CP034; rotated the ledger (exact copy: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-080.md`) and the state (`state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261102-033.md`). No fights. **Left PENDING:** B-grade Class per-level bonuses (not established); `ALT-CP-20261031-031`; older coverage repairs; index backlog `TX-ASC-20261101-006`–`-008` (content covered by `TX-ASC-20261102-011`).

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced (historical, not a resume point)
**Status:** PARTIAL; no story advancement.

**Actions:** merged `main` (CAP-079); the CI importer had numbered the CAP-079 package `TX-ASC-20261102-026`, colliding with the owner-export package, so it is renumbered **`TX-ASC-20261102-028`** (package order fixed). Imported `TX-ASC-20261102-029` (8 msgs; follows `-027`; msgs 0001-0005 = CAP-079 msgs 0011-0015); indexed (chunk `143`); marked `-028`/`-029` done. **CP034 endpoint extended (not a new checkpoint):** 1,000-chip buy-in, Umbra about 400, Phill over 7,000 (rebuys), pair-of-2s hand against Jake; Sable introduced to Eve, Art, Artemis and Mira (8,300 chips); Caleb "tried to sue" Sable. | targets: `00_CURRENT_STATE.md`, `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, `09_Open_Questions.md`, `character_sheets/current/Sable_Character_Sheet.md`, mirrors

**Left PENDING:** as `ALT-SYNC-20261102-081`.

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-119`)
The exact bodies of `ALT-INDEX-20261112-020` through `ALT-SYNC-20261112-119` (CP050; callbacks 210–216; owner rulings on Umbra's ethics, Vex icons and Villy's names) are preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`). Earlier rotated records are in the archives it links. All were MERGED or PARTIAL with every safe fact merged.

## Rotated MERGED and safe-PARTIAL records (`ALT-INDEX-20261113-021` through `ALT-SYNC-20261113-126`)
Kept verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md`. They cover CAP 118–120, the depot, Steve, the vault, the time trial and the robot (`ALT-CP-20261113-051`/`052`, both historical, not resume points), the resume-point hygiene passes `-122`–`-124`, the stat-sheet consolidation `-125` and the skills reference `-126`. Their still-open items are carried by `ALT-SYNC-20261114-127`.

## ALT-INDEX-20261114-023 — CAP 121 and "Automaton Targets Valdemar": Bertram, the Valhal fights, the chess siege set-up
**Status:** MERGED by `ALT-SYNC-20261114-127`.
**Source:** CAP 000121 (`TX-ASC-20261113-012`, 17 msgs) and the owner export 2026-11-14T19:37Z (`TX-ASC-20261114-001`–`-025`, 522 msgs, 25 parts; callbacks 226–236). **Overlap:** CAP 121 0001–0017 = export 0001–0017 (same wording). The export continues from `TX-ASC-20261113-011` msg 0014.
- [owner OOC] Power scaling and Valhal not meek (`-001` 0019; replayed). Authority is rare (`-001` 0073). Valdemar is human (`-003` 0015). Arrow concealment (`-009` 0003). Valdemar needn't always shout (`-014` 0005). Aven is Villy's daughter and Villy is 🐍 (`-018` 0021). Villy is not a trickster and Umbra is 🌙 (`-020` 0015). "Sweetums" was a joke (`-020` 0025). Adam's age (`-022` 0013). The attackers know nothing from inside (`-025` 0007). No "Umby" from Jake (`-025` 0009).
- [index] `FIGHT-ASC-0207`–`0213`; `EXP-ASC-0183`–`0195`. [analysis] `reference/Chess_Siege_Continuity_Report.md`: owner decisions needed on siege conflicts and leaks.

## ALT-CP-20261114-053 — Chess siege about to begin
**Status:** MERGED by `ALT-SYNC-20261114-127`. Endpoint: `TX-ASC-20261114-025` msg 0014.

## ALT-SYNC-20261114-127 — "Automaton Targets Valdemar" export
**Status:** PARTIAL (merged; older items remain). **Targets:** `00_CURRENT_STATE.md`, `03`, `04`, `05`, `08`, the Valdemar, Villy, Umbra, Caleb and Aeon current sheets, callbacks `226`–`236`, new `reference/Chess_Siege_Continuity_Report.md`, repo `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0207`–`0213`) and `reference/EXPERIMENT_INDEX.md` (`EXP-ASC-0183`–`0195`) with their lists, and `transcripts/packages.yaml` (26 packages done). New checkpoint `ALT-CP-20261114-053`; next checkpoint sequence `054`.
**Still open:** as `ALT-SYNC-20261111-110`, plus the sourdough-disclosure question and the chess-siege owner decisions (report §3–4). Semantic-index backlog: zero.

## ALT-SYNC-20261114-128 — Chess-siege owner rulings
**Status:** PARTIAL (merged; older items remain). **Source:** owner in chat, 2026-11-14, answering the siege report.
- **Retcon:** the "defenders can retreat for treatment" line was never sent to Valdemar. Healing and redeployment is the defenders' secret.
- **Rulings:** the remaining attendees went with Runa; the isolation is not a broken promise; Mira is the interior defender; turn length runs on fair play; crystals land at the training-hall entrance; fatal relocation is floor safety; fewest kills supersedes first-notice; the start trigger is agreed when the army arrives; ten became unlimited.
- **Defenders' plan recorded:** positions and secret passages, Caleb's redeployment requests, evacuation and recall on request. Caleb can only advise.
**Targets:** `00`, `05`, `08`, the siege report, callbacks `231` and `236`, `EXP-ASC-0194`, the Caleb sheet. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.
**Still open:** respawn delay and locations, the emergency-stop holder, Mira bell-targeting, consent for the hidden causal copies, wording fixes ("fortress", "children").

## ALT-SYNC-20261114-129 — Siege second-round rulings; proportionate consent (`07a` §25)
**Status:** PARTIAL (merged; older items remain). **Source:** owner in chat, 2026-11-14.
- **Siege rulings:** respawn 10 s at the training-hall entrance; anyone can call an emergency stop. The causal copies need no consent, and Umbra knows how the healing works. "Fortress" and "children" are not leaks.
- **New `07a` §25:** consent is proportionate. Modifying or accessing private things needs it; perceiving, reading causal connections and holding causal copies do not.
**Targets:** `07a`, `00`, `05`, `08`, the siege report. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.
Follow-up: attackers may try to get Mira to ring falsely; she decides for herself. **Still open:** no siege decisions.

## ALT-SYNC-20261114-130 — Present roster format fix (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner report in chat (2026-11-14): the scene loader returned `PARTICIPANTS_UNRESOLVED` on `ALT-CP-20261114-053`. Cause: the `**Present:**` line also carried a bold `**Not present:**` clause naming absent people.
- The `**Present:**` line now lists participants only (the last working format). The absent people moved to the first State bullet. **Keep this pattern:** the Present line holds names only, with no second bold field on the same line.
**Targets:** `00_CURRENT_STATE.md`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-131 — Adam Thayne character entry (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner report in chat (2026-11-14): the loader returned `PARTICIPANTS_UNRESOLVED` because it could not resolve **Adam** (nor "Adam Thayne"); Adam had no Character Bible entry. Added `01` entry **Adam Thayne** (**Adam**), Caleb and Maja's son, about 15–16, and marked the old "child's sex not stated" line superseded. **Rule:** anyone named on a `**Present:**` line must have a bold-name entry in `01` (or a character sheet) first.
**Targets:** `01`, `11`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.
