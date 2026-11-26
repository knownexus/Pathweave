# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-CANON-20261115-139` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-CANON-20261115-139.md` (Git blob `18ec67113d348f3aa22d14c437926bdd6a7fbbd6`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Earlier: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261125-073`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261125-161` (`PARTIAL — TX-ASC-20261125-001..040 indexed; older provenance remains unresolved`)
- Next checkpoint sequence: `074`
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

## Rotated MERGED records (`ALT-INDEX-20261118-030` through `ALT-SYNC-20261120-149`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261120-149.md` (Git blob `8ab1844c6fe180b644efec130c3704ad97b51c23`). Covers 18–20 Nov: the library tour and hiring, the partners and the Botanist Bet, Operation Pollination and [The Forged Origin].

## Rotated MERGED records (`ALT-INDEX-20261121-033` through `ALT-SYNC-20261122-154`)
Preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261122-154.md` (Git blob `9203857a60630f9cdd99a65028de2e814d620375`). Covers 21–22 Nov: the Matron's death, [Godslayer], the A-grade evolution, the stat reconciliation, the Eidolon forms, Nevermore and Elara Venn's party.

## ALT-INDEX-20261123-037 — Wyrmgod, Jake and Valdemar fights; the partners' conversations; a hundred thousand Phills; Minaga
**Status:** MERGED by `ALT-SYNC-20261123-157`.
**Source:** `TX-ASC-20261123-002`..`-021` (227 msgs; callbacks 298–304). `FIGHT-ASC-0218`..`0220`, `EXP-ASC-0238`, `0239`.
- [fight] Wyrmgod, Jake (early-B stats) and Valdemar (two bodies) spars; Convergence Aspect shown.
- [relationship] The "full attention" rupture and its repair; separate dates with each partner.
- [mechanics] [The Thousandfold Soul] in use: 2,048-thread bodies, 4-thread minimum, 100,000 bodies; first Time-magic lessons.
- [knowledge] Minaga told of the Eidolon race and the Bloodline name.

## ALT-CP-20261123-069 — Villy's Divine Realm; Minaga told
**Status:** MERGED by `ALT-SYNC-20261123-157`. Endpoint: `TX-ASC-20261123-021` msg 0012 (historical, not a resume point).

## ALT-SYNC-20261123-157 — Export "GitHub authentication fix" (23 Nov)
**Status:** PARTIAL (all safe known facts merged; older items remain). `GAP-ASC-20261123-001` **resolved** by `TX-ASC-20261123-002`. New checkpoint `ALT-CP-20261123-069`; next sequence `070`.


## ALT-CANON-20261124-SHADOWBOUND-ARCHITECTURE — A-grade Sacred evolution
**Status:** MERGED (owner's explicit OOC approval: “Yes, add that and also output the full thing as a file”; no roleplay advancement).
**Change:** Legendary [Shadowed Assembly] evolves into **Sacred [Architecture of the Shadowbound World]**, A-grade Profession, superseding the older skill name as a current ability. The full text permits shadow-built local spatial frameworks, non-Euclidean and overlapping geometry, authored interaction laws, overlays onto existing environments, persistence independent of light/Shadow Realm/continuous control, and high-grade authority contests at establishment. Neither a Divine Realm nor an automatically completed pocket world is inferred. Prior Ancient→Legendary Shadownet history is preserved.
**Targets:** `02_Phill_Stat_Sheet.md` §1.5 (authority), `07b_Mechanics_Reference.md`, `skill_sheets/Phill_Skills_Reference.md`, `skill_sheets/Phill_Current_Mechanics.md`, `character_sheets/current/Phill_Character_Sheet.md`, `skill_sheets/Architecture_of_the_Shadowbound_World.md` (complete description and examples), `00_CURRENT_STATE.md` (mechanic update only), this ledger.
**Scene:** checkpoint `ALT-CP-20261123-069` and its exact endpoint remain unchanged; no transcript capture or new in-character System notification claimed.

## ALT-INDEX-20261124-038 — Fuller record of the fights; shared-awareness ruling; Eidolic Arcana; Minaga's investigation
**Status:** MERGED by `ALT-SYNC-20261124-158`.
**Source:** `TX-ASC-20261124-001`..`-020` (273 msgs; 206 identical to `TX-ASC-20261123-002`..`-021`; callbacks 305–308).
- [mechanics] Owner correction: [The Thousandfold Soul] bodies share one awareness (one Phill, one consciousness); threads are local processing; supersedes the 22 Nov local-experience wording in `02`/`07b`.
- [mechanics] Palimpsest Arcana rebuilt as Eidolic Arcana — The Living Palimpsest; Personal Temporal Reference Frame project with Aeon.
- [rules] Labelled-body play convention recorded in `07a` §27.
- [rulings] [The Sovereign Crucible] generated then replaced; the 24 Nov packages are the fuller record.

## ALT-CP-20261124-070 — Villy's Divine Realm; the flail question
**Status:** MERGED by `ALT-SYNC-20261124-158`. Endpoint: `TX-ASC-20261124-020` msg 0016 (historical, not a resume point).

## ALT-SYNC-20261124-158 — Owner re-export "GitHub authentication fix" (24 Nov)
**Status:** PARTIAL. Next sequence `071`.

## ALT-INDEX-20261124-039 — Minaga, Jake's evolution, the family domain, the Wardens, Art
**Status:** MERGED by `ALT-SYNC-20261124-159`.
**Source:** `TX-ASC-20261124-021`..`-030` (227 msgs; callbacks 309–313). `FIGHT-ASC-0221`/`0222`, `EXP-ASC-0240`..`0242`.
- [progression] Jake evolved to B-grade (`03`, Jake's sheet and system profile).
- [craft] The family domain (40 km) under construction by ~100 bodies at 300:1.
- [mechanics] Shadow-built space (now [Architecture of the Shadowbound World]); throwing a person to lend a skill.
- [rulings] Jake calls Valdemar by full name; Minaga knows nothing of Villy's family; Tonken's standing; Umbra's icon.

## ALT-CP-20261124-071 — A dress shop with Art; Phill's bodies spread across seven places
**Status:** MERGED by `ALT-SYNC-20261124-159`. Endpoint: `TX-ASC-20261124-030` msg 0019 (Phill's unanswered turn). **The only resume point.**
**Bodies at this checkpoint (focus first):** Phill – Art `-030` 0019 (focus); Phill – Umbra `-030` 0007; Phill – Pantheon of Life `-030` 0006; Phill – builders `-028` 0035; Phill – training hall `-026` 0012; Phill – Aeon `-026` 0019; Phill – Villy `-026` 0011; Phill – Mira `TX-ASC-20261124-012` 0005; Phill – Eve `TX-ASC-20261124-012` 0006.
**Merges and losses:** `-026` 0011 the body with Jake and Villy merged back into Phill – Aeon (to 300,000 threads); `-026` 0019 200,000 threads split from Phill – Aeon into the builders; `-030` 0003 the bodies with the Wardens and with Tonken merged into Phill – Pantheon of Life; the body with Artemis became Phill – Villy (`-026` 0011). No bodies lost.

## ALT-SYNC-20261124-159 — Export "Startup blocked unresolved Derek" (24 Nov)
**Status:** SUPERSEDED by `ALT-SYNC-20261125-160`. Next sequence was `072`.

## ALT-INDEX-20261125-040 — Valhal, Gudrun, the Vanguard prototypes, and Bill
**Status:** MERGED by `ALT-SYNC-20261125-160`.
**Source:** `TX-ASC-20261125-001`..`-020` (582 msgs; callbacks 314–317). `FIGHT-ASC-0223`, `EXP-ASC-0243`..`0246`.
- [world] Valhal and Gudrun (the First Valkyrie) are on page; Valhal's reference folder and Project Vanguard were committed to main by the owner during the session.
- [identity] Phill keeps a permanent separate persona, **Bill** (D-grade human, level 103, restricted), with his own friends (Team Anxiety: Ingrid, Erik, Lyrien); Valdemar and Gudrun know; Bill's memories are not streamed to the other bodies.
- [business] Exploratory Vex Inc–Valhal partnership (Eve); Brynja approached for Head of Production through Art; Vanguard prices validated by blind appraisal; 200 free sets (100 D, 100 C) offered for a field trial.
- [family] Novi will tour factions anonymously; Phill told Novi about the Lodestar Matron; the engagement will be announced tomorrow.
- [rulings] The Pantheon of Life body is in Phill's personal domain with the unallocated threads; builders 2,000 each; Gudrun and Runa are separate people; plants are understood only by dryads (limited), Tonken's bloodline and Phill's bloodline.

## ALT-CP-20261125-072 — The Academy's welcoming reception at Valhal; Phill's bodies spread across ten places
**Status:** MERGED by `ALT-SYNC-20261125-160`; superseded as resume point by `ALT-CP-20261125-073`. Endpoint: `TX-ASC-20261125-004` msg 0004 (the demonstration is about to start). The export is rotated; see `12_TRANSCRIPT_INDEX.md`.
**Bodies at this checkpoint (focus first):** Phill – Valhal `TX-ASC-20261125-004` 0004 (focus); Phill – Bill `-020` 0032; Phill – Mira and Art `-004` 0018; Phill – Umbra `-015` 0006; Phill – Eve `-008` 0010; Phill – Villy `-006` 0002; Phill – Aeon `TX-ASC-20261124-026` 0019; Phill – training hall `TX-ASC-20261124-026` 0012; Phill – Library `-010` 0004; Phill – Pantheon of Life `-005` 0013.
**Merges and losses:** `-004` 0017–0018 Phill – Art and Phill – Mira merged (4,096 threads); `-005` 0011–0013 a body formed to fetch Novi and re-merged; `-005` 0013 a body of 2,048 threads split from Phill – Pantheon of Life (79,232 remain) and went to Valhal, and became Bill (`-011` 0013); the 100 builders each split into four at `-010` 0003 (400 Library bodies at 500 threads) and one went to Valhal as Phill – Valhal (`-003` 0003). No bodies lost.

## ALT-SYNC-20261125-160 — Export "Refresh successful" (25 Nov)
**Status:** SUPERSEDED by `ALT-SYNC-20261125-161`. Next sequence was `073`.

## ALT-INDEX-20261125-041 — The Vanguard demonstration, Valdemar spars, Hilda, the engagement eve, VASC and the labyrinth
**Status:** MERGED by `ALT-SYNC-20261125-161`.
**Source:** `TX-ASC-20261125-021`..`-040` (346 msgs; callbacks 318–321). `FIGHT-ASC-0224`..`0226`, `EXP-ASC-0247`..`0250`.
- [business] Vanguard collection priced (43.2m vs 144m market); field trial and Brynja's assessment; VASC (Vex Accreditation and Standards Council) drafted.
- [combat] Phill beats Valdemar at D-grade (2–1) and, early A-grade without skills, at peak A-grade via non-Euclidean fighting; battle trance explained.
- [identity] Bill tells Hilda he is Phill; they begin a romance; Bill is not romantically interested in Ingrid.
- [rulings] Phill's Eidolon physiology is immune to alcohol; Ingrid did not kiss Bill; Minaga's invitation is 1 + 1 in total.
- [research] Emergent magical interactions; an atemporal Eidolic structure; Minaga's seventh room.

## ALT-CP-20261125-073 — Phill's study; Phill's bodies spread across nine places
**Status:** MERGED by `ALT-SYNC-20261125-161`. Endpoint: `TX-ASC-20261125-040` msg 0006 (Phill's turn with Aeon). **The only resume point.**
**Bodies at this checkpoint (focus first):** Phill – Aeon `-040` 0006 (focus); Phill – Villy and Minaga `-040` 0006; Phill – Bill `-036` 0002; Phill – Mira and Art `-038` 0004; Phill – Umbra `-038` 0004; Phill – Eve `-039` 0004; Phill – training hall `-036` 0004; Phill – Library `-036` 0004; Phill – Tonken and Wardens `-037` 0002.
**Merges and losses:** `-036` 0004 Phill – Valhal rejoined the Library (400 bodies at 500 threads); `-036` 0004 the 35 assassin manifestations re-merged. No bodies lost.

## ALT-SYNC-20261125-161 — Export "Branch Refresh blocked" (25 Nov)
**Status:** PARTIAL. Next sequence `074`.
**Present:** Phill and Aeon.
**Resume:** Phill's study; see `00_CURRENT_STATE.md` for the roster (491,520 threads, 408 bodies) and the exact endpoint.

## ALT-SYNC-20261125-162 — Resume-location wording aligned (no story change)
**Status:** PARTIAL (maintenance merged). **Source:** owner report in chat (2026-11-25): the loader returned `SCENE_UNRESOLVED — Active Resume instruction location conflicts` after `-161`, with two pending actions (Phill – Villy and Minaga solving the seventh room; Phill – Aeon moving the atemporal extension).
- The owner aligned `00_CURRENT_STATE.md` on main (`917004c`): the checkpoint line, Saved endpoint, Location and Exact endpoint all lead with the identical place, **Phill's study**; "Privacy" is its own line. Both pending actions remain valid; resume with Aeon's study first. **Keep this pattern.**
**Targets:** `00_CURRENT_STATE.md`. Checkpoint `ALT-CP-20261125-073` retained; next checkpoint sequence `074`.

## ALT-SYNC-20261125-163 — Scene, location and body registry (tooling; no story change)
**Status:** PARTIAL (maintenance merged). Adds `registry/locations.yaml`, `characters.yaml`, `bodies.yaml`, a generated `LOCATION_LOOKUP.md` and a **Scene IDs** block in `00_CURRENT_STATE.md`; `control/tools/scene_registry.py --check` (also run by the validator) fails if the checkpoint line, Saved endpoint, Location, Exact endpoint, Present line or roster disagree with the registry. Edit the registry, not the generated block. Checkpoint `ALT-CP-20261125-073` retained; next checkpoint sequence `074`.


## ALT-SYNC-20261125-164 — Location correction (no story change)
**Status:** PARTIAL (maintenance merged). **Source:** owner, 25 Nov: Phill and Aeon are in **Phill's study in Phill's facility**, not Aeon's (Aeon has his own study, kept as `LOC-aeons-study`; all the recent experiments are in Phill's). `00_CURRENT_STATE.md` and `registry/` now use `LOC-phill-study` ("Phill's study", inside Phill's private facility) in the checkpoint line, Saved endpoint, Location, Exact endpoint and the Phill – Aeon roster row. Checkpoint `ALT-CP-20261125-073` retained; next checkpoint sequence `074`.

## ALT-SYNC-20261126-165 — Voice blocks aligned to book canon (no story change)
**Status:** PARTIAL (maintenance merged). **Source:** owner approval in chat (2026-11-26) of `reference/Primal_Hunter_Characters/PROPOSED_ROLEPLAY_EDITS.md`. `00_VOICE_BLOCKS.md`: Miranda and Arnold registers, Artemis contractions, Wyrmgod identity facts and a new Meira block now follow *The Primal Hunter*; Meira's sheet personality base is book-aligned (Ch 67–72 play record kept). Villy, Minaga, Jake and Viridia unchanged by owner decision. **Targets:** `00_VOICE_BLOCKS.md`, `Meira_Dawnleaf_Character_Sheet.md`, `00_Character_Sheets_INDEX.md`. Checkpoint `ALT-CP-20261125-073` retained; next checkpoint sequence `074`.
