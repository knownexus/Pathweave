# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261119-063`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261119-148` (`PARTIAL — "Branch · Refresh completed" export indexed; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `064`
- Pending/PARTIAL ASCENDANT checkpoints: `0` story deltas still awaiting promotion; earlier partial provenance remains open. **Only resume point: `ALT-CP-20261119-063` in `00_CURRENT_STATE.md`.** The sandbox gap `GAP-NONCANON-20261115-001` is partly resolved by `TX-ASC-20261116-001`–`-002`; 23 replies remain missing (`GAP-ASC-20261116-001`).
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261114-130:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`).
- **Verbatim ledger through ALT-SYNC-20261113-126:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`).
- **Verbatim ledger through ALT-SYNC-20261113-120:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`).
- **Verbatim ledger through ALT-SYNC-20261112-115:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`).
- **Verbatim ledger through ALT-SYNC-20261111-109:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`).
- **Verbatim ledger through ALT-SYNC-20261109-104:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`).
- **Verbatim ledger through ALT-SYNC-20261109-102:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-102.md` (Git blob `4b5cf6afb71484eb80558adc96831a128c0b3362`). Earlier archives are linked in that exact record; do not reconstruct missing provenance.
- **Verbatim ledger archive through ALT-SYNC-20261108-100:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261108-100.md` (exact Git blob `1aa550bc6613ae90406bd8910a8edf0ca0c12368`), containing the full MERGED record and all pre-rotation sections. Older archive pointers preserved therein.
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (all archives are listed above).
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
**Status:** HISTORICAL — superseded for resumption; provenance still UNKNOWN (open). Not a resume point. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034 (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-119`)
The exact bodies of `ALT-INDEX-20261112-020` through `ALT-SYNC-20261112-119` (CP050; callbacks 210–216; owner rulings on Umbra's ethics, Vex icons and Villy's names) are preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`). Earlier rotated records are in the archives it links. All were MERGED or PARTIAL with every safe fact merged.

## Rotated MERGED and safe-PARTIAL records (`ALT-INDEX-20261113-021` through `ALT-SYNC-20261114-130`)
Their exact bodies are preserved verbatim in two archives:
- `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md`: `ALT-INDEX-20261113-021` to `ALT-SYNC-20261113-126`. Covers CAP 118–120, the depot, Steve and the vault (`ALT-CP-20261113-051`), the time trial and the robot (`ALT-CP-20261113-052`), the resume-point hygiene passes `-122`–`-124`, the stat-sheet consolidation `-125` and the skills reference `-126`.
- `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`: `ALT-INDEX-20261114-023` to `ALT-SYNC-20261114-130`. Covers CAP 121 and the "Automaton Targets Valdemar" export (SYNC127), the chess-siege owner rulings (SYNC128–129, including the new `07a` §25 on proportionate consent), and the Present-line fix (SYNC130).

Checkpoints `ALT-CP-20261113-051` and `-052` are historical, not resume points. No siege decisions remain open.

