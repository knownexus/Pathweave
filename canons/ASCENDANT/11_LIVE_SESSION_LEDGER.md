# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261113-120` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`); older archives are linked there. The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261113-052`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261113-125` (`PARTIAL — Phill stat sheet consolidated; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `053`
- Pending/PARTIAL ASCENDANT checkpoints: `0` resumable. `ALT-CP-20261031-031` is **historical (not a resume point)** with open UNKNOWN-coverage provenance. **The only resume point is `ALT-CP-20261113-052` in `00_CURRENT_STATE.md`.**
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

## ALT-INDEX-20261113-021 — CAP 118–120 and "Pathweave scene verification": the depot, Steve, the vault
**Status:** MERGED by `ALT-SYNC-20261113-120`.
**Source:** CAP 000118–000120 (`TX-ASC-20261112-033`–`-035`) and the owner export 2026-11-13T02:51Z (`TX-ASC-20261113-001`–`-010`, 164 msgs; callbacks 217–224).
- **Overlap:** export 0003–0016 = CAP 118 0003–0016; export 0003–0018 = CAP 119 0003–0018 (CAP 119's 0004 is a regenerated wording); export 0019–0041 = CAP 120 0001–0023. New from export 0042.
- [owner OOC] Steve must not hijack exercises (`-004` 0003). [connector] scene-context returned SCENE_UNRESOLVED (`-001` 0002).
- [index] `EXP-ASC-0178`–`0181`; `FIGHT-ASC-0205`–`0206`. [open question] vault-match timing (`09`).

## ALT-CP-20261113-051 — Vault-extraction debrief; Umbra's reversed challenge
**Status:** MERGED by `ALT-SYNC-20261113-120`. Endpoint: `TX-ASC-20261113-010` msg 0016.

## ALT-SYNC-20261113-120 — CAP 118–120 and "Pathweave scene verification"
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00_CURRENT_STATE.md`, `03`, `04`, `05`, `07b`, `08`, `09`, the facility record, `court_of_shadows/05_Phills_Role_at_the_Court.md`, the Umbra, Caleb, Valdemar and Phill current sheets, callbacks `217`–`224`, repo `reference/EXPERIMENT_INDEX.md` (`EXP-ASC-0178`–`0181`) and `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0205`–`0206`) with their lists, and `transcripts/packages.yaml` (13 packages done). New checkpoint `ALT-CP-20261113-051`; next checkpoint sequence `052`.
**Still open:** as `ALT-SYNC-20261111-110`, plus the sourdough-disclosure and vault-timing questions. Semantic-index backlog: zero.

## ALT-INDEX-20261113-022 — The sprint time trial; the robot
**Status:** MERGED by `ALT-SYNC-20261113-121`.
**Source:** `TX-ASC-20261113-011` (14 msgs; callback 225). Msgs 0001–0002 = `-010` 0015–0016 (exact); new from 0003.
- [owner ruling] The vault match took 18 min 08 s.
- [index] `EXP-ASC-0182`.

## ALT-CP-20261113-052 — The robot in the training hall
**Status:** MERGED by `ALT-SYNC-20261113-121`. Endpoint: `TX-ASC-20261113-011` msg 0014.

## ALT-SYNC-20261113-121 — Time trial, robot, timing ruling
**Status:** PARTIAL (merged; older items remain). **Targets:** `00_CURRENT_STATE.md`, `04`, `05`, `08`, `09`, the Valdemar current sheet, callbacks `224` (timing) and `225`, repo `reference/EXPERIMENT_INDEX.md` (`EXP-ASC-0182`) and `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0206` timing) with their lists, and `transcripts/packages.yaml` (`TX-ASC-20261113-011` done). New checkpoint `ALT-CP-20261113-052`; next checkpoint sequence `053`.
**Still open:** as `ALT-SYNC-20261111-110`, plus the sourdough-disclosure question.

## ALT-SYNC-20261113-122 — Resume-point hygiene (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner request in chat, 2026-11-13. The plugin's scene loader kept reporting a conflict in the saved resume location. Likely cause: the ledger still listed `ALT-CP-20261031-031` (Academy dorm common area) as a PENDING checkpoint alongside CP052.
- `ALT-CP-20261031-031` reclassified **HISTORICAL — superseded for resumption**; its UNKNOWN-coverage provenance stays open. Metadata now shows `0` resumable pending checkpoints. The SYNC081/082 headings are marked historical. The Names table in `00` is marked reference-only.
**Targets:** `11_LIVE_SESSION_LEDGER.md`, `00_CURRENT_STATE.md`. Checkpoint `ALT-CP-20261113-052` retained; next checkpoint sequence `053`.

## ALT-SYNC-20261113-123 — Stale "current scene" statements marked historical (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner report in chat (2026-11-13): the scene-loader warning persisted after `ALT-SYNC-20261113-122`. Several authority and mirror files still described long-past scenes as the "current scene", giving a loader rival resume locations: a Nevermore Level-100 inn side room (Villy, Minaga, Mira sheets and `01`), Miranda's place in Haven, the Nevermore lodging and City Floor 16 (`05`, Morenaga), the hydroponics lab (`05`, the facility record), Umbra's balcony (`04`), and Aeon research (the dedicated Phill sheet).
- Each is now labelled **historical, not the current scene**, with its date or sync; no facts were changed. Stale "Minaga has no icon" lines in `01` and `07b` now point to 🎲.
**Targets:** `01`, `04`, `05`, `07b`, the facility record, and the Phill (dedicated), Villy, Minaga, Miranda, Mira and Morenaga sheets. Checkpoint `ALT-CP-20261113-052` retained; next checkpoint sequence `053`.

## ALT-SYNC-20261113-124 — Resume-location wording aligned (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner report in chat (2026-11-13): the loader returned `SCENE_UNRESOLVED — Active Resume instruction location conflicts` after `-122`/`-123`. The error first appeared straight after `ALT-SYNC-20261112-113`, which changed the location wording: the Saved endpoint said "**Phill's facility training hall**" while the Resume instruction said "Phill's private facility, **training hall**". The last working format (`ALT-SYNC-20261111-112`) led both with the same place name ("Jake Thayne's lab…").
- `00_CURRENT_STATE.md` now leads every location field with the same place: Saved endpoint "**the training hall** in Phill's private facility", Location "the training hall in Phill's private facility", and the Exact endpoint "(in the training hall)". **Keep this pattern in future checkpoints:** the same place name, first, in the Saved endpoint, the Resume Location and the Exact endpoint.
**Targets:** `00_CURRENT_STATE.md`. Checkpoint `ALT-CP-20261113-052` retained; next checkpoint sequence `053`.

## ALT-SYNC-20261113-125 — Phill stat sheet consolidated (no mechanical change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner request in chat (2026-11-13): fold the "currentization" entries into the current sections and move the rest to history.
- `02_Phill_Stat_Sheet.md`:
  - **New §1.14 Personal Authority:** the Nascent Personal Authority and causal-authority records, text unchanged; the title `07b` cites is kept.
  - **New §1.15 current summary:** cognition 2,048 threads, Arthur, memory boundary, perception sharing and attack suppression, functional immortality, causal events and kill-cost checks, crystallised intent, shadow armour and skin, the [Odyssey Suit], [Assassin Trap], phase gloves, Sable, the Class and Profession options not taken.
  - The stale "1,024 threads" line in §1.12 is marked superseded, and §1.13 has a short currency note.
  - Section 2 is now a pointer.
- **Moved verbatim** to `reference/Phill_Stat_Sheet_History.md`: the superseded attribute tables, the old §1.13 currentization text, and all former Section 2 addenda. A line-by-line check found nothing lost except the four lines deliberately rewritten.
- The sheet goes from 118.7 KB to 93.7 KB. No value changed.
**Targets:** `02_Phill_Stat_Sheet.md`, `reference/Phill_Stat_Sheet_History.md`. Checkpoint `ALT-CP-20261113-052` retained; next checkpoint sequence `053`.

## ALT-SYNC-20261113-126 — Phill skills reference
**Status:** PARTIAL; no story advancement. New `skill_sheets/Phill_Skills_Reference.md`: every current System skill (9 Transcendences, 22 class skills, 13 profession skills, 3 race skills, Bloodline, Shroud, Personal Authority) with description and limits, mirrored from `02_Phill_Stat_Sheet.md` Section 1; the stat sheet stays authoritative. Pointers added in the stat sheet (A7) and the skill-sheets index.
