# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs beginning `ALT-...` are preserved unchanged for audit continuity.

**Purpose:** active ledger for canon-significant live changes and source-coverage repairs. Full prior ledger history through CP011 before the 2026-10-10 source-repair rotation is preserved exactly at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP011_PRE_SOURCE_REPAIR.md` and in Git history.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261012-014`
- Last successful safe-canon sync ID: `ALT-SYNC-20261012-012`
- Next checkpoint sequence: `015`
- Pending ASCENDANT checkpoints: `0`
- Pending coverage-repair items: `3`
- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`
- Resolved by exact supplied 2026-10-10 export: `ALT-COVERAGE-REPAIR-20261009-003`, `ALT-COVERAGE-REPAIR-20261010-004`
- Repository payload mirror of the full 2026-10-10 exact source: **COMPLETE AND BYTE-VERIFIED** as three Markdown files under `transcript_archive/source_imports/2026-10-10/`.

---

## SOURCE-REPAIR-20261010 — exact latest-chat source audit
**Status:** `SOURCE VERIFIED / PROVENANCE REPAIR COMPLETE FOR 003 + 004 / FULL REPO PAYLOAD MIRROR COMPLETE`  
**Story canon delta:** none; the chat was already safely merged through legacy sync `ALT-SYNC-20261010-009`.  
**Source receipt:** `transcript_archive/source_imports/2026-10-10/README_CONTROL_EXPERIMENT_TRANSCRIPT_SOURCE.md`.

### Source integrity
The user supplied three exact clean Markdown transcript files covering turns `0000–1184`. The clean format retains one exact user message and one exact assistant message per turn while omitting the identical duplicate user capture documented by the export.

Repository-hosted exact files:
- `Control_Experiment_Setup_Clean_Transcript_01_Turns_0000-0601.md`
- `Control_Experiment_Setup_Clean_Transcript_02_Turns_0602-1091.md`
- `Control_Experiment_Setup_Clean_Transcript_03_Turns_1092-1184.md`

All three Git blobs were verified byte-for-byte against the original supplied Project files. The earlier failed compressed-blob experiment was deleted and is not source evidence.

### Boundary proof — CP009 start
Prior durable endpoint in legacy `ALT-CP-20261007-009`: Phill and Aeon had completed the bounded stasis/split-frame work. Aeon proposed the next temporal-rate/dilation suite (control; Phill accelerated/event normal; event accelerated; event slowed; fast-event/slow-target; slow-event/fast-target; selected movement variants). Phill answered `Then let's go.` No dilation run had begun.

The supplied transcript begins at turn 0000 with `[[start]]`; the resumed assistant immediately begins Aeon's control run with `Control first.` This is an exact continuity match to the CP009 endpoint.

### Repair 003 — RESOLVED
`ALT-COVERAGE-REPAIR-20261009-003` (CP009→CP010 provenance gap) is resolved by exact ordered repository-hosted source.

- Source begins at exact CP009 durable endpoint.
- Turn 0928 is the visible `[[sync]]` whose assistant response confirms merge through `ALT-CP-20261009-010 / ALT-SYNC-20261009-008` and the poolside sleeping endpoint.

### Repair 004 — RESOLVED
`ALT-COVERAGE-REPAIR-20261010-004` (CP010→CP011 provenance gap) is resolved by exact ordered repository-hosted source.

- Turns 0929–1184 follow directly after the CP010 sync.
- Turn 1184 exactly matches legacy `ALT-CP-20261010-011`: Phill and Minaga in the private Nevermore Level-100 inn side room; Minaga agrees to meet the team; Phill privately messages Villy `Can our new Independent director visit?`; Minaga does not know the intended destination is Villy's Divine Realm/beach house/pool.

### Repairs still pending
- `ALT-COVERAGE-REPAIR-20261007-001` — CP007→CP008 source-boundary overlap/adjacency ambiguity.
- `ALT-COVERAGE-REPAIR-20261007-002` — CP008→CP009 compacted literal span. The new source starts at the CP009 saved endpoint and does not contain the earlier missing Coalition-photo/tickle/causal-combat/bell/Stride-lead-up material.

