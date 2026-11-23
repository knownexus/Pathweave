# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261123-068`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261123-156` (`PARTIAL — current scene and skill evolutions reconciled; earlier literal transcript GAP-ASC-20261123-001 plus older provenance remain unresolved`)
- Next checkpoint sequence: `069`
- Pending/PARTIAL ASCENDANT checkpoints: `0` story deltas still awaiting promotion; earlier partial provenance remains open. **Only resume point: `ALT-CP-20261123-068` in `00_CURRENT_STATE.md`.** The sandbox gap `GAP-NONCANON-20261115-001` is partly resolved by `TX-ASC-20261116-001`–`-002`; 23 replies remain missing (`GAP-ASC-20261116-001`).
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

## Rotated MERGED records (`ALT-INDEX-20261115-025` through `ALT-SYNC-20261116-141`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261116-141.md` (Git blob `89990d7a0efae1d0a64dd760c365be50df3e2c6a`). Covers the promoted sandbox, Art and Umbra, the archery range, Novi told, Aven's apprenticeship and the 16 Nov export syncs.

## Rotated MERGED records (`ALT-INDEX-20261117-027` through `ALT-SYNC-20261118-146`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261118-146.md` (Git blob `a1ee0be0036ae15f1c199db75703f9cb2afd98a7`). Covers 17–18 Nov: Tonken reunited, Dina and Bobo, the library tour, checkpoints `ALT-CP-20261117-058`..`ALT-CP-20261118-061` and their syncs.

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
**Status:** MERGED by `ALT-SYNC-20261119-148`. Endpoint: `TX-ASC-20261119-001` msg 0053 (historical, not a resume point).

## ALT-SYNC-20261119-148 — Export "Branch · Refresh completed" (19 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `03`, `05`, `08`, `09`, the Art, Umbra, Mira, Eve and Dina sheets, `vex_inc/08`, callback `271`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261119-001` done). New checkpoint `ALT-CP-20261119-063`; next checkpoint sequence `064`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261120-032 — Airlock confession, Operation Pollination, [The Forged Origin], the Matron plan and the announcement
**Status:** MERGED by `ALT-SYNC-20261120-149`.
**Source:** `TX-ASC-20261120-001`..`-024` (356 msgs; callbacks 272–279). No capture overlap; no fights.
- [relationship] Phill and Dina state mutual interest (casual, partners aware); first kiss not yet depicted; Minaga's independent review ("Operation Pollination"); Art's interim arrangement awaits Dina's agreement.
- [mechanics] Transcendent [The Forged Origin] (tenth) and Unique Forged Bloodline [The Self-Sown Voice]; price collected from [Sovereign of the Hunt]; Bloodline Accords interpretation pending.
- [plan] Phill intends to demand the Lodestar Matron release Ell'Hakan's soul, else challenge her to the death; Jake accompanies.
- [relationship] Engagement announcement drafted with Umbra, no mention of the Matron plan.
- [rulings] Loader fault: "By Vex only" read as a person; wording removed.

## ALT-CP-20261120-064 — The library off Phill's private study; the engagement announcement
**Status:** MERGED by `ALT-SYNC-20261120-149`. Endpoint: `TX-ASC-20261120-024` msg 0018 (historical, not a resume point).

## ALT-SYNC-20261120-149 — Export "GitHub refresh summary" (20 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `02`, `03`, `04`, `05`, `07b`, `08`, `09`, `10`, the Phill, Dina, Umbra, Jake, Villy, Minaga and Art sheets, `vex_inc/08`, callbacks `272`–`279`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261120-001`..`-024` done). New checkpoint `ALT-CP-20261120-064`; next checkpoint sequence `065`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-INDEX-20261121-033 — The Lodestar Matron's death, [Godslayer], Yip's Records and the A-grade evolution
**Status:** MERGED by `ALT-SYNC-20261121-151`.
**Source:** `TX-ASC-20261121-001`..`-023` (262 msgs; callbacks 280–286). `FIGHT-ASC-0217`, `EXP-ASC-0232`.
- [fight] Phill killed the Lodestar Matron in her true body by binding agreement; Ell'Hakan's Truesoul to Jake for release.
- [mechanics] [Godslayer] (+25,000 flat and +150% to all nine attributes); Class 499, Race 425; Profession 499 via the Yip duplication.
- [mechanics] Perfect Evolution: Assassin of the Unseen Conclusion 500, Maker of Independent Foundations 500, Eidolon (A) 500; +5,940 attributes. Eidolon is known only to Phill.
- [rulings] Owner: Art's portrayal drifted into a Vex Inc policy department; no lore exists for A-grade, so rules are generated by inference.

