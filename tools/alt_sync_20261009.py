from pathlib import Path
R=Path('.')

def f(x): return R/x

def app(path,mark,text):
 p=f(path); s=p.read_text()
 if mark not in s:
  p.write_text(s.rstrip()+"\n\n"+text.strip()+"\n")

def rep(path,a,b):
 p=f(path); s=p.read_text()
 if a in s: p.write_text(s.replace(a,b,1))
 elif b not in s: raise RuntimeError(f"missing anchor: {path}")

state='''# ALT — 00_CURRENT_STATE

**BRANCH GUARD:** ALT persistent canon only. Never use this file to update MAIN.

## Save Metadata
- Branch ID: **ALT**.
- Last checkpoint ID: **ALT-CP-20261009-010**.
- Last fully merged safe-canon sync ID: **ALT-SYNC-20261009-008**.
- Pending ALT checkpoints: **0**.
- Pending coverage-repair items: **3** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261009-003`).

## Exact Current Scene
- Current location: poolside at **Villy's completed beach house in Villy's Divine Realm**.
- Immediate group: Phill, Mira, Art, Goddess Artemis, Jake and Villy. Valdemar briefly walked outside, saw Villy cuddling Jake, and returned inside; his exact indoor activity is unestablished.
- Phill voluntarily took a break after several weeks of intensive alchemy. Mira, Art and Artemis are cuddled around him on a lounger. Villy is cuddling Jake and giving him head scratches; Jake admitted enjoying both and explicitly asked Villy not to stop.
- **Exact endpoint:** Phill fell asleep in Mira/Art/Artemis's arms, radiating comfort, safety and happiness. Do not advance time until the next user action.

## Phill — Current Mechanical State
- Race/Class/Profession/native attributes remain File 02. No new level, attribute, title, equipment, profession level or Free Point change in CP010.
- Confirmed Transcendences: **9**; newest remains `[Stride Through Cause and Connection] — Transcendent`.
- **1,024 distinct cognitive threads are now the current stable demonstrated capacity**, superseding the earlier 512 stable point. No System notification/new skill accompanied the increase.
- Manual Aizen-like cognitive-illusion technique: Phill can act as a medium for another person's thoughts and provide many accelerated concurrent cognitive threads, creating a coherent subjective sensory/social experience without actual time dilation or puppeting choices. Jake experienced about five subjective minutes in about two external seconds. Do not assume this works on Eve/Nevermore.
- Phill swore on his Path not to use this technique on friends outside agreed situations. This is a profound personal/Path oath; no standardized System enforcement is established.
- `[Shroud of the Primordial]` remains a presentation/interrogation layer. Phill additionally demonstrated routing Record-view attempts through Shroud and severing Shroud's connection to himself so only deliberately returned presentation information is exposed; underlying Records are not rewritten.

## Villy — Private Router / Trust
- Private experiment established a perfect-memory-related bloodline interface. Exact Villy bloodline details are confidential to outsiders. Returned information is memory/perception, not objective truth.
- Phill/Villy built an external-only, fail-closed access router at the edge of Villy's Truesoul/bloodline interface. Villy is sole controller/off-switch; Phill has no creator privilege/backdoor. Closing severs the route. A soulshape warning layer alerts Villy to approaches. 1,024-thread and drill-style tests did not deliver payload before Villy closed access. This is bounded evidence, not universal defense.
- One nearby structural element was recognized by Villy but not explained; Phill does not know what it is/does.
- Trust deepened because Phill repeatedly stopped rather than exploit access. Phill offered to listen if Villy ever wants to talk without fixing/digging/querying; Villy asked him to keep the offer open. Topic remains unspecified.

## Villy Beach House / Order
- Villy approved the coastline site/design; Phill/Villy completed the house together using the same broad relationship/Realm-accommodation approach demonstrated in Artemis's Realm. No universal build authority is established.
- Completed: two distinct alchemy labs, large aquatic complex, four distinct slides, outdoor bar, stocked kitchen/storage, coconut/tiny-umbrella reserves, and an ornate **towel throne never for sitting**.
- Phill/Villy raided Villy's own Order stores for ordinary food/drink/house supplies; exact quantities unestablished.
- Phill joined the Order via the palm-out repeated `token` gag and received **Dark Green**, highest standard token rank. Villy later received **Gold** through the same gag. Jake used `report` and received unread incident/inventory paperwork; exact contents unknown.
- Future Academy prank planned only: Villy disguised as ordinary student beside Phill, normal discipline only, ideally sent to Headmaster Duskleaf, using palm-out `extra credit`. No class has occurred.

## Alchemy Training
- Villy's beach house has a teaching lab distinct from his personal lab. Phill may inspect/experiment with teaching-lab materials; personal-lab contents remain off-limits absent permission.
- Over several weeks Phill built a structured alchemy database: ingredient properties; treatment/preparation outcomes; yield/waste/contamination; property retention/modification/exposure; interactions/conditions; failed predictions; confidence and unknowns.
- Epistemic layers: **observation → Identify output → repeated experimental support → explanatory model**. Models lose to the first three; uncertainty stays qualified; wrong predictions remain recorded.
- Phill treats alchemy like a hunt and designs cheap discriminating tests intended to kill explanations. Villy teaches bluntly/Socratically and expects evidence-based disagreement.
- Jake is canonically an **exceptional alchemist** and acts as genuine expert peer/co-instructor, with an instinctive/perception-led style distinct from Phill's structured experimentation and Villy's deep theory/experience.
- Phill formulated/brewed his **first mana potion** from fundamentals, then iteratively isolated variables, mapped tradeoffs/interactions/failure boundaries, improved repeatability and adapted to natural ingredient variation. No new System alchemy skill/profession evolution/level/title/rarity occurred.

## Social / Open Threads
- Mira, Art and Artemis remain Phill's girlfriends. During the alchemy weeks they periodically pulled him out for food/rest/fun; Phill ultimately chose a break because he missed them and wanted to be with them without also staring at a root.
- Jake's current Villy cuddle/head-scratch consent is scene-specific, not blanket standing consent.
- Open: Academy/Duskleaf prank; Aeon residence in Artemis's Realm (approved in principle, not built); Jake future retreat concept (no permission/build); unread Jake reports; next alchemy lesson/goal; Villy private conversation only if Villy initiates; router default long-term open/closed policy.
- Prior outstanding 17h16m Jake slap is not silently resolved merely from vague elapsed-time narration; only explicit played/resolved timing settles it.

## Exact Resume Point
Phill is asleep poolside at Villy's beach house in Mira/Art/Artemis's arms, safe/comfortable/happy. Villy remains nearby with Jake; Valdemar is inside after noping out of the scene.
'''
f('canons/ALT/00_CURRENT_STATE.md').write_text(state)