Do not reconstruct either remaining span from checkpoint summaries.

---

## Deviation-reconciliation receipt — existing canon/rule restoration
**Status:** `APPLIED AS SAFEGUARDS; NOT CLASSIFIED AS NEW RULE CHANGES`.

The supplied transcript contains several user `[[...]]` corrections made after assistant drift. Review against live authority shows the following restore already-established facts/rules rather than creating new rules/retcons:

1. Vex input `-name: text` means Phill sends to that recipient; DMs and named-group traffic are visible only to participants unless deliberately shared.
2. OOC/meta limitations stay OOC; characters do not speak model/source limitations as in-world facts. Established but unquoted document/book detail may be hand-waved in narration when detail is irrelevant.
3. Art is female/she-her.
4. Villy does not freely disclose protected Bloodline/private-memory information to characters who do not already know it.
5. Jake is canonically an exceptional alchemist; recent research used him as expert peer/co-instructor.
6. Phill's established Vex-chat icon is 🦊.

Safeguards are consolidated at `character_sheets/00_DEVIATION_SAFEGUARDS.md` and routed through the current character-sheet index.

---

## Reference-layer currentization receipt
**Status:** `COMPLETE / NO NEW STORY RETCON`.

- Added `canons/ASCENDANT/vex_inc/` corporate dossier consolidating source-supported charter, governance, positions, responsibilities, compensation, signed terms, document/policy registry, divisions/IP and open corporate items. Unseen portions of Phill's ~360,530-page in-world document set are explicitly not fabricated.
- Added `canons/ASCENDANT/skill_sheets/` as a subordinate fast-reference mirror. File 02/02b remain authoritative.
- Added current character mirrors for Phill, Villy, Jake, Aeon, Eve/Nevermore, Artemis, Art, Mira and Minaga; routed by `character_sheets/00_Character_Sheets_INDEX.md`.

No ROOT story canon was changed.

---

## CANON-RENAME-20261010 — MAIN/ALT → ROOT/ASCENDANT
**Status:** `COMPLETE / ROUTING MIGRATION`.

- Story canon `MAIN` renamed to **ROOT**; folder moved `canons/MAIN/` → `canons/ROOT/`.
- Story canon `ALT` renamed to **ASCENDANT**; folder moved `canons/ALT/` → `canons/ASCENDANT/`.
- `control/branch_registry.yaml` now declares `primary: ASCENDANT` and records legacy IDs for both canons.
- GitHub branch `main` is unchanged.
- Historical checkpoint/sync/coverage identifiers retain their original `MAIN`/`ALT` prefixes for audit stability and are not new branch names.

## ALT-CP-20261011-012 — Post-CP011 finance/R&D, Court/Umbra, first date, partner-chat, Caleb repair, Haven return
**Date/session label:** 2026-10-11 — current live ASCENDANT session  
**Status:** `MERGED`  
**Starting story point:** `ALT-CP-20261010-011` — Phill and Minaga in the private Nevermore Level-100 inn side room; Minaga agreed to meet the Vex team; Phill had privately messaged Villy `Can our new Independent director visit?` and awaited the reply.  
**Ending story point:** Haven, Earth — Phill and Jake have just arrived by teleporter; Phill is in Vex fox form; they intend to meet Miranda; Miranda still believes Vex is Jake's fox companion; no Miranda conversation at this endpoint has occurred.

### Source Coverage Receipt
**Coverage status:** `SOURCE VERIFIED`.
- Exact literal source is now repository-hosted at `transcript_archive/source_imports/2026-10-11/Villy_Meets_Minaga_2026-10-11_deduplicated.md`, with integrity/order receipt `README_VILLY_MEETS_MINAGA_TRANSCRIPT_SOURCE.md` (1,180 retained ordered message blocks; 591 byte-identical consecutive duplicates removed from the 1,771-block raw export).
- The source starts at the CP011 endpoint with Villy's private reply to Phill's request to bring Minaga and ends with Phill and Jake arriving in Haven, Phill transformed into Vex, before any Miranda interaction. It supplies the literal source underlying these durable deltas.