## ALT-CP-20261121-065 — Phill's private study; the Matron is dead and Phill is A-grade
**Status:** MERGED by `ALT-SYNC-20261121-151`. Endpoint: `TX-ASC-20261121-023` msg 0009 (historical, not a resume point).

## ALT-SYNC-20261121-151 — Export "Kill a god" (21 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `02`, `03`, `04`, `05`, `06`, `07b`, `08`, `09`, `10`, the Phill, Jake, Villy, Umbra and Art sheets, callbacks `280`–`286`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261121-001`..`-023` done). New checkpoint `ALT-CP-20261121-065`; next checkpoint sequence `066`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-SYNC-20261121-152 — Stat reconciliation after the A-grade evolution (21 Nov)
**Status:** MERGED. Owner-requested; evolution numbers and rulings confirmed by the owner. **Targets:** `02` §1.2/A1–A4/§1.6, `reference/Phill_Stat_Sheet_History.md` (2 Nov block moved), `00_RESOURCE_SYSTEM_HOUSE_RULE.md`, the Phill sheet, `00`. Native 3,131,268; effective 3,191,485; 34,207 Free Points allocated to level out the stats; B-grade Class growth = Profession growth inverted (owner); racial skills carry over (owner).


## ALT-CANON-20261121-EIDOLON — Pure Eidolon appearance, sensations, voice and physical damage
**Status:** MERGED (explicit owner-approved OOC canon ruling; no story advancement). **Source:** current design conversation, two owner canonization instructions; four generated scenario descriptions (cathedral, coastline, forest stream, industrial hall) are visual references only. **Targets:** `02_Phill_Stat_Sheet.md`, `01_Character_Bible.md`, `07b_Mechanics_Reference.md`, `character_sheets/Phill_Character_Sheet.md`, `reference/Phill_Pure_Eidolon_Form.md`. Existing numerical mechanics, skills, knowledge boundaries and saved endpoint unchanged. No claim of transcript capture or gap repair.


## ALT-CANON-20261121-EIDOLON-FORMS — Named Eidolon configurations and filament manipulation
**Status:** MERGED (owner-approved OOC canon extension; no story advancement). **Source:** current design discussion, seven named labeled concept illustrations, owner instruction to update with new information and detailed descriptions. **Targets:** `02_Phill_Stat_Sheet.md`, `01_Character_Bible.md`, `07b_Mechanics_Reference.md`, `character_sheets/Phill_Character_Sheet.md`, `reference/Phill_Pure_Eidolon_Form.md`, `reference/Phill_Visual_Identity_Lock.md`, `reference/Character_Visual_Identity_Bible.md`. All seven named forms and qualitative connected-filament manipulation adopted; visual references described textually, biological identity preserved against artistic drift. No numerical mechanical changes, automatic character disclosures, or new saved endpoint; no claim of transcript capture or gap repair.

## ALT-INDEX-20261122-034 — The Eidolon revealed, the announcement plan, Eve and Nevermore, Elara Venn's party
**Status:** MERGED by `ALT-SYNC-20261122-154`.
**Source:** `TX-ASC-20261122-001`..`-020` (614 msgs; callbacks 287–294). `EXP-ASC-0233`..`0235`. No capture overlap; no fights.
- [mechanics] Phill is an Eidolon with named postures; 491,520 threads (owner-stated); filament clothing tested to about 2.5 km.
- [relationship] The engagement announcement is tomorrow (live, garden reception, Elf Phill); Novi told and will stand beside them.
- [relationship] Phill and Eve date in Nevermore: shared awareness (0.10% to 10%+), architecture redesign, dungeon-notification pranks.
- [business] Elara Venn's party received the Hearthhold Pavilion; Vex Inc job offers; a D-grade longsword to Garran.
- [rulings] Owner: Novi's visual is the approved comparison, not Umbra's face; Nevermore is a party dungeon; Bobo is armour; Art's emoji is 🏹.

## ALT-CP-20261122-066 — Nevermore; Phill and Eve redesign their architectures
**Status:** MERGED by `ALT-SYNC-20261122-154`. Endpoint: `TX-ASC-20261122-020` msg 0028 (historical, not a resume point).