# Ledger checkpoint + sync.
p=f('canons/ALT/11_LIVE_SESSION_LEDGER.md'); s=p.read_text()
s=s.replace('Last checkpoint ID: `ALT-CP-20261007-009`','Last checkpoint ID: `ALT-CP-20261009-010`').replace('Last successful sync ID: `ALT-SYNC-20261007-007`','Last successful sync ID: `ALT-SYNC-20261009-008`').replace('Last sync attempt: `ALT-SYNC-20261007-007 — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`','Last sync attempt: `ALT-SYNC-20261009-008 — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`').replace('Next checkpoint sequence: `010`','Next checkpoint sequence: `011`').replace('Pending coverage-repair items: `2`','Pending coverage-repair items: `3`')
entry='''### ALT-CP-20261009-010 — cognitive/realm/privacy/Order/alchemy/beach-house continuation
**Date:** 2026-10-09  
**Status:** `MERGED / SOURCE PARTIAL — SAFE DELTAS MERGED BY ALT-SYNC-20261009-008`

#### Source coverage
A substantial post-CP009 span was context-compacted before this sync. Safe deltas are preserved from active continuity plus the visible continuation; missing literal pre-compaction prose/stable IDs are **not reconstructed**. Provenance-only repair: `ALT-COVERAGE-REPAIR-20261009-003`.

#### Safe deltas
- Phill's stable demonstrated cognition reached **1,024 threads**; no System progression event.
- Manual cognitive-illusion technique established: accelerated concurrent thought medium, not time dilation/puppeting; Jake ~5 subjective minutes/~2 external seconds; Path oath bars use on friends outside agreed situations; do not generalize to Eve.
- Shroud presentation routing expanded without rewriting Records.
- Private Villy memory-interface work exposed a perfect-memory-related interface and privacy vulnerability; details confidential. Phill/Villy built an external-only fail-closed router solely controlled by Villy, with no Phill backdoor and a soulshape warning layer. One nearby structure remains unexplained to Phill. Trust deepened; Phill's non-intrusive listening offer remains open if Villy initiates.
- Villy's approved Divine-Realm beach house was completed and stocked: two labs, aquatic complex/four slides, bar, kitchen/storage, coconut/tiny-umbrella reserves, towel throne never for sitting.
- Order gag: Phill joined via repeated `token` and holds **Dark Green**; Villy later got **Gold**; Jake got unread reports via `report`. Future disguised-Academy/Duskleaf/`extra credit` prank planned, not executed.
- Beach-house teaching-lab arc lasted several weeks. Phill built a structured experimental database, preserved observation/Identify/repeated-evidence/model separation, treated alchemy like a hunt, and learned under blunt/Socratic Villy plus expert alchemist Jake. Phill formulated a basic mana potion from fundamentals and iteratively mapped causes/tradeoffs/failure boundaries/ingredient variation. No System alchemy progression.
- Exact endpoint: Phill voluntarily left the lab because he missed Mira/Art/Artemis, then fell asleep poolside in their cuddle, safe/happy. Villy cuddled Jake; Jake admitted enjoying the cuddle/head scratches and asked Villy not to stop. Valdemar saw the scene and returned inside.

### ALT-COVERAGE-REPAIR-20261009-003 — CP009→CP010 compacted literal gap
**Date:** 2026-10-09  
**Status:** `PENDING / COVERAGE REPAIR`
Missing literal pre-compaction dialogue is not reconstructed. Repair requires exact ordered export or explicit acceptance that the gap is unrecoverable.

### ALT-SYNC-20261009-008
**Date:** 2026-10-09  
**Status:** `COMPLETE FOR SAFE CANON / VERIFIED TARGETS; COVERAGE REPAIRS PENDING`
- CP010 safe deltas merged into long-term ALT authorities and mirrors.
- Higher-authority files updated before character mirrors.
- MAIN received no story delta.
- Coverage repairs 001/002/003 remain PENDING.

<<ALT_LEDGER_APPEND_ANCHOR>>'''
s=s.replace('<<ALT_LEDGER_APPEND_ANCHOR>>',entry); p.write_text(s)