### Current-state changes
- Scene moved through Nevermore/Vex finance and R&D work, Earth, Court of Shadows, an Umbra personal/date arc, partner-chat follow-up, Caleb apology, and back to Haven.
- Current endpoint is Haven with Jake; Phill is Vex; Miranda is the immediate intended contact.
- Phill is uninjured.
- All seven stored set-effect frameworks are ON; physical sets remain stored/unworn; +60,217 raw equipment allocation remains active.

### Factual changes — Vex Inc / finance / R&D
- **Morenaga accepted Finance Executive.** Terms established: 500,000 Credits/year; 0.50% Vex Inc parent equity over five years, quarterly at 0.025% per completed quarter; no cliff/performance condition; ordinary departure stops future vesting while vested ownership survives; misconduct consequences only through express process/repurchase terms; executive role does not create board authority; access remains subject to legitimate compartmentalization; outcome-focused hours and ability to hire/support staff if workload is unreasonable. The separate Minaga-guide 10%/foreword thread remains unfinalized. Registry transfer is not shown.
- **Founder operational override** clarified/applied as Phill's authorship/ownership/accountability: original decision, override, replacement decision and reason are documented; original role-holder is informed and does not inherit agreement/blame for Phill's replacement.
- Phill funded Vex Inc with a **25,000,000-Credit founder loan**: 0% interest; no fixed repayment date; repay only when safe for Vex; no equity/votes/authority created. Budget/authorization is not treated as expenditure.
- **Arnold accepted Head of Research & Development.** Terms established: 500,000 Credits/year; 0.50% parent equity; 8,000,000-Credit R&D authorization split 2m discretionary research / 2m staffing+infrastructure / 4m Project One reserve; staged research; legitimate hiring within remit/budget. Registry transfer not shown.
- **Project One** is a schematic/research project for a space-capable vessel using movement concepts analogous to connection manipulation and long-range transport. It is not built, flight-tested or established as a funded completed construction project.
- No Vex R&D facility has been built. Arnold was reviewing Phill's notes at his existing Fort workshop.

### Factual changes — Earth / Miranda
- Phill returned to Earth for the first time since the Tutorial during this cluster; no large nostalgia reaction is established.
- Real Arnold remains distinct from Tiny Arnold.
- Miranda/Haven prank boundary: Miranda understands **Vex as Jake's fox companion**, not Phill. Current return to Haven is because she wanted to meet Vex; do not leak the identity without in-story disclosure.

### Factual changes — Court of Shadows / Caleb / Umbra
- Phill and Jake infiltrated Court of Shadows headquarters without a simple teleport bypass; Caleb detected Phill near his office and later participated in a security debrief.
- Caleb is a **Judge of the Court of Shadows**. No exact grade/power set/title beyond Judge is established.
- Phill pitched Vex adversarial-security consulting. Umbra physically attended as founder/Mistress of Shadows and accepted a bounded Divine-Realm security test. Phill won cleanly by reaching the inner realm while retaining credible mobility/offensive threat before she could expel/immobilize him. No sovereignty/control/permanent permission was gained.
- Phill/Umbra mutual attraction became explicit; Umbra initiated a kiss/lip bite during the personal escalation.
- **Round 1 spar:** pursuit/assassination-style environment, nonlethal but real. Phill won by reaching credible sword-at-throat position. Wager transferred ownership of **Umbra's knives** to Phill. Exact knife count/design/properties and exact sword identity remain unestablished.
- **Round 2 spar:** Phill used Umbra's knives; all seven set frameworks were activated; Phill fought offensively with causal movement/Desolation and Jake-derived interruptive attack principles; the bounded Aizen-style feedback loop exposed Umbra to internally generated death possibilities, after which Phill held the knives at her throat. Umbra conceded. The technique remains a manually constructed private cognition trap, not a formal System skill and not unrestricted mind control.
- Umbra experienced genuine fear after round 2; Phill immediately stopped, dropped the knives, hugged/comforted her and stayed. They explicitly discussed fear, trust, choice and not using trust as entertainment. Umbra remained agentic and wanted him to stay.
- **“Umby” is accepted for Phill only.** Umbra explicitly rejected being categorized as prey; Phill accepted the correction.
- Vex/Court business concluded before the personal/date phase. Umbra approved official future contact about adversarial testing/training; no contract/price/scope/legal instrument is signed. Future business route is Eve/Commercial then appropriate Operations/Security/Legal review.