## ALT-SYNC-20261122-154 — Export "Refresh successful" (22 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `02`, `03`, `04`, `05`, `08`, `09`, `10`, the Phill, Eve, Umbra, Art, Jake, Villy and Aeon sheets, `vex_inc/08`, callbacks `287`–`294`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261122-001`..`-020` done). New checkpoint `ALT-CP-20261122-066`; next checkpoint sequence `067`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-CANON-20261122-EIDOLON-NON-EUCLIDEAN — Seven non-Euclidean Eidolon configurations and Unending Procession
**Status:** MERGED (explicit owner-approved OOC canon addition; no story advancement). **Source:** approved six impossible-geometry form proposals and owner's selected arthropod-like cosmic-horror illustration, followed by instruction to add The Unending Procession alongside the six. **Targets:** `reference/Phill_Pure_Eidolon_Form.md`, `02_Phill_Stat_Sheet.md`, `01_Character_Bible.md`, `07b_Mechanics_Reference.md`, `character_sheets/Phill_Character_Sheet.md`, `reference/Phill_Visual_Identity_Lock.md`, `reference/Character_Visual_Identity_Bible.md`. The image itself is not persisted to GitHub; its faithful full textual design lock is. Names and morphological presentation are canon; no independent System transformations, numbers, spatial powers, compulsory fear, extra bodies or changed save endpoint. No claim of new transcript capture.

## ALT-INDEX-20261122-035 — Phill's new cognitive architecture; saving Eve; the non-Euclidean demo begins
**Status:** MERGED by `ALT-SYNC-20261122-155`.
**Source:** `TX-ASC-20261122-021`..`-030` (125 msgs; callbacks 295–297). `EXP-ASC-0236`, `0237`.
- [mechanics] Phill's thread coordination replaced by an independent dependency-aware architecture; 491,520 threads; rollback by Eve's interface and a save state.
- [mechanics] Eve's causal state saved with an independent restoration reference she controls; an isolated Nevermore subsystem upgraded.
- [mechanics] Truly non-Euclidean and monstrous forms (owner canon `ALT-CANON-20261122-EIDOLON-NON-EUCLIDEAN`).

## ALT-CP-20261122-067 — Phill's private study; heading to the training hall
**Status:** MERGED by `ALT-SYNC-20261122-155`. Endpoint: `TX-ASC-20261122-030` msg 0014. **The only resume point.**

## ALT-SYNC-20261122-155 — Export "Refresh Scene State" (22 Nov, evening)
**Status:** PARTIAL (all safe known facts merged; older items remain). **Targets:** `00`, `01`, `02`, `03`, `04`, `05`, `08`, `09`, `10`, the Phill and Eve sheets, `skill_sheets/Phill_Cognitive_Architecture.md`, callbacks `295`–`297`, `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml` (`TX-ASC-20261122-021`..`-030` done). New checkpoint `ALT-CP-20261122-067`; next checkpoint sequence `068`.
**Still open:** as `ALT-SYNC-20261116-140`. Semantic-index backlog: zero.

## ALT-CANON-20261122-THOUSANDFOLD — A true distributed Truesoul
**Status:** MERGED for the expressly owner-approved Bloodline mechanics and price ruling by this canon operation; the ongoing Wyrmgod-spar transcript tail and scene save-state remain **uncaptured/unsaved** and must not be treated as a checkpoint or sync. **Source:** current conversation owner OOC: "Yes, make this canon and the created bloodline", following explicit definition of equally authentic avatars, local assigned cognitive threads retained until physical reunion, and no privileged original. **Targets:** `02_Phill_Stat_Sheet.md` §1.3/§1.7, `07b_Mechanics_Reference.md`, `08_Retcons_and_Corrections.md`, `11_LIVE_SESSION_LEDGER.md`.
- [Bloodline] [The Thousandfold Soul] — Unique Forged Bloodline, the actual created Bloodline; one distributed Truesoul in multiple fully real manifestations, no original/secondary distinction, no distinct identities or copied Records. Each body takes locally resident threads from Phill's one existing total (491,520 comfortable); only actual physical reunification can return them to another body. Experiences integrate upon reunion, not automatic distant telepathy. No free resource/stat/equipment duplication, no automatic healing or guaranteed immortality; existing Divine avatar skill remains unchanged.
- [Transcendence] [The Forged Origin] price altered for this and subsequent uses: sufficiently earned knowledge is the price; its inherent Records form the forge without being consumed. The former Bloodline potential/adaptation-Record sacrifice is severed and redirected. The earlier first successful forged Bloodline [The Self-Sown Voice] payment remains historical and paid.
- [Corrections] Rejected/proposed [The Sovereign Crucible] and [The Desolation That Breathes] were not real acquired Bloodlines. No change to saved endpoint, levels or stat values. Four separately narrated skill evolutions and other live-fight events remain outside this narrow owner-requested maintenance write.

