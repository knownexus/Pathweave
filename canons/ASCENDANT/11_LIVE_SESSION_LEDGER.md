# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261128-077`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261128-168` (`PARTIAL — TX-ASC-20261128-001..020 indexed; older provenance remains unresolved`)
- Next checkpoint sequence: `078`
- Pending/PARTIAL ASCENDANT checkpoints: `0` checkpointed story deltas still awaiting promotion; **`ALT-INDEX-20261129-046` (the story after `ALT-CP-20261128-077`, from the 29 Nov export) is PENDING**; earlier partial provenance remains open. **Only resume point: `ALT-CP-20261123-068` in `00_CURRENT_STATE.md`.** The sandbox gap `GAP-NONCANON-20261115-001` is partly resolved by `TX-ASC-20261116-001`–`-002`; 23 replies remain missing (`GAP-ASC-20261116-001`).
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

## Rotated MERGED records (`ALT-INDEX-20261118-030` through `ALT-SYNC-20261120-149`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261120-149.md` (Git blob `8ab1844c6fe180b644efec130c3704ad97b51c23`). Covers 18–20 Nov: the library tour and hiring, the partners and the Botanist Bet, Operation Pollination and [The Forged Origin].

## Rotated MERGED records (`ALT-INDEX-20261121-033` through `ALT-SYNC-20261122-154`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261122-154.md` (Git blob `9203857a60630f9cdd99a65028de2e814d620375`). Covers 21–22 Nov: the Matron's death, [Godslayer], the A-grade evolution, the stat reconciliation, the Eidolon forms, Nevermore and Elara Venn's party.

## Rotated MERGED records (`ALT-INDEX-20261123-037` through `ALT-INDEX-20261124-039`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-INDEX-20261124-039.md` (Git blob `c811fef854cc973c2983e8e498e21bc09269eb64`). Covers 23–24 Nov: the Wyrmgod, Jake and Valdemar fights, the shared-awareness rulings, Eidolic Arcana, Minaga's investigation, Jake's B-grade evolution, the family domain and the Wardens.

## Rotated MERGED records (`ALT-CP-20261124-071` through `ALT-SYNC-20261125-164`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261125-164.md` (Git blob `5a862e998be22d4e522e77a729f8602048425922`). Covers 24–25 Nov: the dress shop with Art, the Valhal faction and Bill, the Vanguard demonstration, Hilda, the engagement eve, VASC, the scene and body registry and the location corrections.

## Rotated MERGED records (`ALT-INDEX-20261126-042` through `ALT-SYNC-20261127-167`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261127-167.md` (Git blob `360f61b5c241997e489277bb3527cac56bfc8a6d`). Covers 26–27 Nov: Sovereignty of Choice, the eleventh Transcendence, Caleb's Bloodline, the engagement announcement and delegations, the attempt on Phill, Bill's lessons and Elowen's covenant.

## ALT-INDEX-20261128-045 — Liar's Hand, Bill and Hilda, the family evening, the Multiversal Games and the gate bet
**Status:** MERGED by `ALT-SYNC-20261128-168`.
**Source:** `TX-ASC-20261127-033` (live capture `CAP-ASC-20261127-000171`) and `TX-ASC-20261128-001`..`-020` (1,132 msgs; callbacks 338–342). `FIGHT-ASC-0228`..`0230`, `EXP-ASC-0274`..`0278`.
- [relationships] The team learns Bill and Hilda are together; Hilda sees the Matron fight and Phill's strength.
- [mechanics] Beneficial Authority changes without resistance are allowed (Erik's Identify); causally actualisable existential transposition; the title [A Feast Beyond One's Grade].
- [world] The System accepts "The Multiversal Games" (not yet announced); a cross-academy tournament idea; absence-alchemy.
- [bodies] Two 2,048-thread gate bodies; Phill – Valhal now 192,828 (inferred).
- [rulings] Vex-chat icons are individual; Valdemar is past S-grade; keep all present characters in scenes.