### Factual changes — first date / future relationship boundary
- Phill and Umbra mutually labeled the cake outing their **first date**. Caleb's recommendation was dense dark chocolate cake with ganache, rich/not overly sweet; business name/location is not established.
- Umbra wants a **second date** and Phill agreed to contact her; not scheduled yet. She wants less accidental audience and time to learn Phill outside combat/business.
- Phill/Umbra are **not established partners**. Umbra does not want to define a serious relationship on the same intense day as business/two fights.
- Umbra knows Phill has multiple partners. She is not interested in stealing him, being secret/on the side, or being an exception negotiated around existing relationships. If it becomes serious, she expects the required partner conversations before crossing that line.
- Partner-chat after the date: Mira, Art, Artemis and Eve have no current objection to continued dating/second date. Concerns preserved: pace; intensity is not automatically compatibility; continue ordinary getting-to-know-you time; discuss before commitments; keep Vex/Court business separate from romance.
- Umbra currently has **no divine Chosen**. Phill discussed the established theory of multiple Blessings and said Aeon supports his experimentation. Umbra agreed that if the experiments prove successful, she will have a serious future conversation about her vacant Chosen role. This is explicitly **not an offer or acceptance**.
- Umbra described a Chosen as requiring independent judgment, discretion, responsibility for their own actions, a Path of their own, willingness to disagree, and non-blind mutual trust rather than obedience.

### Factual changes — Caleb repair
- Phill later apologized directly to Caleb for making him uncomfortable during the Court/cake sequence.
- Caleb said he was mostly overwhelmed rather than genuinely angry, but specifically disliked being volunteered for the second-date cameo and being kept around while Phill/Umbra's affection escalated; he asked Phill not to treat his discomfort as entertainment.
- Caleb accepted the apology.

### Factual changes — Vex forms / governance culture
- Existing **V-series core forms** were clarified as already part of the company framework: `V-001` application to remove/reject form implementation; `V-003`–`V-007` grievance/complaint forms; `V-007` specifically covers complaints/grievances against forms, documentation, procedures or other bureaucratic measures; `V-010` resignation; `V-011` application to bypass V-010; `V-011b` appeal of a denied V-011; `V-012` application to complete V-010 or V-011 by proxy.
- People forms established/clarified: `P-007` People-assisted resignation; `P-007b` edge-case route for People itself, whose shown one-line wording is `Please see V-010`; `P-010` minor grievances.
- Phill used `P-010` for the joking but procedurally handled grievance that his partners were being mean while entirely justified; Art processed it confidentially, later disclosed it with Phill's permission, found grievance valid/harm minor/conduct justified, and recommended one cuddle/no discipline/Founder stop creating evidence against himself.
- Phill drafted `P-132` and filled `P-132b — Declaration of Intent to Pursue` as a possible early conflict-disclosure mechanism when the Founder intends to pursue a personal relationship with a client/prospective client. Eve found the concept potentially useful. **Draft status only; no formal adoption is established.**

### Relationship / portrayal persistence
- Umbra: dark elf; composed, terse, analytical, dryly amused, high-status, competitive, rational; explicit attraction to Phill; remains dangerous/independent and does not become automatically soft/agreeable. Vulnerability after round 2 does not erase agency.
- Phill↔Jake remains explicitly brother-like/best-friend/chosen-family and non-romantic. Existing platonic Adversarial Appreciation Hunt history remains unchanged.
- Altmar Empire bro-holiday remains planned but unscheduled; previously established traveling party/conditions are unchanged.

### Affected canonical files intended for sync
- `00_CURRENT_STATE.md`
- `02_Phill_Stat_Sheet.md`
- `01_Character_Bible.md`
- `03_Relationship_Map.md`
- `04_Timeline.md`
- `05_Open_Threads_and_Unfinished_Business.md`
- Vex Inc dossier files `00`, `03`, `04`, `05`, `06`, `08`
- current character mirrors / new dedicated mirrors for Phill, Morenaga, Arnold, Umbra and Caleb; index as needed
- `11_LIVE_SESSION_LEDGER.md`