## ALT-CP-20261114-053 — Chess siege about to begin (historical, not a resume point)
**Status:** MERGED by `ALT-SYNC-20261114-127`. Endpoint: `TX-ASC-20261114-025` msg 0014. Superseded by `ALT-CP-20261115-054`.

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261114-131` through `ALT-CANON-20261115-139`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Covers the Adam entry and startup slimming (SYNC131–132), the voice-block passes (SYNC133–137), the "Pathweave Status Update" sync (INDEX024, CP054, SYNC138) and the owner-promoted sandbox import (CP055/CANON139). All were MERGED or PARTIAL with every safe fact merged; CP054 and CP055 are historical, not resume points.

## ALT-INDEX-20261115-025 — "Pathweave status" export and the promoted sandbox
**Status:** MERGED by `ALT-SYNC-20261116-140`.
**Sources:**
- **The export:** owner export 2026-11-15T23:58Z (`TX-ASC-20261115-021`–`-030`, 235 msgs, 10 parts; callbacks 243–246).
- **The sandbox:** the owner's export of the promoted sandbox (`TX-ASC-20261116-001`–`-002`, 61 msgs; callback 242).
- **Repair:** the owner-supplied reply `TX-ASC-20261116-003`.

**Overlap:**
- CAP 125–135 (`TX-ASC-20261115-010`–`-020`) are contained in the export. CAP 128 (`-013`) also supplies the two replies missing after `-024` 0005–0006 (`GAP-ASC-20261115-002`).
- CAP 124 (`-009`) equals sandbox `-002` 0040–0041.
- **CAP 122–123 (`-007`–`-008`) are a discarded branch (owner): never happened.**

**Gaps:**
- `-022` after 0015: repaired by `-003` (`GAP-ASC-20261115-001`).
- The sandbox lacks 23 replies (`GAP-ASC-20261116-001`).

- [owner OOC] Fox icons for everyone (`-024` 0007, `-028` 0011). Re-ground on Vale and Phill (`-027` 0003). Retcon: 1:1 time dilation while away (`-028` 0009). Re-ground on the "trainee thing" (`-030` 0019). Art isn't disguised (`-030` 0023). In-chat rulings for SYNC140 are in `08`.
- [index] `EXP-ASC-0200`–`0205`; `EXP-ASC-0199` updated (Shadow Caleb). No fights.

## ALT-CP-20261116-056 — Art told; the library; about to find Umbra (historical, not a resume point)
**Status:** MERGED by `ALT-SYNC-20261116-140`. Endpoint: `TX-ASC-20261115-030` msg 0024.

## ALT-SYNC-20261116-140 — "Pathweave status" export, sandbox source and owner rulings
**Status:** PARTIAL (merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `07` (rule 19 note; Covenant holders), `07b`, `08`; `reference/Current_State_Background.md`; the Nessa cover record.
- **Character files:** the voice block (Art), and the Art, Umbra, Phill, Villy and Caleb sheets.
- **Callbacks** `242`–`246`.
- **Indexes:** `reference/EXPERIMENT_INDEX.md` (`0200`–`0205`) and its list.
- **Transcripts:** gaps `GAP-ASC-20261115-001`/`-002`/`20261116-001`; `transcripts/packages.yaml` (all done; `-007`/`-008` marked `canon_status: discarded_branch`); a repair note in `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`.

New checkpoint `ALT-CP-20261116-056`; next checkpoint sequence `057`.
**Still open:** as `ALT-SYNC-20261115-138`, plus `GAP-ASC-20261116-001`. Semantic-index backlog: zero.

## ALT-INDEX-20261116-026 — Art and Umbra; groomswoman; archery range; Novi told; family chats; workshop; Aven's apprenticeship
**Status:** MERGED by `ALT-SYNC-20261116-141`.
**Sources:** `TX-ASC-20261116-006`–`-015` (319 msgs; callbacks 247–250); `TX-ASC-20261116-004`/`-005` (CAP 136/137).
**Overlap:** export 0005–0020 = CAP 136; 0022 = CAP 137 (an accidental duplicate boundary). Not re-indexed separately.
- [strays] Export 0001 (Tampermonkey) and the process chatter (0024–0025, 0030–0031, 0034–0035) are not story.
- [relationship] Art and Umbra spoke plainly; Art is a groomswoman; Phill will ask Jake to be best man. Novi told ("Dad"); cousins Adam and Aven met; parent-chat and family-chat.
- [family] Aven (10) is Phill's apprentice, "Team Phen", with a master-grade workshop; Phill funds Jake's experiments.
- [craft] Kestrel (first test passed), Gravedust (finished; with Umbra), Second Exit (prototype); memory slime. The Good Apron shown.
- [rulings] No more "N questions. Only N?" joke; counted questions only. The mana-upkeep figures were checked against the repo.
- [index] `EXP-ASC-0206`–`0209`. No fights.

## ALT-CP-20261116-057 — Phill's workshop; Aven's apprenticeship (historical, not a resume point)
**Status:** MERGED by `ALT-SYNC-20261116-141`. Endpoint: `TX-ASC-20261116-015` msg 0024.

## ALT-SYNC-20261116-141 — Export "Branch · Pathweave status update" and CAP 136/137
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `08`, `09`, `10_World_Glossary.md`.
- **Character files:** the Phill, Art, Umbra, Villy, Jake, Caleb and Valdemar sheets.
- **References:** `reference/Phill_Crafting_Projects.md`, `reference/Phill_Private_Library_and_Research_Facility.md`, and the provenance and knowledge-boundary maps.
- **Callbacks** `247`–`250`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (`0206`–`0209`) and its list.
- **Transcripts:** `transcripts/packages.yaml` (`TX-ASC-20261116-004`–`-015` done).

New checkpoint `ALT-CP-20261116-057`; next checkpoint sequence `058`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261117-027 — Jake on archery; Umbra's contract offer; the Valemont bit; reliable resurrection; "The Long Way Home"; Tonken reunited
**Status:** MERGED by `ALT-SYNC-20261117-142`.
**Sources:** `TX-ASC-20261117-002`–`-006` (144 msgs; callbacks 251–253); captures CAP 138–142 (`TX-ASC-20261116-016`–`-019`, `TX-ASC-20261117-001`).
**Overlap:** export 0005–about 0110 = CAP 138–142 (not separately indexed). New: about 0111–0144.
- [strays] Export 0001–0004 and 0008 (banners) are not story.
- [rulings] Aven has never seen Phill or Jake fight. The Valemont and Venn documents are a fictional bit; only the seventeen knives were real.
- [relationship] Umbra's real-contract conditions for Phill. Villy and Tonken reconciled over the news; Tonken reunited with Saelira and Aven.
- [mechanics] Phill's claim of a reliable true-soul hold (untested) and the rope demonstration `EXP-ASC-0210`.
- [index] `EXP-ASC-0210`. No fights.

## ALT-CP-20261117-058 — Villy's memorial garden; Saelira and Aven reunited with Tonken
**Status:** MERGED by `ALT-SYNC-20261117-142`. Endpoint: `TX-ASC-20261117-006` msg 0024 (historical, not a resume point).

## ALT-SYNC-20261117-142 — Export "Pathweave Refresh" and CAP 138–142
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `06`, `07b`, `08`, `09`, `10_World_Glossary.md`.
- **Character files:** the Phill, Villy, Umbra, Jake and Caleb sheets.
- **References:** the provenance and knowledge-boundary maps.
- **Callbacks** `251`–`253`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (`0210`) and its list.
- **Transcripts:** `transcripts/packages.yaml` (`TX-ASC-20261116-016`–`-019` and `TX-ASC-20261117-001`–`-006` done).

New checkpoint `ALT-CP-20261117-058`; next checkpoint sequence `059`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-CP-20261117-059 — Villy's memorial garden; Tonken thanks Phill
**Status:** MERGED by `ALT-SYNC-20261117-143`. Endpoint: `TX-ASC-20261117-007` msg 0004 (historical, not a resume point).

## ALT-SYNC-20261117-143 — Follow-up export "Pathweave Refresh" (01:40Z) and CAP 143
**Status:** PARTIAL (all safe known facts merged; older items remain). **Overlap:** `-007` 0001–0003 = CAP 143 0015–0017; new: `-007` 0004. **Targets:** `00`, `01`, `03`, `04`, `05`, the Villy sheet, callback `254`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`-007`/`-008` done). No experiment or fight.
New checkpoint `ALT-CP-20261117-059`; next checkpoint sequence `060`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261117-028 — Tonken meets Phill; Dina; Aven's plant study; avatars and the isolated thread; back to the suite
**Status:** MERGED by `ALT-SYNC-20261117-144`.
**Sources:** `TX-ASC-20261117-015`–`-024` (261 msgs; callbacks 255–259); captures CAP 144–149 (`TX-ASC-20261117-009`–`-014`).
**Overlap:** export 0004–0082, 0117–0131 and 0141–0151 = CAP 144–149 (not separately indexed). New: the rest.
- [strays] Export 0001–0003 (banners) are not story.
- [relationship] Tonken and Phill; Saelira's half-sister and Dina; Phill's fatherhood stance; Umbra and Phill's discussed (not planned) child.
- [family] Aven's apprenticeship ladder; the anonymous-student idea; the suite as the family's home.
- [mechanics] Desolation as a scalpel (wind barrier); plant responses to mana and intent; Phill's mana consistency; the isolated thread.
- [rulings] Phill built the suite and knows it (owner correction); a retired "seventeen questions" joke slipped in (Villy, 0027).
- [index] `EXP-ASC-0211`–`0217`. No fights.

## ALT-CP-20261117-060 — The family's suite; Phill cooks; Villy comes into the kitchen
**Status:** MERGED by `ALT-SYNC-20261117-144`. Endpoint: `TX-ASC-20261117-024` msg 0027 (historical, not a resume point).

## ALT-SYNC-20261117-144 — Export "Refresh status update" and CAP 144–149
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `06`, `07b`, `08`, `09`, `10_World_Glossary.md`.
- **Character files:** the Phill, Villy and Jake Thayne sheets.
- **References:** `reference/Phill_Crafting_Projects.md`, and the provenance and knowledge-boundary maps.
- **Callbacks** `255`–`259`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (`0211`–`0217`) and its list.
- **Transcripts:** `transcripts/packages.yaml` (`TX-ASC-20261117-009`–`-024` done).

New checkpoint `ALT-CP-20261117-060`; next checkpoint sequence `061`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261118-029 — Lunch; Dina and Bobo; Crownbranch; Desolation to life; Vex and the nap; Filo question; the library door
**Status:** MERGED by `ALT-SYNC-20261118-145`.
**Sources:** `TX-ASC-20261118-015`–`-024` (193 msgs; callbacks 260–264); captures CAP 150–163 (`TX-ASC-20261118-001`–`-014`).
**Overlap:** export 0002–0186 = CAP 150–163 (not separately indexed). New: 0187–0193 plus gaps.
- [relationship] Dina meets Phill, Saelira and Aven; owner OOC: Dina begins to develop stronger feelings for Phill (Tonken notices); Phill is engaged.
- [item] [Crownbranch (Sacred)] given to Dina as caretaker (journal; the plant-and-open-pathways test proposed).
- [mechanics] Phill's affinities revealed to Dina; Desolation sphere converted to life mana; causal relocation of the table; guardian-bond thread model.
- [knowledge] Tonken and Dina don't know Filo; Villy's conditions; Aven doesn't know.
- [rulings] Saelira and Aven have met Mira (owner re-ground); Jake knows Phill's books; Minaga isn't a Primordial (owner OOC).
- [index] `EXP-ASC-0218`–`0221`. No fights.

## ALT-CP-20261118-061 — The library in Phill's private facility; Phill shows Tonken and Dina his book collection
**Status:** MERGED by `ALT-SYNC-20261118-145`. Endpoint: `TX-ASC-20261118-024` msg 0016 (historical, not a resume point).

## ALT-SYNC-20261118-145 — Export "Refresh successful" and CAP 150–163
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `08`, `09`, `10_World_Glossary.md`.
- **Character files:** the Phill and Dina sheets; the crafting record.
- **Callbacks** `260`–`264`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (`0218`–`0221`) and its list.
- **Transcripts:** `transcripts/packages.yaml` (`TX-ASC-20261118-001`–`-024` done).

New checkpoint `ALT-CP-20261118-061`; next checkpoint sequence `062`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-SYNC-20261118-146 — Resume-location wording aligned (no story change)
**Status:** PARTIAL (maintenance; older items remain). **Source:** owner report in chat (2026-11-18): the loader returned `SCENE_UNRESOLVED — Active Resume instruction location conflicts` on `[[start]]` after `-145`. Cause (same as `ALT-SYNC-20261113-124`): the Saved endpoint led with "**the library door**" while the Resume Location led with "**the library of Phill's private facility**".
- `00_CURRENT_STATE.md` now leads every location field with the same place: Saved endpoint "**the library** in Phill's private facility (300:1)", Location "the library in Phill's private facility (300:1)", and the Exact endpoint "(in the library; narration)". **Keep this pattern:** the same place name, first, in the Saved endpoint, the Resume Location and the Exact endpoint.
**Targets:** `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`. Checkpoint `ALT-CP-20261118-061` retained; next checkpoint sequence `062`.

## ALT-INDEX-20261118-030 — Library tour; Dina and Saelira hired; Vex Institute; the price test; the dome; Filo shown; workplace fraternisation
**Status:** MERGED by `ALT-SYNC-20261118-147`.
**Sources:** `TX-ASC-20261118-028`–`-047` (309 msgs; callbacks 265–270); captures CAP 164–166 (`TX-ASC-20261118-025`–`-027`).
**Overlap:** export 0004–0054 = CAP 164–166 (not separately indexed). New: the rest.
- [strays] Export 0001–0003 (banners) are not story.
- [rulings] Aeon Clok is not responsible for Nevermore (owner correction). Re-grounds on who knows which facilities and on the White Rainbell and the Umbral Lotus (owner).
- [business] Vex Institute for Applied Botany and Experimental Ecology (subsidiary of Vex Inc; S.H.I.T.S.); Dina (350/h, 24 h/week) and Saelira (500/h, 12 h/week) appointed; Tonken's executive offer (accepted in principle).
- [disclosure] Phill is Aeon's Chosen; 9 Transcendences (2 more in progress); the price test; Desolation of Connection and the rescue; the causal-backup arm; the timeout-box wager.
- [relationship] Dina and Phill: teasing, Vex-chat, her warmth explicit; Phill is engaged; open.
- [knowledge] Filo shown to Tonken and Dina; Aven doesn't know.
- [index] `EXP-ASC-0222`–`0226`. No fights.

## ALT-CP-20261118-062 — The hydroponics laboratory; Dina and Tonken hired; Filo shown
**Status:** MERGED by `ALT-SYNC-20261118-147`. Endpoint: `TX-ASC-20261118-047` msg 0015 (historical, not a resume point).

## ALT-SYNC-20261118-147 — Export "Refresh completed" and CAP 164–166
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:**
- **Canon:** `00`, `01`, `03`, `04`, `05`, `06`, `07b`, `08`, `09`, `10_World_Glossary.md`.
- **Character files:** the Phill, Dina and Villy sheets; `vex_inc/05`, `07` and `08`; the crafting record.
- **Callbacks** `265`–`270`; `12_TRANSCRIPT_INDEX.md`; repo `reference/EXPERIMENT_INDEX.md` (`0222`–`0226`) and its list.
- **Transcripts:** `transcripts/packages.yaml` (`TX-ASC-20261118-025`–`-047` done).

New checkpoint `ALT-CP-20261118-062`; next checkpoint sequence `063`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261119-031 — Phill tells his partners about Dina; the Botanist Bet
**Status:** MERGED by `ALT-SYNC-20261119-148`.
**Source:** `TX-ASC-20261119-001` (53 msgs; callback 271). No capture overlap; no fights or experiments.
- [relationship] Eve, Art, Artemis, Mira and Umbra support Phill exploring something casual with Dina, on stated conditions; Umbra wants a private talk and "talk before another engagement"; Mira's own future conversation is pending.
- [business] Art (Head of People) wants independent supervision for Dina before anything happens.
- [wager] The Botanist Bet (terms in callback 271); Dina doesn't know.
- [rulings] The retired "seventeen" joke slipped twice (Art, `-001` 0002 and 0036).

## ALT-CP-20261119-063 — The hydroponics laboratory; Phill has told his partners about Dina
**Status:** MERGED by `ALT-SYNC-20261119-148`. Endpoint: `TX-ASC-20261119-001` msg 0053. **The only resume point.**

## ALT-SYNC-20261119-148 — Export "Branch · Refresh completed" (19 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `03`, `05`, `08`, `09`, the Art, Umbra, Mira, Eve and Dina sheets, `vex_inc/08`, callback `271`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261119-001` done). New checkpoint `ALT-CP-20261119-063`; next checkpoint sequence `064`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.