## ALT-CP-20261128-077 — Valhal; Phill's bodies spread across twelve places
**Status:** MERGED by `ALT-SYNC-20261128-168`. Endpoint: `TX-ASC-20261128-020` msg 0047 (Phill – Umbra's turn). **The only resume point.**
**Bodies at this checkpoint (focus first):** Phill – Umbra `TX-ASC-20261128-020` 0047 (focus); Phill – Bill `-018` 0037; Phill – gate guards `-020` 0042; Phill – Valhal `TX-ASC-20261126-020` 0062; Phill – Duskleaf `TX-ASC-20261126-017` 0012; Phill – temporal alchemy `TX-ASC-20261126-017` 0032; Phill – Minaga `TX-ASC-20261126-013` 0020; Phill – Caleb `TX-ASC-20261126-012` 0038; Phill – Mira and Art `TX-ASC-20261125-038` 0004; Phill – Eve `TX-ASC-20261125-039` 0004; Phill – Library `TX-ASC-20261126-016` 0022; Phill – Tonken and Wardens `TX-ASC-20261125-037` 0002.
**Merges and losses:** `-020` 0031 two 2,048-thread bodies split for the gate (4,096 threads, inferred from Phill – Valhal, now 192,828); a hot-chocolate body merged back (`-013` 0015). No bodies lost; 412 bodies.

## ALT-SYNC-20261128-168 — Export "Branch Pathweave Connected" (28 Nov)
**Status:** PARTIAL. Next sequence `078`.
**Present:** Phill, Umbra, Valdemar, Gudrun, Jake, Artemis, Caleb, Maja, Adam, Mira, Art, Eve, Novi and Aven.
**Resume:** Valhal; see `00_CURRENT_STATE.md` for the roster (491,520 threads, 412 bodies) and the exact endpoint.


## ALT-INDEX-20261129-046 — Valhal shopping: Umbra's second True Blessing, Freya and Hakon, and Halvard
**Status:** PENDING. Indexed only; nothing below is merged into long-term authority, and it overrides stale canon only for the facts it changes. Continues `ALT-CP-20261128-077`; **not** a checkpoint, so `00_CURRENT_STATE.md` still shows the older endpoint.
**Source:** `TX-ASC-20261129-001`..`-010` (export "Refresh status", 447 msgs; callbacks 343–348). `EXP-ASC-0279`..`0289`; no fights.
**Endpoint:** `TX-ASC-20261129-010` msg 0037, Halvard's private fitting room: Phill – Umbra's turn after trying on the Raiment of the Sovereign Thread ("okay, yeah thats nice"). Five bodies from Phill's home (then a couple more) work at the workshop on the pyjamas and the fleece (thread allocations unspecified); no other body change recorded.
- [progression] Phill is now **Chosen of Umbra** as well as Aeon: **[True Blessing of Umbra]** beside Aeon's, nothing lost, reached by adapting his Eidolon nature to several native patron endpoints (no ongoing skill or Authority). Title **[Chosen Beyond Singularity]** (+10 all stats, +10% all stats; owner-accepted `-004` 0013–0014); Divine skill **[The Shadow Cast by All Things]** (`-004` 0020). Aeon's repeat Blessings redirect into the existing one. Open: a third patron (Valdemar idea), any limit, how Records are shared. Targets: `02` §1, `01`, `03`, `07b`, skill sheets; Phill, Umbra, Aeon sheets.
- [corrections] Villy and Aeon are present at Valhal (the saved roster wrongly omits them); Caleb, Maja and Adam are simply not mentioned in this export. Aeon is Phill's patron; Villy is Jake's. Aven is a talented apprentice, not an expert (owner, `-009` 0003). "Not a cult, it's an Order" is Chapter 995.
- [economy] Paid **5,000,000,000 UC93** (Freya, 490bn MC), **24,900,000 UC93** (clothing, 2.447bn MC) and **15,300,000,000 UC93** (Halvard, 1.5tn MC) at 98 MC per UC93: UC93 90bn → **69,675,100,000**; MC 750bn unchanged; the 275.42tn MC reserves (owner reappraisal) are not yet adjusted. Halvard took nine of Phill's lots for **320bn MC**, paid in **4 m² Hide of the Unexpressed Nature** (80bn MC/m²). The **8bn MC** commission deposit is unpaid. Targets: `finances/`, material register.
- [materials] Gained from Freya: Dreamspider Silk 12 bolts, Horizonweave 8, Argent Soulflax 20 spools, Everbloom Cotton 40, Aurora Filament 16 spools, Stillwater Silk 10, Celestial Cashmere 15, Unwoven Prism Silk 7 bundles, Dreamwalker Fleece 24 kg, practice stock, her fleece notes, a **professional enchanting loom** (spare assemblies, Hakon's notes). From Halvard: Invariant Chimera hide 18 m², Boundless Polyform membrane 12 m², Remembered Arrangement filaments 6 kg, Unmanifested Inscription leather 8 m², the 4 m² hide, his records. Given: Stillstep 20, Twilight Mantle 50, Obsidian Fibres 40 spools, Unwritten Silk 100 reels, Ouroboros Copper 50, Threshold Amber 30, First-Breath Iron 30, Paradox Loom Filament 20 skeins, Crownless Dawnstone 5, and a spatially expanded box. None is in the durable register yet.
- [crafting] Family pyjamas (Mythical; designs in callback 343), Dreamwalker bedding, Prism Silk weaves (ordinary, mana-deprived, atemporal), the Halvard collaboration "Armour of Physics Fuckery", Aven's pattern assembly and material notebooks. Target: `reference/phill/Phill_Crafting_Projects.md`.
- [world] Freya (tailor) and Hakon (enchanted weaver); Halvard (A-grade leatherworker; the Mantle of Harmonious Discord is new item lore; the 185bn MC Raiment is unbought); Valhal is not publicly traded; Gudrun's three struggling establishments are an open thread (`05`).
- [knowledge] Halvard saw the Convergence, Lattice and Paradox Aspects; the second Blessing is not public (`00_CALLBACK_KNOWLEDGE_BOUNDARIES.md`).