### New/resolved threads
**New/open:** Umbra second date; possible future Umbra Chosen discussion conditional on successful multiple-Blessing experiment; Court security consulting prospect with no contract; Project One/R&D facility/research execution; exact physical location of Umbra's knives; P-132/P-132b draft review/adoption question.

**Resolved/advanced:** operational Finance is no longer solely handled by Phill after Morenaga's appointment; Arnold R&D leadership filled; Caleb discomfort/apology conversation completed and apology accepted; Umbra first date completed successfully.

### Corrections/retcons
- Live continuity correction: Caleb did **not** know about the private banana-contract idea; an assistant line implying he did was explicitly struck in-session. Do not canonize Caleb knowledge of that private discussion.
- User OOC correction established that none of the partner-chat participants except Art knew about Phill's initial P-010 grievance until Phill later authorized Art to disclose it.

### Uncertainties preserved
- Exact literal CP011→CP012 chat text is incomplete after compaction.
- Umbra's exact skills, grade, knife count/design/properties and Phill's wagered sword identity/properties remain unestablished.
- Umbra knives' exact present physical location after Phill dropped them is unresolved.
- Court HQ/training-area facility details beyond what was needed on-page remain unestablished.
- Arnold's 8m authorization is not expenditure; no facility/build completion is implied.
- P-132/P-132b remain drafts unless later formally adopted.

### Merge result
`MERGED` — `ALT-SYNC-20261011-010`. The recovered literal source was audited against this checkpoint; all listed safe targets were updated and reread. The CP011→CP012 explicit-GAP marker is superseded for this exact span by the 2026-10-11 source import. Earlier historical coverage repairs remain unchanged.

## ALT-CP-20261011-013 — Miranda meets Vex / hidden-identity friendship and prank war
**Date/session label:** 2026-10-11 — current live ASCENDANT session  
**Status:** `MERGED`  
**Previous checkpoint:** `ALT-CP-20261011-012` (MERGED via `ALT-SYNC-20261011-010`)  
**Starting story point:** Haven, Earth — Phill and Jake had just arrived; Phill was in Vex fox form; Miranda wanted to meet Vex and still believed Vex was Jake's fox companion; no Miranda interaction had yet occurred.  
**Ending story point:** Miranda's place in Haven — Phill remains Vex; Jake and Miranda are present; Miranda and Vex have established a hidden-identity friendship and bounded prank war. The current physical gag is the bright-pink sparkling desk plus repeated `OUR GLORIOUS LEADER` Jake banner, now showing a regal Jake with scepter, Sylphie nesting in his hair and a deep-crimson fur-mantled cape. Jake's latest in-story line is `I hate both of you.`

### Source coverage
- The exact story span occurred in the active chat after CP012 and remains visible in-session during this maintenance operation.
- This runtime does not expose the live conversation itself as a byte-verifiable exportable source file. Rather than manually reconstruct dozens of visible turns and risk pretending a copy is exact, the branch transcript receives an explicit provenance GAP marker for this span. Safe canon deltas are checkpointed conservatively here. If a literal chat export is later supplied, it may repair this coverage gap without changing already-supported canon.

### Current-state changes
- Current location is Miranda's place in Haven; present: Phill/Vex, Jake and Miranda.
- Miranda has now met Vex extensively but still does not know Vex is Phill.
- Meeting-Miranda objective completed; identity-prank/reveal thread remains open.
- Phill remains uninjured; no new level/title/rarity/resource/equipment-state change is established.