# Higher-authority currentizations.
app('canons/ALT/02_Phill_Stat_Sheet.md','ALT-SYNC-20261009-008 — cognition / Shroud / alchemy currentization','''### ALT-SYNC-20261009-008 — cognition / Shroud / alchemy currentization
- Current stable demonstrated cognitive capacity is **1,024 concurrent threads**, superseding the earlier 512 stable point; no System progression event accompanied it.
- Manual cognitive-illusion technique uses accelerated concurrent thought threads as a medium; it is not time dilation, does not puppet choices, is not a System skill, and is not generalized to Eve/Nevermore. Phill's Path oath bars use on friends outside agreed situations.
- Shroud can be used as the presentation endpoint for Record-view attempts while Phill severs its direct connection to himself; this changes access/presentation, not underlying Records.
- Several weeks of first-principles alchemy produced learned methodology and basic mana-potion formulation competence, but no new System alchemy skill/profession evolution/level/title/rarity.''')
rep('canons/ALT/02_Phill_Stat_Sheet.md',"During the continuing consensual Eve/Nevermore shared-weave state and subsequent Valdemar training, Phill's cognitive-thread load acclimated further. **512 distinct cognitive threads are now stable** and settle almost effortlessly; above 512 remains usable but increasingly costly. Valdemar then trained depth/compression until one thread could keep up with his live combat information burden where roughly 256 had previously been required merely to track him. Phill also established state/context handoff between threads. These are trained cognitive developments, not raw capacity created by this skill and not a separate System notification.","During the continuing consensual Eve/Nevermore shared-weave state and subsequent Valdemar training, Phill first stabilized **512 distinct cognitive threads**. Later active-resistance/domain/cognitive work raised the current stable demonstrated capacity to **1,024 distinct threads**. Valdemar's depth/compression result and state/context handoff remain established. These are trained cognitive developments, not raw capacity created by this skill and not a separate System notification.")
app('canons/ALT/01_Character_Bible.md','ALT-SYNC-20261009-008 — portrayal currentization','''## ALT-SYNC-20261009-008 — portrayal currentization
- Phill now treats alchemy like a hunt: evidence, discriminating tests, failed-prediction retention, attempts to disprove his own explanations. This is learned methodology, not sudden master expertise.
- Villy teaches Phill bluntly/Socratically: no answer-machine behavior; call unsupported reasoning wrong/stupid; point toward the hole/variable; expect self-correction and evidence-based disagreement.
- Jake must remain a canonically **exceptional alchemist** and genuine expert peer/co-instructor; never portray his alchemy input as accidental amateur luck.
- Villy's bloodline-memory/router details are private to those actually informed. Phill's listening offer remains open only if Villy initiates; topic unknown.
- Current endpoint is domestic: Phill asleep happily/safely in Mira/Art/Artemis's poolside cuddle. Jake's acceptance of Villy's cuddle/head scratches is specific consent for that scene, not blanket permission.''')
app('canons/ALT/03_Relationship_Map.md','ALT-SYNC-20261009-008 — relationship currentization','''## ALT-SYNC-20261009-008 — relationship currentization
- Phill↔Mira/Art/Artemis: all remain romantic partners; after weeks of lab fixation Phill voluntarily took a break because he missed them, ending asleep in their poolside cuddle.
- Phill↔Villy: trust deepened through the private privacy-router work because Phill repeatedly stopped rather than exploit access. Phill's non-intrusive listening offer remains open if Villy chooses; subject unspecified.
- Villy↔Jake: existing patron/Chosen/friend continuity unchanged. Jake voluntarily accepted Villy's poolside cuddle/head scratches, admitted enjoying them and asked Villy not to stop; do not generalize beyond the scene.
- Phill↔Jake: brother/friend continuity unchanged; Jake is a genuine expert alchemy peer/co-instructor.''')
app('canons/ALT/04_Timeline.md','ALT-SYNC-20261009-008 — post-CP009 continuation','''## ALT-SYNC-20261009-008 — post-CP009 continuation
- Phill's stable cognition reached 1,024 threads; he developed a consent-sensitive manual cognitive-illusion technique (not time dilation/System skill) and swore on his Path not to use it on friends outside agreed situations.
- Private Phill/Villy memory-interface work led to a Villy-controlled external-only fail-closed privacy router and deeper trust; exact bloodline/interface details remain confidential.
- Villy's Divine-Realm beach house was approved, built and stocked. Phill joined the Order via `token` (Dark Green); Villy later got Gold; Jake got unread reports. Academy/Duskleaf/`extra credit` prank planned only.
- Several weeks of first-principles alchemy followed in Villy's teaching lab with Jake as expert peer/co-instructor. Phill formulated a basic mana potion from fundamentals and learned repeatable experimental formulation without System progression.
- Phill then voluntarily took a break, cuddled poolside with Mira/Art/Artemis and fell asleep safe/happy. Villy cuddled Jake; Jake admitted enjoying the head scratches. Valdemar noped back inside.''')
app('canons/ALT/05_Open_Threads_and_Unfinished_Business.md','ALT-SYNC-20261009-008 — open threads','''## ALT-SYNC-20261009-008 — open threads
- Villy Academy/Duskleaf disguise prank + palm-out `extra credit`: planned, not executed.
- Alchemy continuation: fundamentals/mana-potion lesson complete; next harder lesson/goal not selected.
- Villy router long-term default open/closed policy not fully finalized; private conversation door only if Villy initiates.
- Aeon research residence in Artemis's Realm approved in principle, not built. Jake future retreat concept has no permission/site/build.
- Jake's incident/inventory reports remain unread; exact contents unknown.''')
app('canons/ALT/06_Resolved_Threads.md','ALT-SYNC-20261009-008 — resolved threads','''## ALT-SYNC-20261009-008 — resolved threads
- Villy beach house: site/design approved, built and stocked.
- Villy external privacy router: built, connected, handed solely to Villy and tested fail-closed; future policy/unknown-attack research remains open.
- Phill joining the Order: completed via `token`; Dark Green token. Villy separately holds Gold.
- First mana-potion fundamentals lesson: completed; Phill can formulate/adapt a basic mana potion from understood principles, while broader mastery remains ongoing.''')
app('canons/ALT/07_Rules_and_System_Mechanics.md','ALT-SYNC-20261009-008 — bounded mechanics','''## ALT-SYNC-20261009-008 — bounded mechanics
- **Manual cognitive illusion:** not System skill/time dilation. Phill supplies accelerated concurrent thought threads; target choices remain theirs. Jake: ~5 subjective minutes/~2 external seconds. Do not universalize to Eve. Path oath bars use on friends outside agreed situations.
- **Villy router:** external-only, fail-closed, Villy sole authority/off-switch, no Phill backdoor/storage/query authority; closing severs route. Soulshape warning layer tested. 1,024-thread/drill attacks failed before closure; bounded evidence only.
- **Shroud routing:** Identify/Record-view attempts may be routed into Shroud presentation while direct connection to Phill is severed; presentation/access changes, underlying Records do not.
- **Alchemy epistemics:** observation → Identify output → repeated experimental support → explanatory model. Models yield to evidence; uncertainty remains qualified; failed predictions remain. Phill has basic repeatable mana-potion formulation competence but Villy/Jake remain vastly more experienced; practice alone grants no System progression.''')
app('canons/ALT/10_World_Glossary.md','ALT-SYNC-20261009-008 — beach house / Order tokens','''## ALT-SYNC-20261009-008 — beach house / Order tokens
- **Villy beach house:** completed on approved Divine-Realm coastline; two labs, aquatic complex/four slides, bar, stocked kitchen/storage, coconut/tiny-umbrella reserves, towel throne never for sitting.
- **Order token hierarchy:** White → Bronze → Silver → Gold → Black → Dark Green; Dark Green is highest standard rank. Phill holds Dark Green; Villy's gag-issued token is Gold.
- `token`/`report` were specific admissions-bureaucracy gags, not general Order procedure.''')

