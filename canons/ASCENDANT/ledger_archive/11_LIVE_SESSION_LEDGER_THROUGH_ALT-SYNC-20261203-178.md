# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261203-087`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261203-178` (`PARTIAL — TX-ASC-20261203-001..070 promoted; TX-ASC-20261202-024..033 earlier; GAP-ASC-20261202-001 resolved; the 103 lost replies and older provenance remain unresolved`)
- Next checkpoint sequence: `088`
- Pending/PARTIAL ASCENDANT checkpoints: 1 source-incomplete late-evening entry remains PENDING; safe sourced deltas promoted. Earlier partial provenance remains open. **Only resume point: `ALT-CP-20261203-087` in `00_CURRENT_STATE.md`.** The sandbox gap `GAP-NONCANON-20261115-001` is partly resolved by `TX-ASC-20261116-001`–`-002`; 23 replies remain missing (`GAP-ASC-20261116-001`); 103 more are missing from the 1 Dec evening export (`GAP-ASC-20261201-001`).
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261202-175:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261202-175.md` (Git blob `6e3144ff0faa7029bd83c19778e40949dac70ebc`).
- **Verbatim ledger through ALT-SYNC-20261201-173:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261201-173.md` (Git blob `b51a75642a3d0cf82acd575ad768f4cac84f4501`).
- **Verbatim ledger through ALT-SYNC-20261130-171:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-171.md` (Git blob `918649eeec465037a2e24e369e2f8c44b9470023`).
- **Verbatim ledger through ALT-SYNC-20261130-170:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-170.md` (Git blob `4859abb51b2e4936eeaa6f6a8e92ada956619543`).
- **Verbatim ledger through ALT-SYNC-20261129-169:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261129-169.md` (Git blob `06a859656dfa1744585ed36f9b944202df618d94`).
- **Verbatim ledger through ALT-SYNC-20261201-172:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261201-172.md` (Git blob `3f7f23528e2e719224d074a4203a4b400d35b7e9`); it holds the full `ALT-CP-20261201-081` and `ALT-SYNC-20261201-172` entries.
- **Verbatim ledger through ALT-SYNC-20261128-168:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261128-168.md` (Git blob `1c7ffe040764f09032cf60b53ca4e74a885a78a5`).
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

## Rotated records (3 Nov – 2 Dec), one line per verbatim archive
All sections below were moved verbatim to `ledger_archive/`; checkpoint entries marked historical are not resume points.

- (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-119`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`)
- (`ALT-INDEX-20261113-021` through `ALT-SYNC-20261114-130`) (kept in the full ledger archives; superseded)
- ALT-CP-20261114-053 — Chess siege about to begin (historical, not a resume point) (kept in the full ledger archives; superseded)
- (`ALT-SYNC-20261114-131` through `ALT-CANON-20261115-139`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`)
- (`ALT-INDEX-20261115-025` through `ALT-SYNC-20261116-141`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261116-141.md` (Git blob `89990d7a0efae1d0a64dd760c365be50df3e2c6a`)
- (`ALT-INDEX-20261117-027` through `ALT-SYNC-20261118-146`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261118-146.md` (Git blob `a1ee0be0036ae15f1c199db75703f9cb2afd98a7`)
- (`ALT-INDEX-20261118-030` through `ALT-SYNC-20261120-149`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261120-149.md` (Git blob `8ab1844c6fe180b644efec130c3704ad97b51c23`)
- (`ALT-INDEX-20261121-033` through `ALT-SYNC-20261122-154`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261122-154.md` (Git blob `9203857a60630f9cdd99a65028de2e814d620375`)
- (`ALT-INDEX-20261123-037` through `ALT-INDEX-20261124-039`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-INDEX-20261124-039.md` (Git blob `c811fef854cc973c2983e8e498e21bc09269eb64`)
- (`ALT-CP-20261124-071` through `ALT-SYNC-20261125-164`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261125-164.md` (Git blob `5a862e998be22d4e522e77a729f8602048425922`)
- (`ALT-INDEX-20261126-042` through `ALT-SYNC-20261127-167`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261127-167.md` (Git blob `360f61b5c241997e489277bb3527cac56bfc8a6d`)
- (`ALT-INDEX-20261128-045` through `ALT-SYNC-20261128-168`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261128-168.md` (Git blob `1c7ffe040764f09032cf60b53ca4e74a885a78a5`)
- (`ALT-INDEX-20261129-046` through `ALT-SYNC-20261129-169`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261129-169.md` (Git blob `06a859656dfa1744585ed36f9b944202df618d94`)
- (`ALT-INDEX-20261130-047` through `ALT-SYNC-20261130-170`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-170.md` (Git blob `4859abb51b2e4936eeaa6f6a8e92ada956619543`)
- (`ALT-INDEX-20261130-048` through `ALT-SYNC-20261130-171`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261130-171.md` (Git blob `918649eeec465037a2e24e369e2f8c44b9470023`)
- ALT-CP-20261201-081 — A Valhal restaurant; the family lunch (historical, not a resume point) (kept in the full ledger archives; superseded)
- ALT-SYNC-20261201-172 — Export "Test connection" (1 Dec) (historical) (kept in the full ledger archives; superseded)
- (`ALT-INDEX-20261128-045` and `ALT-INDEX-20261201-049`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261128-168.md` (Git blob `3f7f23528e2e719224d074a4203a4b400d35b7e9`)
- (`ALT-INDEX-20261201-050` through `ALT-SYNC-20261201-173`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261201-173.md` (Git blob `b51a75642a3d0cf82acd575ad768f4cac84f4501`)
- (`ALT-INDEX-20261202-051` through `ALT-SYNC-20261202-175`) → `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261202-175.md` (Git blob `6e3144ff0faa7029bd83c19778e40949dac70ebc`)

## ALT-INDEX-20261202-052 — The Order tavern drinking games, the cubes and the Willowmere morning (exact source)
**Status:** MERGED by `ALT-SYNC-20261202-176`.
**Source:** `TX-ASC-20261202-024`..`-033` (536 msgs; the live captures `TX-ASC-20261202-021`..`-023` (CAP 180–182) overlap it; callbacks 395–399). `EXP-ASC-0356`..`0363`; no fights. This export **resolves `GAP-ASC-20261202-001`** (the earlier drinking-game exchanges and the rich-card replies are now in the exact text).
- [corrections] Owner: the previous endpoint sentence was wrong (the pen scene, not a different spot); the "Two truths" answers are revealed only after every guess (the reveal must wait); a drinking game was a mana-lights test, never-have-I-ever and two truths.
- [facts, from the exact source] Phill, in the games: stabbed a best friend by about 1 mm pre-System after a dare (true); has more Divine rarity skills than any other rarity (true); his first kiss was **not** with a male friend (the lie); a partner once changed names and he used the old one once; he was thought intimidating pre-System while baking scones in an apron; Stab was the first person he proposed to (true); he did **not** walk past Pew's desk on a business trip (the lie); he still has the first arrow Jake hit him with, in his workshop, and his proudest project was made by his apprentice Aven; Pew wrote romantic poetry pre-System; Plan and Bonk's courtship (her attraction to his directness); Mix's Order folklore; Bonk's axes-versus-everything essay and Phill's red-pen rebuttal.
- [items] Risk-o-meter and Adventure cubes (a six-cube network and a group review); the System's reply to a supervisor query: no verified suitable candidate, individual accountability; PAY-008 (12,480 MC); the Divine jug with Common water (already promoted by `ALT-SYNC-20261202-175`).
- [Academy] Make Make's token screen: **24,990 Academy Credits (AC)**; Foundations of Potion Brewing (12:00) booked for 10 AC; the teaching consultation is at 10:00; inner-member lesson and service catalogues (indicative, new).

## ALT-CP-20261203-085 — Willowmere's breakfast
**Status:** MERGED by `ALT-SYNC-20261202-176`. Endpoint: `TX-ASC-20261202-033` msg 0048 (Phill – Umbra's turn). **The only resume point.** `ALT-CP-20261202-084` is historical.
**Bodies at this checkpoint (focus first):** Phill – Umbra `TX-ASC-20261202-033` 0048 (focus); Phill – Bill `TX-ASC-20261130-051` 0034; Phill – gate guards `TX-ASC-20261130-018` 0003; Phill – Halvard `TX-ASC-20261130-002` 0006; Phill – Valhal `TX-ASC-20261126-020` 0062; Phill – Duskleaf `TX-ASC-20261126-017` 0012; Phill – temporal alchemy `TX-ASC-20261126-017` 0032; Phill – Minaga `TX-ASC-20261126-013` 0020; Phill – Caleb `TX-ASC-20261126-012` 0038; Phill – Mira and Art `TX-ASC-20261125-038` 0004; Phill – Eve `TX-ASC-20261125-039` 0004; Phill – Library `TX-ASC-20261126-016` 0022; Phill – Tonken and Wardens `TX-ASC-20261125-037` 0002.
**Merges and losses:** none recorded. 413 bodies, 491,520 threads.

## ALT-SYNC-20261202-176 — Export "Pathweave Connection Status" (2 Dec, night)
**Status:** PARTIAL. Next sequence `086`. Promoted into `00`, `01`, `03`, `04`, `05`, `09`, `10`, the Phill and Umbra sheets and the registry; the PENDING entry for `GAP-ASC-20261202-001` is resolved. **Still PARTIAL:** `GAP-ASC-20261201-001` (the 103 lost replies) and older provenance gaps.
**Present:** Phill, Umbra, Jake, Villy, Valdemar and Gudrun.
**Resume:** Willowmere's breakfast; see `00_CURRENT_STATE.md` for the roster (491,520 threads, 413 bodies) and the exact endpoint.

## ALT-INDEX-20261203-053 — School export: the Academy, ISA-000005 and the Genesis institutions (exact source)
**Status:** MERGED by `ALT-SYNC-20261203-177`.
**Source:** `TX-ASC-20261203-001`..`-040` (854 msgs; callbacks 400–414; `EXP-ASC-0364`..`0395`; no fights). **Story order (owner-confirmed):** `-001` 0005 → `-040` 0010, then `-001` 0001–0004.
- [Academy] Phill gave Umbra, Jake and Villy 4,000 AC each; Jakeism and the Council of Dissent (Jake, Valdemar; letters to Hall Master Viridia); the joint teaching consultation (Foundation 800 AC, Advanced 2,400 AC, 80% instructor share) and the mana theory representative's [Harmonic Dominion of Mana] to [Symphony of Divergent Mana] (Sacred) evolution; the Lockhart-style speech; the Foundations of Potion Brewing class; Duskleaf; Maze Maze (a D-grade Minaga clone, found by a Library body) passes the Order's exam at the minimum (800 AC Foundation tuition sent) and moves into Willowmere, with the Maze Walker interface and a navigation-bloodline idea.
- [System] ISA-000005 accepted: 250 quadrillion MC; Minaga's remediation 640tn MC; population and restoration findings; 12th Transcendence [The Principle That Becomes Reality]; Continuity Nexus and Genesis Foundry licences and tariffs; Restoration Trust, Genesis Programme and IERC endowments; [Convergence of Genesis and Continuity]; Genesis Holdings (GH-001, 1 sextillion MC); [Foundation of Autonomous Enterprise]; founder's licence GH-L001 (proposed).
- [limits] The licences, endowments and earnings are in-session System figures; no GitHub-synced canon beyond this promotion. Sapient restoration remains subject to consent.

## ALT-CP-20261203-086 — Willowmere, Genesis Holdings founded
**Status:** MERGED by `ALT-SYNC-20261203-177`. Endpoint: `TX-ASC-20261203-001` msg 0004. Superseded by `ALT-CP-20261203-087`; historical.
**Bodies at this checkpoint (focus first):** Phill – Umbra `TX-ASC-20261203-001` 0004 (focus); Phill – Library `TX-ASC-20261203-011` 0052 (Duskleaf and the Minaga errand); all other bodies unchanged from `ALT-CP-20261203-085`.
**Merges and losses:** none recorded. 413 bodies, 491,520 threads.

## ALT-SYNC-20261203-177 — Export "School" (3 Dec)
**Status:** PARTIAL. Next sequence `087`. Promoted into `00`, the registry and `finances/` (System earnings merged into PT-MC; Genesis Holdings has its own file `finances/11_GENESIS_HOLDINGS.md`). **Still PARTIAL:** `GAP-ASC-20261201-001` (the 103 lost replies) and older provenance gaps.
**Present:** Phill, Umbra, Jake, Villy, Valdemar and Gudrun; Maze Maze waits.
**Resume:** Willowmere; see `00_CURRENT_STATE.md`.

## ALT-INDEX-20261203-054 — School export 2: Genesis Holdings' industrial base and the System implementation reviews (exact source)
**Status:** MERGED by `ALT-SYNC-20261203-178`.
**Source:** `TX-ASC-20261203-041`..`-070` (82 msgs; callbacks 415–425; `EXP-ASC-0396`..`0425`; no fights). Continues after `-001` msg 0004.
- [Genesis Holdings] GH-L001 ratified; [Covenant of Foundational Enterprise]; 160 instances; Genesis Prime (100bn km², 40,000 facilities, 11,000 active); Strategy C; [Genesis Crucible] I–III (1,000 deployed), [Genesis Artificer] (2,000 deployed); catalogue GH-CAT-001 approved and validated (GH-V002); expenditure 32 + 120 + 45 + 485 + 110 = 792 trillion MC; no sales.
- [Vex Inc] GH-VEX-001/-002 consolidated into GH-VEX-SP001; Genesis approved; submitted to Eve, Aeon and Morenaga; unratified, no replies.
- [System] GC-V001 settlement 13.56tn MC; ISA-000006 accepted (80 quadrillion MC); IIR-000001..000012 (liability reconciliation 235.64bn individuals; 100 qn reserve; 20.4 qn undisputed compensation earmarked, offers to 48.92bn; 7.2bn verified achievements, 6.04bn offers; Right to Restorative Choice; delegation; exception-only notifications); IERC, Trust and Programme appointment procedures opened (no one appointed); CN-V043 reunion proposed.
- [limits] All figures are in-session and unsynchronised with GitHub; prices, throughput and assessment results are provisional or extrapolated.

## ALT-CP-20261203-087 — Willowmere, the Auditor's interface
**Status:** MERGED by `ALT-SYNC-20261203-178`. Endpoint: `TX-ASC-20261203-070` msg 0006 (Phill – Umbra's turn). **The only resume point.** `ALT-CP-20261203-086` is historical.
**Bodies at this checkpoint (focus first):** Phill – Umbra `TX-ASC-20261203-070` 0006 (focus); Phill – Library `TX-ASC-20261203-011` 0052; all other bodies unchanged from `ALT-CP-20261203-086`.
**Merges and losses:** none recorded. 413 bodies, 491,520 threads.

## ALT-SYNC-20261203-178 — Export "School" part 2 (3 Dec)
**Status:** PARTIAL. Next sequence `088`. Promoted into `00`, the registry, `finances/` (PT-MC +80 quadrillion MC and +13.56 trillion MC; Genesis Holdings journal) and the Phill stat sheet note. **Still PARTIAL:** `GAP-ASC-20261201-001` (the 103 lost replies) and older provenance gaps.
**Present:** Phill, Umbra, Jake, Villy, Valdemar and Gudrun; Maze Maze waits.
**Resume:** Willowmere; see `00_CURRENT_STATE.md`.