## ALT-CP-20261123-068 — Unending Procession vs. the Wyrmgod
**Status:** MERGED for safe known scene/mechanics by `ALT-SYNC-20261123-156`; **literal earlier transcript PARTIAL**. Source current visible session, with only late OOC approval tail in verified `CAP-ASC-20261123-000169`; missing preceding exact turns `GAP-ASC-20261123-001`. **Targets:** `00`, `01`, `02`, `04`, `05`, `07b`, `08`, character and skill mirrors, ledger, GAP.
- [Scene] Phill demonstrated the 400m Unending Procession and began an A-grade-restricted spar against dragon-form Wyrmgod in the expanded training hall. Both damaged, the dragon remains inside a constriction; no victor, surrender or end. The older C-grade pressure training supplies a contrast with stronger A-grade control, not absolute supremacy over primordial soul depth. Observers may see the combat but do not automatically know the new Bloodline or private skill names.
- [Skills] Four skill evolutions: [The Hunt Answers All Opposition] (Transcendent), [The Unbroken War of a Thousand Fangs], [Fangs of the Ruined Foundation], [Arrows of the Unmaking Horizon] (Sacred). Four earlier skills are superseded; Transcendence count still 10; no stat/level/equipment changes.
- [Bloodline] Already owner-canonized `ALT-CANON-20261122-THOUSANDFOLD`: [The Thousandfold Soul] (Unique Forged), one Truesoul in multiple equal bodies with physically partitioned/reunited cognitive threads; none split during fight. [The Forged Origin]'s required knowledge-borne Records supply a nonconsumed forging price, not a new potential sacrifice.

## ALT-SYNC-20261123-156 — live Wyrmgod spar and four skill evolutions
**Status:** PARTIAL only for literal provenance (all currently known safe story/mechanical facts promoted). **Checkpoint:** `ALT-CP-20261123-068` (next sequence 069). **Capture:** `CAP-ASC-20261123-000169` (late OOC approval and sync only). **New unresolved GAP:** `GAP-ASC-20261123-001`, missing preceding exact fight and OOC skill-forging dialogue. Older partial/provenance gaps including `GAP-ASC-20261116-001` remain. Do not claim a complete transcript import, completed fight or avatar demonstration. Transcript semantic-index backlog not drained or declared empty.

## ALT-CANON-20261123-CONVERGENCE-ASPECT — The Convergence Aspect owner-selected visual combat design
**Status:** MERGED by explicit owner OOC instruction to add the regenerated image and prior detailed design to the project repo. **Sources:** this conversation's image `the_convergence_aspect_in_ruins.png` and the immediately preceding anatomical description. **Files:** new `reference/Phill_Convergence_Aspect.md`, thumbnail `reference/visual_assets/Phill_Convergence_Aspect_reference_256.webp` (256×144, authentic downsample; source-resolution image not stored), plus updated `reference/Phill_Pure_Eidolon_Form.md`, `02_Phill_Stat_Sheet.md`, `01_Character_Bible.md`, `07b_Mechanics_Reference.md`, `character_sheets/Phill_Character_Sheet.md`, `reference/Phill_Visual_Identity_Lock.md`, `reference/Character_Visual_Identity_Bible.md`. **Scope:** one available pure Eidolon combat morphology; preserves actual [Troublebug], paired swords and skill prerequisites, no bonus or skill creation. **Scene:** no change to saved Wyrmgod spar, no in-story form change or witness knowledge, no claimed transcript capture.

## ALT-CANON-20261123-CONVERGENCE-IMAGE
**Status:** MERGED (owner, 23 Nov). Convergence Aspect thumbnail regenerated from the owner's revised image; hashes in `reference/Phill_Convergence_Aspect.md`. No mechanical change.

## ALT-CANON-20261123-CONVERGENCE-VOICE — Convergence Aspect harmonic voice refinement
**Status:** MERGED; **owner's explicit OOC instruction:** "agreed, add them" after the specific proposed Convergence Aspect vocal design. **Facts merged:** familiar Phill masculine voice/accent/emotional inflections, slightly deeper richer tone; quiet precisely aligned harmonics that become unusually clear in concentration; nexus-centred bodily resonance independent of mouth, breathing and combat motion; controlled emotional variants (banter, laughter, focus, anger, affection, whisper, shouting, humming). **Targets:** `reference/Phill_Convergence_Aspect.md`, `reference/Phill_Pure_Eidolon_Form.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `character_sheets/Phill_Character_Sheet.md`, `reference/Phill_Visual_Identity_Lock.md`, `07b_Mechanics_Reference.md`. **No** System ability, acoustic compulsion, sonic attack, forced emotion, changed attributes, new in-character disclosure, enacted form change or save-state update. This is an OOC visual/portrayal canon amendment, not a transcript capture or checkpoint.
