# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** the exact active ledger as it stood after `ALT-SYNC-20261102-077` (before this rotation) is preserved verbatim at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-077.md`; it holds the resolved repairs `ALT-COVERAGE-REPAIR-20261101-017`/`-018` and `ALT-SYNC-20261101-073` in full. The ledger as it stood before `ALT-SYNC-20261101-073` is at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261101-072_PRE_SYNC.md`. Earlier archives remain authoritative for their exact historical spans. This compact active ledger carries current metadata, still-open coverage repairs, unresolved/PENDING checkpoint material and the latest synchronization boundary.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261102-033`
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261102-080` (`PARTIAL — CP032 B-grade bundle fully promoted (stat sheet, 07b, crafting reference); exports TX-ASC-20261102-006..012 indexed; GAP-001/-002 repaired; the CP032 B-grade mechanics/crafting/mirror promotion and aggregate stat reconciliation remain pending`)
- Next checkpoint sequence: `034`
- Pending/PARTIAL ASCENDANT checkpoints: `2` (`ALT-CP-20261031-031`, `ALT-CP-20261101-032`)
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest pre-sync archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261101-072_PRE_SYNC.md`.
- PARTIAL sync records `ALT-SYNC-20261029-056` through `ALT-SYNC-20261102-080` remain historical PARTIAL records unless/until a later sync explicitly merges their safe PENDING deltas. See the exact archives and live entries for their preserved bodies.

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

## ALT-INDEX-20261101-014 — Sacred successor bow and direct legacy inheritance
**Status:** MERGED by `ALT-SYNC-20261102-080`; source package fully indexed.
**Source:** `TX-ASC-20261101-005` shard-001 msgs 0001–0003, exact capture `CAP-ASC-20261101-000057`; callback `134_ASCENDANT_20261101_Successor_Bow_and_Inheritance_Without_Possession.md`.

**Safe exact observations retained:**
- Phill explicitly works from his current B-grade Class `[Relentless Hunter of the Living Principle]` and newly evolved B-grade Profession `[Crafter of Unbound Worth]`.
- Same-source spare carapace and spider silk from the Unique Lifeform that supplied the original signature bow are used; no invented rare material is introduced.
- The damaged old Mythical bow is a conceptual/Record source, remains intact and distinct, and is not consumed or stripped of identity/history.
- `[Perfect Harvest of Worthy Prey]` is corrected to **Epic** following the preceding rarity audit and evolves **Epic → Sacred [Inheritance Without Possession]**.
- The transferable legacy is **Proven Continuity Through Remaking**: precedent that genuine remaking can preserve authentic continuity without original-form fixation. The successor inherits the precedent, not the old bow's identity, history, ownership or bearer relationship.
- The new bow is a distinct **Sacred B-grade successor hunting bow** with traits **Inherited Legacy — Proven Continuity Through Remaking**, **Living Tension Architecture**, **Separated Conduction**, and **Path-Open Attunement**.
- `[Inheritance Without Possession]` can guide sufficiently established/separable legacy into a compatible successor without first possessing it; souls, Paths, skills, identities, ownership, authority, relationships and other inseparable/exclusive Records cannot be copied merely because valuable; the skill creates neither consent nor compatibility.

**Still required before MERGED:** update `02_Phill_Stat_Sheet.md`, `reference/Phill_Crafting_Projects.md`, appropriate mechanics reference/mirrors, and reconcile the recovered B-grade Race/Bloodline/audit source plus the now-established `[Crafter of Unbound Worth]` Level-351 growth into authoritative mechanics. Aggregate numerical totals remain a separate stat-sheet reconciliation.

---