### Canon-significant changes — Miranda knowledge / Vex identity prank
- Miranda now treats Vex as a **fully intelligent person/friend**, not merely an animal/pet. She observed that Vex understands normal spoken language and can communicate deliberately through nods, head-shakes, paw-pats, yips and body language.
- Phill used established cognitive threads/sensory manipulation to present a convincing human-Phill figure arriving/departing while Vex remained present. The presented Phill said he was leaving; Jake received a passive ghost image of the presentation. Miranda accepted it as real, strengthening rather than breaking the hidden-identity premise. This is a demonstrated application of existing abilities, not a new named System skill.
- Phill deliberately allowed Shroud to present **`Vex — Fox — Level 119`** to Miranda. This is a chosen presentation-layer substitution, not Phill's true race/level. Miranda believes the presented line.
- Miranda observed Vex perform acrobatics, shadow movement, precise knife theft/throwing and defensive movement, including a knife embedded at an eye-equivalent point on a mannequin. She therefore knows Vex is dangerous/combat-capable despite the cute presentation.
- Vex indicated to Miranda that Jake is family, that he has other people he considers family, that he has a chosen home, and that he fears losing people he loves. Miranda attributes those disclosures to Vex, not Phill. When that fear became emotional and Vex teared up/curling into her, Miranda stopped questioning and comforted him without forcing further disclosure.
- Miranda and Vex explicitly/mutually settled on **friend** as their relationship framing. Vex indicated he genuinely likes Miranda rather than interacting only to annoy Jake.
- Miranda learned low-stakes Vex-persona preferences: strawberry cake is a favorite; Vex enjoys causing chaos, enjoys being underestimated, deliberately withholds how intelligent/capable he is, and has prank boundaries rather than treating cruelty as the point.

### Canon-significant changes — prank war
- Miranda challenged Vex to a prank war with explicit rules: **no real harm, no dragging uninvolved people into it, no breaking anything important; if one gets the other, retaliation is allowed**.
- Vex immediately opened by turning Miranda's desk bright pink with sparkles, then adding a portrait of Jake titled **`OUR GLORIOUS LEADER`**.
- Vex transformed supplied fabric into repeating propaganda imagery; subsequent revisions added Sylphie nesting in Jake's hair, a regal scepter pose, and a deep-crimson cape with fur mantling. Miranda actively collaborated/approved; Jake objected comedically.
- None of the current visual/physical gag changes were reverted before the checkpoint.

### Jake knowledge / role
- Jake continues to know Vex is Phill and knowingly participated in withholding the identity from Miranda. He received the ghost-image version of Phill's sensory presentation and understood the deception.
- No new Phill↔Jake relationship status is created; brother-like/best-friend/chosen-family/non-romantic remains unchanged.

### Mechanical / system changes
- **No new System skill, level, title, rarity, resource or equipment change.**
- Confirmed existing capability use only: Shroud presentation-layer substitution; cognitive-thread/sensory presentation; Vex fox-form combat/mobility.

### Open / resolved threads
**Resolved/advanced:** Miranda has now actually met Vex and accepted him as an intelligent friend.  
**Open:** Miranda still does not know Vex is Phill; reveal timing remains entirely for Phill. The Miranda↔Vex prank war is active.

### Corrections / retcons
- None in this checkpoint span.

### Affected canonical files intended for sync
- `00_CURRENT_STATE.md`
- `01_Character_Bible.md`
- `03_Relationship_Map.md`
- `04_Timeline.md`
- `05_Open_Threads_and_Unfinished_Business.md`
- `02_Phill_Stat_Sheet.md` (presentation/use clarification only; no numeric change)
- `character_sheets/current/Phill_Character_Sheet.md`
- `character_sheets/current/Jake_Thayne_Character_Sheet.md`
- new/current Miranda fast-reference mirror if created
- `11_LIVE_SESSION_LEDGER.md`
- active raw transcript (coverage GAP marker only; no reconstructed dialogue)

### Uncertainties preserved
- Exact duration of the Miranda visit is not converted into an in-world clock time.
- Whether the desk/banner changes are durable beyond the current scene is not generalized; they remain current until changed/reverted in-story.
- Miranda's apparent `Vex — Fox — Level 119` readout is presentation-layer information only; no inference is made about what other observers could pierce it.

### Merge result
`MERGED` — `ALT-SYNC-20261011-011`. Safe story/character/relationship/thread/mechanical-reference targets were updated and locally verified in the guarded sync. The missing literal transcript is tracked separately as `ALT-COVERAGE-REPAIR-20261011-005` and does not block supported canon from merging.

<<ASCENDANT_LEDGER_APPEND_ANCHOR>>

