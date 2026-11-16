# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261112-115` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`). Previous rotations: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`), `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`). The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261113-051`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261113-120` (`PARTIAL — TX-ASC-20261112-033`–`-035` and `TX-ASC-20261113-001`–`-010` indexed; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `052`
- Pending/PARTIAL ASCENDANT checkpoints: `1` (`ALT-CP-20261031-031`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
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

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-114`)
The exact bodies of `ALT-INDEX-20261111-014` through `ALT-SYNC-20261112-114` (CP046–CP049; callbacks 192–209) are preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`); earlier rotated records are in the archives it links. All were MERGED or PARTIAL with every safe fact merged; their open items carry forward in `05`/`09`.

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

## ALT-SYNC-20261112-116 — Owner corrections: Umbra's ethics; Caleb's critique removed
**Status:** PARTIAL (corrections merged; older items remain). **Source:** owner notes in chat (2026-11-12) on `TX-ASC-20261112-031`/`-032` (callback 216); no new transcript.
- Removed from canon: Caleb's critique of Umbra and her "Also fair" reply in the Lantern District debrief.
- Not canon: Artemis's "not the sort to abandon people" line and Caleb's "established principles" line; Umbra's ethics are professional, not heroic; Phill loves her knowing what she is.
- Next-scene direction: Umbra and the instructor lead their own evaluation.
**Targets:** `00_CURRENT_STATE.md`, `03`, `08`, the Umbra and Caleb current sheets, callback `216`, and repo `reference/FIGHT_INDEX.md` (`FIGHT-ASC-0204`) and its list. Checkpoint `ALT-CP-20261112-050` retained; next checkpoint sequence `051`.

## ALT-SYNC-20261112-117 — Owner clarification: Umbra's ethics
**Status:** PARTIAL (clarification merged; older items remain). **Source:** owner note in chat (2026-11-12) refining `ALT-SYNC-20261112-116`; no new transcript.
- Umbra is not callous or needlessly cruel and values life. If she can save people and complete her mission, she likely will. She doesn't go around doing "good deeds" unless her relationship with Phill influences or changes that.
**Targets:** `00_CURRENT_STATE.md`, `03`, `08`, the Umbra current sheet, callback `216`. Checkpoint `ALT-CP-20261112-050` retained; next checkpoint sequence `051`.

## ALT-SYNC-20261112-118 — Vex icons for frequent characters
**Status:** PARTIAL (merged; older items remain). **Source:** owner request in chat, 2026-11-12, `ALT-SYNC-20261112-118`; no new transcript.
- Umbra 🌑 added to the established list; new icons: Eve 🏰, Minaga 🎲, Caleb ⚖️, Aeon ⏳, Meira 🍂, Wyrmgod 🐉, Morenaga 🪙, Arnold 🔬, Tessa 🎱, Valdemar 🪓, Novi 🌒 (owner: both have Vex); Saelira 🪴 and Aven ⚙️ reserved until they have Vex. Artemis stays 🐺.
**Targets:** `01` (Novi), `07`, `08`, `character_sheets/00_Character_Sheets_INDEX.md`, the Umbra, Eve, Minaga, Caleb, Aeon, Meira, Wyrmgod, Morenaga, Arnold, Tessa and Valdemar sheets (Novi has no dedicated sheet). Checkpoint `ALT-CP-20261112-050` retained; next checkpoint sequence `051`.

## ALT-SYNC-20261112-119 — Villy's names (owner ruling)
**Status:** PARTIAL (merged; older items remain). **Source:** owner note in chat, 2026-11-12; no new transcript.
- Gods and Primordials who know him say Vilastromoz; strangers say the Malefic Viper; Order members use deference; Jake, Phill and their circle say Villy; Saelira, Tonken and sometimes Phill say Vilas; Aven says Papa.
- Spelling standardised to **Vilastromoz** in ASCENDANT's non-source files. "Step-father" means Tonken (father-in-law), confirmed by the owner.
**Targets:** `01`, `07a`, `08`, the Villy current sheet, and the spelling fix in `01`, `02`, `03`, `04`, `05`, `06`, `07b`, `09`, `10`, the character sheets and system profiles, and three reference files. Checkpoint `ALT-CP-20261112-050` retained; next checkpoint sequence `051`.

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