## ALT-CP-20261101-032 — soul-space workshop — Troublebug tested and [Inheritance Without Possession] shared
**Status:** MERGED by `ALT-SYNC-20261102-080` (stat sheet, `07b`, crafting reference, Phill sheet)
**Checkpoint request:** sync-20261101-live-checkpoint-032
**Recorded:** 2026-11-01 (during explicit `[[sync]]`)
**Captures:** `CAP-ASC-20261101-000057` (craft); `CAP-ASC-20261101-000058` (tests/name); `CAP-ASC-20261101-000059` (latest retained endpoint tail, commit `675f8ca8a7aa9ad2122ea9dc7ab8d2a347f8d044`).
**Transcript coverage:** endpoint-tail start coverage UNKNOWN — `GAP-ASC-20261101-001`; CAP57's earlier start boundary was also not available after chat compaction. Exact captured spans are authoritative for their text; missing spans must not be reconstructed. The separate historical B-grade Race/Bloodline/audit source previously missing from this checkpoint has since been recovered exactly as `CAP-ASC-20261101-000060` / `TX-ASC-20261101-008` by `ALT-SYNC-20261101-074`.

- [mechanics — corrected by ALT-SYNC-20261101-075] The exact craft source establishes Phill's B-grade Profession as `[Crafter of Unbound Worth]`. In the latest user turn before sync Phill explicitly states OOC that he gained his **first new Profession level** after the evolution; Profession is therefore **Level 351**. The prior-session Profession evolution source establishes per-level growth as **+150 Wisdom, +145 Intelligence, +135 Willpower, +115 Perception, +70 Toughness, +55 Strength, +50 Free Points (720 total)**. Aggregate current stats are not recalculated here; `02_Phill_Stat_Sheet.md` controls explicit totals until deliberate reconciliation. | targets: `02_Phill_Stat_Sheet.md`, `character_sheets/current/Phill_Character_Sheet.md`, `00_CURRENT_STATE.md`
- [mechanics] `[Perfect Harvest of Worthy Prey]` (Epic after rarity audit) evolved to **[Inheritance Without Possession] (Sacred)**. Exact scope/limits are sourced by CAP57/TX-005: separable compatible legacy may pass without possession; inseparable/exclusive soul/Path/skill/identity/ownership/authority/relationship Records are not copyable by worth alone; no consent/compatibility is created. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [mechanics/equipment] The new **Sacred B-grade** successor bow is distinct from the damaged old bow, shares the original Unique-Lifeform material lineage, and carries the transferred precedent **Proven Continuity Through Remaking**. The old bow remains intact, badly damaged and itself. | targets: `02_Phill_Stat_Sheet.md`, `reference/Phill_Crafting_Projects.md`
- [equipment] Phill names the new bow **Troublebug**. Its established traits are Inherited Legacy — Proven Continuity Through Remaking; Living Tension Architecture; Separated Conduction; Path-Open Attunement. The bow generates neither Shadow nor Desolation and copies no Class skill. | targets: `02_Phill_Stat_Sheet.md`, `reference/Phill_Crafting_Projects.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [scene/mechanics] Shadow test: markedly heavier draw than the prior bow, still genuine effort at Phill's 60k+ effective Strength; clean Shadow routing, reduced disturbance, centre hit through target into reinforced backstop, no structural failure. Desolation test: generic Desolation-threaded arrow routed down dedicated conduction path; narrow deep destructive channel/local crumbling; no continued self-eating/cracks in bow; residue drains with faint after-vibration. | targets: `00_CURRENT_STATE.md`, `reference/Phill_Crafting_Projects.md`
- [scene] Endpoint: Phill grins that he upgraded “that stupid epic skill,” OOC clarifies the first new Profession level, shares the Sacred description, and the group discusses it. Last line before `[[sync]]`: Jake says, “Epic to Sacred is a hell of an upgrade for a skill you were calling stupid.” | target: `00_CURRENT_STATE.md`
- [uncertainty — superseded by ALT-SYNC-20261101-074/075 for source availability] At CP032 time, the B-grade Race/Bloodline source was not searchable and the Profession growth was treated as unestablished. CAP60/TX008 now repairs the former; the prior-session Profession evolution source and existing repo option data repair the latter. Remaining uncertainty is the authoritative aggregate numerical reconciliation and unmerged target files. | targets: `02_Phill_Stat_Sheet.md`, `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`

---

## ALT-SYNC-20261101-074 — branched exact-source repair for B-grade Race/Bloodline evolution and rarity audit
**Status:** PARTIAL; no story advancement.

**Source repair:**
- Owner identified the current branched chat as containing the exact content omitted from the previous sync.
- The retained exact branch span was captured as `CAP-ASC-20261101-000060` and packaged as `TX-ASC-20261101-008` (11 exact visible messages).
- CAP60 is intentionally PARTIAL only with respect to unknown branched-chat text before its first supplied exact message. That separate pre-start uncertainty is tracked as `GAP-ASC-20261101-002`; the recovered evolution/audit messages themselves are exact.
- The previously referenced but absent structured `GAP-ASC-20261101-001` file is restored to match its already-established meaning: the unverified CAP57→CAP59 visible-tail boundary. This avoids conflating that older boundary with CAP60's separate branch-prestart uncertainty.

**Recovered exact mechanics — PENDING long-term promotion:**
- [mechanics] Phill's explicit in-session correction establishes that Race level rises to the average of Class and Profession. At Class 350 / Profession 350, Race reconciles to 350 and evolves **[Human (C)] → [Human (B)]**. Human (B) base racial growth is **+54 all stats and +135 Free Points per Race level**. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [mechanics] Phill selects **[Adaptive Spirit of Man] (Unique)** and **[Curious Spirit of Man] (Unique)**. Adaptive: Endurance/Vitality/Agility, +10% to those attributes, +15 B-grade racial growth per level to them, +10 retroactive C-grade growth per level and +5 retroactive earlier-grade growth per level; genuine lived exposure makes later adaptation more productive. Curious: Perception/Intelligence/Willpower, the same +10% / +15 B-grade / +10 C-grade / +5 earlier-grade progression pattern for those three attributes; genuine investigation and understanding improves learning/insight. No specialization overlap. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [mechanics] Ordinary **[Evolution (B)]** grants **+1,800 all stats**; Perfect Evolution (B) was explicitly not granted. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`
- [mechanics] **[Sovereign of the Hunt]** evolves while retaining its name and Unique Bloodline status. Genuine lived adaptations can leave dormant adaptive imprints; analogous later problems can reactivate compatible imprints faster; mutually compatible earned imprints may combine. Understanding improves precision but does not replace exposure; novel threats remain novel; no copied foreign abilities, unsupported immunities or guaranteed survival. This remains distinct from [The Hunter's Answer], with separate synergy recognized with both new Human racial skills. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [mechanics] B-grade Class rarity audit preserves functionality while reducing **[Arrow of Desolation] Legendary→Ancient**, **[Fangs of Desolation] Legendary→Ancient**, and **[Relentless Hunt] Legendary→Ancient**. Other Class skills explicitly listed in the audit retain their displayed rarities. | targets: `02_Phill_Stat_Sheet.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [mechanics] B-grade Profession rarity audit preserves functionality while reducing **[Perfect Harvest of Worthy Prey] Ancient→Epic**; other explicitly listed Profession skills retain their displayed rarities and **[Interface Without Assimilation] is Divine**. The later exact successor-bow source remains controlling for the subsequent **Epic→Sacred [Inheritance Without Possession]** evolution. | targets: `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Phill_Character_Sheet.md`

**Remaining uncertainty / why this sync is PARTIAL (historical at ALT-SYNC-074):**
- At this sync point, B-grade Profession per-level attribute and Free-Point gains were still treated as unestablished.
- Profession subsequently reached Level 351.
- Therefore the old exact numerical attribute table was retained as a pre-reconciliation snapshot and no single current post-evolution numerical table was asserted.
- `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, the Phill mirror, crafting reference and the successor-bow package still required a later safe long-term promotion pass.

---

## ALT-SYNC-20261101-075 — Profession-growth source correction after ALT-SYNC-074
**Status:** PARTIAL; no story advancement.

**Owner correction:** Phill pointed out that the B-grade Profession numbers were already present in the previous session transcript and should already be in the repo. Re-checking the live sources confirms this.

**Verified exact Profession growth:**
- `[Crafter of Unbound Worth]`'s prior-session evolution option establishes **+150 Wisdom, +145 Intelligence, +135 Willpower, +115 Perception, +70 Toughness, +55 Strength, +50 Free Points per Profession level — 720 total**.
- Source: `TX-ASC-20261101-004` shard-001 msgs 0001–0015; the same option total was already carried in `02_Phill_Stat_Sheet.md`'s pending evolution-option list.
- Phill's later OOC correction after the successor-bow craft establishes the first post-evolution Profession level: **[Crafter of Unbound Worth] Level 351**.

**Correction to prior uncertainty:**
- The statement in ALT-SYNC-074 that the B-grade Profession per-level gains were unestablished is superseded by this exact-source re-grounding.
- The Race/Bloodline/rarity-audit source is likewise no longer missing because CAP60/TX008 repaired it.
- What remains unresolved is **aggregate numerical stat reconciliation in the authoritative stat sheet**, not the component growth formulas. Per project authority rules, this sync does not replace explicit stat-sheet totals by freshly calculated totals.

**Still PENDING before MERGED:**
- Promote Human(B) 350, Adaptive/Curious Spirit, `[Evolution (B)]`, evolved `[Sovereign of the Hunt]`, the rarity audits, `[Crafter of Unbound Worth]` 351 growth, Sacred `[Inheritance Without Possession]`, and Troublebug into `02_Phill_Stat_Sheet.md`, `07b_Mechanics_Reference.md`, `reference/Phill_Crafting_Projects.md`, and affected mirrors.
- Reconcile aggregate post-evolution numerical attributes only through the authoritative stat-sheet workflow; do not infer them from arithmetic in runtime prose.
- Unrelated transcript gaps `GAP-ASC-20261101-001` and `GAP-ASC-20261101-002` remain unchanged.

---

## ALT-CP-20261102-033 — Phill's soul space — rotating obstacle-course dare game; Eve in Phill's network-synchronisation room
**Status:** MERGED by `ALT-SYNC-20261102-076`.
**Recorded:** 2026-11-02 from the owner's export (maintenance; no live chat).
**Source:** `TX-ASC-20261102-006`–`-008` (exact, continuous from `[[start]]`; contains CAP-000062–065); callback chunks `135`–`137`. Coverage COMPLETE for this chat; `GAP-ASC-20261101-001`/`-002` unaffected.

- [scene] Mira, Art, Artemis and Eve join the dare game; redraw order Mira → Umbra → Artemis → Caleb → Phill → Art → Jake → Eve (`-006` 0021–0024). Mira's tiny-Phill spoon dare: Umbra wins (0027–0048; `FIGHT-ASC-0193`). Umbra's obstacle-course dare becomes a rotating game: Artemis 00:00, Phill's cube 1:43, Jake 00:51 left, Mira 00:31, Caleb failed; Eve mid-run at 01:31 in Phill's network room. | targets: `00_CURRENT_STATE.md`, `04_Timeline.md`
- [character] In his upgraded training cube, in total sensory void, Phill navigates by connections and causal effects without sensory proof (`-006` 0093–0112); soul-space sims cannot cause permanent injury (0025); he wants rooms that make him work (`-007` 0140). | targets: `01_Character_Bible.md`, `character_sheets/current/Phill_Character_Sheet.md`
- [relationship/thread] Phill and Umbra design a joint poison garden with a two-chair terrace of their own and plan to plant a real one at the Court (`-007` 0010–0017, 0046–0049). | targets: `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, `character_sheets/current/Umbra_Character_Sheet.md`
- [place] Phill's soul-space garden stays, beside the joint poison garden (`-007` 0008–0009, 0016–0017). | target: `10_World_Glossary.md`
- [correction] Jake made up "tomorrow" for the Phill/Jake fight: it is agreed for once his combat seal is off, with no date set. Jake means to re-seal his combat experience before they go back (`-006` 0008, 0013–0016). | targets: `00_CURRENT_STATE.md`, `05_Open_Threads_and_Unfinished_Business.md`, `08_Retcons_and_Corrections.md`
- [owner OOC] Phill replicas keep his competence and core (retroactive to the biscuit-dare sim; `-006` 0039–0042); check sources, not summaries (0079); no impossible knowledge (0099); follow owner mechanisms exactly, one continuous timer (`-007` 0110–0128, 0218); hidden-truth changes do not change beliefs (`-008` 0012–0015). | target: `08_Retcons_and_Corrections.md`
- [knowledge] Eve knows neither the backup nor the true intermediate solution; she believes the messy network is the reference and infers a safety layer. The Phill↔Jake Vex-chat (`-007` 0162–0167) is private. | targets: `00_CURRENT_STATE.md`, `reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md`
- [thread] Room post-mortem promised; Art and Umbra not yet run; Phill last, rooms designed "for him" (`-007` 0136–0145). | targets: `00_CURRENT_STATE.md`, `05_Open_Threads_and_Unfinished_Business.md`
- [uncertainty] Phill says the party "finished nevermore with decades to spare" (`-007` 0140); his Vex message calls it Jake's "half a century in nevermore" (`-007` 0166). Unreconciled. | target: `09_Open_Questions.md`
- [mechanics — no change] Mira is 349 in all three and waiting for [The Living Hunt] to feel finished (`-006` 0004), consistent with `02b_Mira_Stat_Sheet.md`. | targets: `00_CURRENT_STATE.md`, `01_Character_Bible.md`

---

## ALT-SYNC-20261102-076 — owner export import, indexing and CP033 promotion
**Status:** PARTIAL; no story advancement.

**Actions:** export imported as `TX-ASC-20261102-006`–`-008` (preceding commit); `TX-ASC-20261102-001`–`-008` indexed (chunks `135`–`137`; capture mapping in `137`) and marked done; `FIGHT-ASC-0193` added; CP033 promoted to `01`, `03`, `04`, `05`, `08`, `09`, `10`, provenance references and mirrors; `00_CURRENT_STATE.md` rotated (prior state in `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261101-032.md`); the last-complete-sync reference restored near the top of `02_Phill_Stat_Sheet.md` (pushed past the validator's 5,000-byte window by Part A, `ALT-SYNC-20261101-068`; no stat changed).

**Left PENDING:** `ALT-CP-20261031-031`; `ALT-INDEX-20261101-014` and the CP032 mechanical/crafting promotion (the reason this sync is PARTIAL); all coverage repairs incl. `GAP-ASC-20261101-001`/`-002`; index backlog `TX-ASC-20261101-006`–`-008`.

---

## ALT-SYNC-20261102-077 — further exports, gap repairs, endpoint advance
**Status:** PARTIAL; no story advancement.

**Actions:** imported `TX-ASC-20261102-009`/`-010` ("Pathweave Status" re-export; 155 of 158 messages duplicate `TX-ASC-20261101-003`/`-004`) and `-011` ("Pathweave Activation"); indexed (chunk `138`); `GAP-ASC-20261101-001`/`-002` resolved by `-011` (coverage repairs `-017`/`-018`).

**Endpoint advance (CP033, not a new checkpoint):** `-011` msgs 0053-0058 run 6 messages past `-008`. Phill: it was a lapse in her judgement, not his; at 01:15 the AI is "the closest thing here to your Kin"; Eve realises the task is to synchronise, converges both networks and presses SCAN at 00:21. No result shown. Eve still does not know the backup. | targets: `00_CURRENT_STATE.md`, `05_Open_Threads_and_Unfinished_Business.md`

**Left PENDING:** as `ALT-SYNC-20261102-076`, minus the two repaired gaps.

---

## ALT-SYNC-20261102-078 — Eve's room solved, Horizon named
**Status:** PARTIAL; no story advancement. Ledger rotated (archive `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261102-077.md`).

**Actions:** imported/indexed `TX-ASC-20261102-012` (chunk `139`); advanced the CP033 endpoint, which moves past the `ALT-SYNC-20261102-077` endpoint. Eve's SCAN holds (00:20); the backup is revealed; the Aegis AI is named **Horizon**; Art, Mira, Artemis and Eve did not know of Jake's suit (owner). | targets: `00_CURRENT_STATE.md`, `06_Resolved_Threads.md`, `08_Retcons_and_Corrections.md`, `10_World_Glossary.md`, mirrors

**Left PENDING:** as `ALT-SYNC-20261102-077`.

---

## ALT-SYNC-20261102-079 — B-grade stat reconciliation
**Status:** PARTIAL; no story advancement.

**Done (owner request):** `02_Phill_Stat_Sheet.md` and `character_sheets/current/Phill_Character_Sheet.md` now carry the `ALT-CP-20261101-032` / `ALT-INDEX-20261101-014` / `ALT-SYNC-20261101-074`/`-075` mechanics: Human (B) 350, [Adaptive Spirit of Man]/[Curious Spirit of Man], [Evolution (B)], evolved [Sovereign of the Hunt], rarity audit, [Crafter of Unbound Worth] 351, Sacred [Inheritance Without Possession], Troublebug. Attributes reconciled: native 594,917 (was 511,419), equipment +60,217 re-levelled, effective 655,134 (was 571,636); Health 590,490, Mana 818,488, Stamina 732,113; 320 Free Points to Vitality; method and assumptions in stat sheet §1.2.

**Left PENDING:** those entries' remaining targets, `07b_Mechanics_Reference.md` and `reference/Phill_Crafting_Projects.md`, so `ALT-CP-20261101-032` and `ALT-INDEX-20261101-014` stay PENDING for those two files only; B-grade Class per-level bonuses (not established); `ALT-CP-20261031-031`; the other coverage repairs; index backlog `TX-ASC-20261101-006`–`-008`.

---

## ALT-SYNC-20261102-080 — 07b and crafting reference promotion
**Status:** PARTIAL; no story advancement.

**Done (owner request):** `07b_Mechanics_Reference.md` (B-grade evolution mechanics section) and `reference/Phill_Crafting_Projects.md` (Troublebug, the kept original bow, Horizon, the obstacle-course rooms, the Court poison garden) now carry the facts. With `ALT-SYNC-20261102-079`, every target of `ALT-CP-20261101-032` and `ALT-INDEX-20261101-014` is done; both are MERGED.

**Left PENDING:** B-grade Class per-level bonuses (not established); `ALT-CP-20261031-031`; the other coverage repairs; index backlog `TX-ASC-20261101-006`–`-008`.


## ALT-INDEX-20261102-001 — Troublebug range trials and skill disclosure
**Status:** PENDING discovery; evidence indexed, not promoted. **Sources:** `TX-ASC-20261101-006` shard-001 msgs 0001–0011 and `TX-ASC-20261101-007` shard-001 msgs 0001–0005; overlap: package 007 repeats the Desolation trial from package 006. Phill's first Shadow arrow hits centre, penetrates target and backstop; second Desolation shot damages material along a narrow destructive channel without damaging the bow's limbs. Artemis, Mira, Umbra and Jake observe. Phill names the new bow **Troublebug**, accepted in the scene. Phill tells the group he upgraded the Epic skill and shares its new description; Jake, Caleb, Eve, Mira, Artemis, Art and Umbra react to the consent/compatibility and identity/ownership restrictions. Phill OOC notes first new Profession level but the source provides **no numeric level notification**; check higher-authority stat sheet before changing level. `/reload` is an OOC tooling refresh; `/transcript` is capture, not an event. No on-page combatant fight (stationary targets only). **Target hints:** bow equipment name and trials, skill knowledge boundaries, crafting reference, current state.

## ALT-INDEX-20261102-002 — B-grade racial evolution and skill-rarity audit capture
**Status:** PENDING discovery; evidence indexed, not promoted. **Source:** `TX-ASC-20261101-008` shard-001 msgs 0001–0011. Phill declares Profession [Crafter of Unbound Worth]. OOC correction says Race level equals average of Class and Profession; both 350, Race reconciled to 350, triggering B-grade Human evolution. He chooses **[Adaptive Spirit of Man]** and **[Curious Spirit of Man]**; subsequent response corrects premature 'Race Evolution Complete' and depicts System void evolution to [Human (B)], +54 all stats/+135 free per race level, racial skill bonuses, and [Evolution (B)] title. At user's explicit request, [Sovereign of the Hunt] Bloodline evolves with dormant imprints from genuinely earned adaptations, distinct from hypothetical future-self adaptation. Class rarity audit reduces [Arrow of Desolation], [Fangs of Desolation], [Relentless Hunt] Legendary→Ancient; Profession audit reduces [Perfect Harvest of Worthy Prey] Ancient→Epic, while retaining functionality. **Important temporal distinction:** this audit precedes the successor-bow craft in TX-ASC-20261101-005, where the Epic harvesting skill evolves to Sacred [Inheritance Without Possession]; do not revert the later skill. User closes with OOC request to recover missing branch content, not a story event. Check latest stat sheet, title, race, and reconciled skill lists before promoting any mechanics. No fight in this package. **Target hints:** stat sheet, race evolution and skill rarity, Bloodline, current state, mechanics and provenance.


## ALT-INDEX-20261102-003 — Artemis course and Jake's alchemy challenge
**Status:** PENDING discovery only; transcript callback indexed, no long-term canon promotion.
**Sources:** `TX-ASC-20261102-013` shard-001 msgs 0001–0015; `TX-ASC-20261102-014` shard-001 msgs 0001–0016; `TX-ASC-20261102-015` shard-001 msgs 0001–0016. These captures contain overlapping dialogue; treat the same course sections as single events, not multiple repetitions.
**Observations:** Art clears Artemis's first tilting-platform/turning-path section and is congratulated; Phill cheers her on while cuddling and kissing Mira, who reciprocates. Jake designs the next section as a **simulated, non-toxic alchemy stability challenge**, with three vessels, heat/cooling/mixing controls and a narrow target band. Jake states failure vents harmless bright-purple foam, resets the apparatus and costs time, rather than exploding. Art successfully stabilizes the reaction, panel confirms success and exit unlocks; no purple-foam failure occurs. Phill and companions affectionately tease Art as 'smart bean' and 'adorable bean'; Art protests and jokes while concentrating. Jake says he recently made six vials of stabilized venom suspension, two supplied to Caleb, and Caleb says he witnessed the preparation. This is an on-page *claim about an off-page craft*, not a newly depicted alchemy creation or verified equipment inventory. Phill OOC explicitly authorizes characters' independent off-page activity. Jake and Caleb banter about dangerous past lab work; don't invent specific off-page incidents beyond dialogue. **No combat encounter** in this range. End at Phill saying he wants to squish Art after she celebrates.
**Target hints:** Art/Jake/Mira portrayal, course progress, independent character agency, optional Jake alchemy claims, live scene endpoint. Verify against newer current state before promotion.