## ALT-COVERAGE-REPAIR-20261011-005 — CP012→CP013 literal transcript provenance
**Status:** `PENDING`  
**Scope:** transcript/source provenance only; safe canon from `ALT-CP-20261011-013` is merged under `ALT-SYNC-20261011-011`.  
**Gap:** the active runtime did not expose the CP012→CP013 ChatGPT conversation as a byte-verifiable exportable source file before checkpointing. A literal transcript GAP marker was appended rather than reconstructing dozens of turns manually and falsely calling them verified.  
**Repair condition:** if Phill later supplies an exact export containing this span, import it verbatim/order-verified, replace/supersede the GAP marker with a source receipt, and mark this coverage-repair item resolved. Do not alter already-supported story canon merely because source provenance is later repaired.

## ALT-SYNC-20261011-011 — CP013 Miranda/Vex safe-canon merge
**Checkpoint range:** `ALT-CP-20261011-013`  
**Status:** `COMPLETE — SAFE CANON MERGED / TRANSCRIPT PROVENANCE GAP TRACKED SEPARATELY`  

### Applied
- Current state advanced to Miranda's Haven scene and exact prank-art endpoint.
- Miranda knowledge boundary currentized: she regards Vex as an intelligent friend but still believes Vex and Phill are separate.
- Human-Phill sensory presentation, false `Vex — Fox — Level 119` Shroud presentation, and direct combat observations recorded without creating a new System skill or changing real stats.
- Miranda↔Vex friendship, emotional trust beat and bounded prank-war rules recorded in Character Bible/Relationship Map/current mirrors.
- Timeline extended with the durable meeting/prank events.
- Open-thread inventory updated: meeting accomplished; identity reveal and prank war remain open.
- Phill and Jake current mirrors updated; Miranda current knowledge mirror added and indexed.
- File 02 reread/currentized only for the demonstrated existing presentation-layer use; no level/title/rarity/stat/resource changes were made.

### Verification
- Guarded sync script requires exact anchors and performs post-write assertions across current state, File 02, Character Bible, Relationship Map, Timeline, Open Threads, current mirrors/index and ledger before committing.
- `ALT-CP-20261011-013` marked MERGED only after those local assertions pass.
- `ALT-COVERAGE-REPAIR-20261011-005` remains PENDING solely for literal transcript provenance.

### Left pending
- Historical coverage repairs `ALT-COVERAGE-REPAIR-20261007-001` and `ALT-COVERAGE-REPAIR-20261007-002`.
- New transcript provenance repair `ALT-COVERAGE-REPAIR-20261011-005`.
- All pre-existing open story/business threads not explicitly resolved by CP013.


---

## ALT-CP-20261012-014 — exact 2026-10-12 source checkpoint
**Status:** `MERGED`  
**Source:** `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_Clean_Transcript.md` (byte-verified source receipt; 1,430 retained ordered message blocks).  
**Boundary:** begins immediately after the prior Miranda/Vex prank-art endpoint and ends at Liora's answer to Scout's herb question at the Floor-26 overhang.

### Safe merged facts
- Post-Miranda prank aftermath, Palimpsest Arcana limits, eel-racing governance discussion, Academy standards, Founder compensation agreement, Sid's bounded internal prototype behavior, Eve-weave capacity/boundary, and the Floor-26 Scout/Liora sequence are merged only to the authority targets explicitly listed in ALT-SYNC-20261012-012 sections.
- Explicitly established OOC facts included: Academy coursework/evidence standards; Palimpsest Arcana formation; the ~0.10% comfortable Nevermore-awareness bandwidth; Liora's name; Sid's post-upgrade connection travel and its external-product exclusion.
- Proposals, jokes, unfinalized product ideas, unspecified equipment/creatures/infrastructure, and questions answered with uncertainty were deliberately retained as open or excluded rather than promoted to canon.

## ALT-SYNC-20261012-012 — source-backed safe-canon merge
**Status:** `MERGED`  
**Authority targets verified:** `00_CURRENT_STATE.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07_Rules_and_System_Mechanics.md`, `10_World_Glossary.md`, and required fast-reference mirrors.  
**Open/partial handling:** no unsupported proposed affinity powers, product launches, hiring decisions, identity revelations, or unnamed-party details were merged.