# Mirrors after authorities.
app('canons/ALT/character_sheets/Phill_Character_Sheet.md','ALT-SYNC-20261009-008 — currentization','''## ALT-SYNC-20261009-008 — currentization
- Stable demonstrated cognition: **1,024 threads**; no System progression event.
- Manual cognitive-illusion technique is learned/consent-sensitive, not time dilation/System skill; Path oath bars use on friends outside agreed situations.
- Several weeks of first-principles alchemy under Villy with Jake as expert peer/co-instructor; Phill has formulated a basic mana potion from fundamentals. No System alchemy progression.
- Current endpoint: asleep poolside at Villy's beach house in Mira/Art/Artemis's arms, safe/comfortable/happy.''')
app('canons/ALT/character_sheets/Villy_Character_Sheet.md','ALT-SYNC-20261009-008 — currentization','''## ALT-SYNC-20261009-008 — currentization
- Private bloodline/memory-interface details remain confidential. Villy solely controls the installed external privacy router; Phill has no backdoor. One nearby structural element remains unexplained to Phill.
- Trust with Phill deepened through repeated restraint; Phill's listening offer remains open if Villy chooses, subject unspecified.
- Beach house complete/stocked; towel throne never for sitting. Villy holds a gag-issued **Gold** Order token.
- Teaching style with Phill is blunt/Socratic, evidence-first and anti-answer-machine.''')
app('canons/ALT/character_sheets/Jake_Thayne_Character_Sheet.md','ALT-SYNC-20261009-008 — currentization','''## ALT-SYNC-20261009-008 — currentization
- Preserve Jake as a canonically **exceptional alchemist** and genuine expert peer/co-instructor under Villy; his alchemy suggestions are expert input, not amateur luck.
- Jake has unread incident/inventory reports from the `report` gag; contents unknown.
- Poolside: Jake voluntarily remained in Villy's cuddle, admitted enjoying cuddle/head scratches and asked Villy not to stop. Scene-specific consent only.''')

app('canons/ALT/12_LIVE_RAW_TRANSCRIPT_PART2.md','ALT-CP-20261009-010 SOURCE-PARTIAL RECEIPT','''## ALT-CP-20261009-010 SOURCE-PARTIAL RECEIPT — 2026-10-09
A substantial continuation after CP009 was context-compacted before this sync. Exact missing literal user/assistant prose and stable IDs are unavailable; **do not reconstruct or paraphrase them as transcript**. Safe deltas are recorded conservatively in CP010; provenance repair `ALT-COVERAGE-REPAIR-20261009-003` remains PENDING. Exact current endpoint: Phill asleep poolside at Villy's beach house in Mira/Art/Artemis's cuddle; Villy nearby with Jake, who admitted enjoying the cuddle/head scratches; Valdemar had returned inside.''')

f('canons/ALT/transcript_archive/ALT_SYNC_20261009_RECEIPT.md').write_text('''# ALT sync receipt — 2026-10-09\n\nCheckpoint `ALT-CP-20261009-010`; sync `ALT-SYNC-20261009-008`. Safe deltas merged into ALT authorities/mirrors. Missing pre-compaction literal transcript was not reconstructed; provenance repair 003 remains PENDING. MAIN received no story delta.\n''')
