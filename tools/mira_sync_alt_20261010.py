from pathlib import Path
import re
B=Path('canons/ALT')
SYNC='ALT-SYNC-20261010-009'
CP='ALT-CP-20261010-011'
def rd(p): return p.read_text(encoding='utf-8')
def wr(p,s): p.write_text(s,encoding='utf-8')
def prepend(path, block):
 p=Path(path); s=rd(p)
 if SYNC in s: return
 lines=s.splitlines(True); i=next((n for n,x in enumerate(lines) if x.lstrip().startswith('#')),0)+1
 lines.insert(i,'\n'+block.strip()+'\n\n'); wr(p,''.join(lines))

def rep(s,a,b):
 if a not in s: raise RuntimeError('missing anchor '+a)
 return s.replace(a,b,1)

state='''# ALT — 00_CURRENT_STATE

**BRANCH GUARD:** ALT persistent canon only. Never use this file to update MAIN.

## Save Metadata
- Branch ID: **ALT**.
- Last checkpoint ID: **ALT-CP-20261010-011**.
- Last fully merged safe-canon sync ID: **ALT-SYNC-20261010-009**.
- Pending ALT checkpoints: **0**.
- Pending coverage-repair items: **4** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261009-003`, `ALT-COVERAGE-REPAIR-20261010-004`).

## Exact Current Scene
- Current location: private side room of an inn on Nevermore Level 100.
- Present: Phill and Minaga. No team arrival/teleport has occurred.
- Minaga agreed to meet the Vex Inc team.
- Phill privately Vex-messaged Villy: **“Can our new Independent director visit?”**
- Exact endpoint: awaiting Villy's reply. Minaga does **not** know about Villy's beach house, pool, or that the intended destination is Villy's Divine Realm.

## Phill — Current Mechanical State
- Race/Class/Profession/native attributes remain File 02. Confirmed Transcendences remain **9**. Stable demonstrated cognition remains **1,024 concurrent threads**.
- New System title: **`[Cuddlebound]`**. Exact effects: **+5% comfort gained from consensual physical affection**; **minor resistance to discomfort caused by remaining in the same position for extended periods while cuddling**; those with a **strong mutual bond** find it **slightly easier to tell when Phill needs affection rather than advice**. Bonus condition `[Solidarity in Suffering]` fulfilled. Title only; no new skill/Transcendence/level/attribute/equipment/profession change.
- Phill's Vex-chat icon is **🦊**. Minaga has no established Vex-chat icon.

## Vex Inc — Current Organization
- **Vex Inc** is a System-recognized commercial organization founded by Phill. Founder Reserved Powers and Foundational Charter are active. System recognition is infrastructure/legitimacy, not endorsement, preferential distribution, quality certification, immunity, or authority over users.
- **Vex Publishing** and **Vex-Chat** are active internal divisions. Existing obligations/roles survive restructuring.
- Tiny Vex parent IP transfer/registration remains not explicitly completed. Mira personally owns Prototype Vex Plush Number One as compensation.
- Phill currently handles Finance operationally. Finance & Audit Director remains vacant.

### Board
- Phill — Founder Director.
- Villy — Governance & Legal Director.
- Jake — Operations & Risk Director.
- Minaga — Independent Director; active System appointment, one seat/one vote regardless of concurrent manifestations.
- Finance & Audit Director — vacant.

### Senior roles
- Villy — Strategy & Development Executive + Governance & Legal Director.
- Jake — Operations & Risk Director.
- Aeon — Legal & Governance Executive + Head of Editing, Vex Publishing.
- Eve/Nevermore — Commercial & Partnerships Executive.
- Artemis — Security & Risk Executive.
- Art — People Executive / Head of People.
- Mira — Marketing & Communications Executive.
- Minaga — Independent Director.
- Phill — Founder Director; currently handling Finance.

### Signed compensation / ownership arrangements
- Villy: 750,000 Credits/year Strategy salary; 1% annual Distributable Profit participation; 250,000 Director retainer; 1.00% parent equity grant, 0.20% immediately vested and remaining 0.80% quarterly over 8 years. Coconut Accord applies. Explicit System registry transfer completed: Villy 0.20% vested, Phill 99.80% at that moment.
- Jake: 250,000 Director retainer; 1% parent equity grant with 0.20% immediate contractual vesting + 0.80% quarterly over 8 years. Signed; later registry transfer not shown.
- Aeon: 750,000 salary + 250,000/year deferred comp; annual vesting, payable three years after vesting. No profit incentive/equity implied.
- Eve/Nevermore: 300,000 salary; reasonable duty transport/accommodation; 200,000 departmental budget; 0.50% parent equity over 5 years quarterly. Signed; registry transfer not shown.
- Artemis: 300,000 salary; 200,000 Security & Risk budget; 0.50% equity over 5 years quarterly; free discretionary access to future rest area once built. Signed; registry transfer not shown.
- Art: 300,000 salary; 200,000 People budget; 200,000 employee-welfare budget; 0.50% equity over 5 years quarterly. Signed; registry transfer not shown. Protected board escalation where Phill is the problem.
- Mira: 500,000 salary; 200,000 Marketing budget; 0.50% equity over 5 years quarterly; Prototype Vex Plush Number One personally transferred to her. Signed; registry transfer not shown.
- Minaga: 200,000 Director retainer; 0.50% parent equity vesting annually over 5 years at 0.10%/completed year. Signed; registry transfer not shown.

## Governance / Relationships
- Authority attaches to roles, not friendship, romance, ownership, reputation or divine status. Founder operational overrides are legible, reasoned and recorded; accountability transfers to Phill. This is distinct from Founder Reserved Powers.
- Phill has established romantic/intimate relationships with four senior-management members: **Mira, Art, Artemis, and Eve/Nevermore**. The board is aware. Relationships do not diminish role authority; relevant conflicts use established disclosure/review/recusal/escalation controls.
- Phill produced a roughly **360,530-page** governance/documentation set in a couple of hours. Employee Handbook exact line: **“Just because Phill did it, doesn't mean it was allowed”**. Page **276,050** is an established joke/reference for the governance principle against accepting unsupported Founder certainty.

## Minaga — Independent Director
- Minaga signed and was added through the System interface: one board seat/one vote. Concurrent manifestations remain one contracting person and cannot evade recusal/confidentiality/conflict duties.
- He has director access to board-matter documentation; broader access follows department-head request/reason/escalation controls, with Art as escalation where Phill/material Founder conflict is involved.
- He may add independent board topics. He values access to Vex educational/research output subject to confidentiality/creator rights/compartmentalization.
- His interview emphasized evidence/process over deference, recorded objections, proportional controls, present-focused sunk-cost review, process-vs-outcome distinction, and verification of Phill's precognition claims before reliance.
- He knows Phill has some precognitive capability but not necessarily the full canonical skill mechanics/name.
- He now knows Phill's established intimate relationship with Nevermore/Eve, Nevermore/Eve's Commercial & Partnerships role, and the four senior-management partners Phill identified.

## Nevermore Partnership — Proposal Only
- Proposed educational/distribution partnership: discounted Vex Publishing books for Nevermore resale; first access to new works; priority discussion window for future Vex Training Courses; recommendations rather than enforcement; quality/severance controls; tasteful Tiny Vex sign near entrance.
- No formal deal exists. **Wyrmgod owns Nevermore outright, rules its domain, outranks Minaga, and is final institutional authority**; ordinary commercial delegation/signature mechanics remain unestablished.
- Eve/Nevermore is currently drafting Vex Inc's proposal. Intended internal review includes Villy strategic review, Aeon legal/governance review, and board/conflict controls before presentation to Wyrmgod or an authorized delegate.

## Other Open Threads
- Combat-book revisions after Aeon review; Minaga-guide revisions after Morenaga review; Morenaga 10%/foreword thread.
- Time-dilated rest area: design only, not built; Art leads with Aeon/Artemis/Jake support; voluntary-use/privacy/temporal-wage safeguards required.
- System entity: conscious/individual entity discussion established; future choice conversation only if Phill can safely distinguish entity from constraints/function. No liberation plan.
- Preserve CP010 open threads unless explicitly resolved: Academy/Duskleaf prank; Aeon residence; Jake retreat; unread Jake reports; next alchemy goal; Villy private conversation only if Villy initiates; router default; outstanding Jake slap; Tiny Vex IP transfer; equity registry updates; Finance & Audit Director; succession planning; Nevermore negotiations.

## Exact Resume Point
Phill and Minaga are in the private Level-100 inn side room. Minaga agreed to meet the team. Phill privately asked Villy, **“Can our new Independent director visit?”** and awaits Villy's answer. Minaga does not yet know the intended destination is Villy's Divine Realm/beach house/pool.
'''
wr(B/'00_CURRENT_STATE.md',state)

prepend(B/'02_Phill_Stat_Sheet.md',f'''## ALT Current Mechanical Update — {SYNC}\n- Confirmed Transcendences remain **9**; stable demonstrated cognition remains **1,024 concurrent threads**.\n- **Title earned: `[Cuddlebound]`** — +5% comfort gained from consensual physical affection; minor resistance to discomfort from remaining in the same position for extended periods while cuddling; those sharing a strong mutual bond find it slightly easier to tell when Phill needs affection rather than advice. Bonus `[Solidarity in Suffering]` fulfilled. Title only; no other progression attached.''')
prepend(B/'01_Character_Bible.md',f'''## ALT Current Living-State Update — {SYNC}\nVex Inc is now System-recognized and active. Current roles: Phill Founder Director/current Finance handling; Villy Strategy & Development Executive + Governance & Legal Director; Jake Operations & Risk Director; Aeon Legal & Governance Executive + Head of Editing at Vex Publishing; Eve/Nevermore Commercial & Partnerships Executive; Artemis Security & Risk Executive; Art People Executive; Mira Marketing & Communications Executive; Minaga Independent Director. Finance & Audit Director remains vacant. Phill's established romantic/intimate partners among senior management are Mira, Art, Artemis and Eve/Nevermore; the board is aware and conflict controls apply. Minaga has no chosen Vex icon. Current scene is Phill/Minaga at Nevermore Level 100 awaiting Villy's answer to a private visit request; Minaga does not know the intended Divine-Realm/beach-house/pool destination.''')
prepend(B/'03_Relationship_Map.md',f'''## ALT Current Relationship Update — {SYNC}\n- Phill's established romantic/intimate partners in Vex Inc senior management are **Mira, Art, Artemis and Eve/Nevermore**. The board is aware. Personal relationships do not grant or reduce corporate authority; relevant conflicts use established controls.\n- Eve and Nevermore remain one continuous person/being and Phill's established partner.\n- Minaga is now Independent Director; he likes/respects Phill but defines independence as evidence-based judgment, not automatic contrarianism. He knows the above management relationships.\n- Employment/board roles do not convert personal realms, friendships, romances or private connections into Vex Inc resources.''')
prepend(B/'04_Timeline.md',f'''## ALT-SYNC-20261010-009 — Vex Inc / Minaga arc\n- Phill earned `[Cuddlebound]` during consensual poolside cuddling.\n- Vex Publishing formed with Aeon as Head of Editing; Vex Publishing and Vex-Chat later became internal divisions of newly founded **Vex Inc**.\n- Phill founded Vex Inc through a System entity, establishing its charter, Founder Reserved Powers and organization infrastructure. He also discussed the conscious entity's future ability to choose if safe separability can someday be understood; no liberation plan exists.\n- Phill produced ~360,530 pages of governance documentation and hired the current executive/board team recorded in current state. Finance & Audit Director remains vacant.\n- A Nevermore educational/distribution partnership is under development only; Eve/Nevermore is drafting, with Villy/Aeon/board review intended before Wyrmgod or an authorized delegate.\n- Phill interviewed Minaga at Nevermore Level 100; Minaga signed and was System-appointed Independent Director, one seat/one vote. Minaga learned Phill's Nevermore relationship, Nevermore's Commercial role, and the four senior-management partners identified by Phill.\n- Current endpoint: Minaga agreed to meet the team; Phill privately asked Villy whether the new Independent Director may visit and awaits reply. Minaga does not know the intended destination.''')
prepend(B/'05_Open_Threads_and_Unfinished_Business.md',f'''## ALT Current Open Threads — {SYNC}\n- Immediate: Villy has not yet answered Phill's private visit request for Minaga; Minaga does not know the intended Divine-Realm/beach-house/pool destination.\n- Vex Inc: Finance & Audit Director vacant; succession unfinished; Tiny Vex parent IP transfer/registration incomplete; later System-registry updates for signed equity grants unestablished.\n- Nevermore partnership: proposal only; Eve/Nevermore drafting; Villy/Aeon/board review and Wyrmgod/authorized-counterparty negotiation remain.\n- Time-dilated rest area: design only, not built.\n- Publishing: combat-book and Minaga-guide revisions remain.\n- Preserve CP010 open threads unless explicitly resolved.''')
prepend(B/'07_Rules_and_System_Mechanics.md',f'''## ALT Organization Mechanics Update — {SYNC}\n- Vex Inc is System-recognized, not System-endorsed; recognition supplies compatible organization infrastructure/records, not market preference, immunity or authority over users.\n- Authority is role/permission based, not granted by friendship, romance, ownership, divine status or reputation.\n- Vex Publishing and Vex-Chat are active internal divisions; restructuring cannot erase obligations.\n- Minaga's concurrent manifestations are one contracting person: one board seat/vote/compensation package and shared conflict/confidentiality duties.\n- `[Cuddlebound]` is a real System title; exact mechanics live in File 02 and do not imply standing physical-contact consent.\n- Vex-chat icon correction: Phill = 🦊. Minaga has no established icon.''')
prepend(B/'10_World_Glossary.md',f'''## ALT Current Glossary Additions — {SYNC}\n- **Vex Inc:** System-recognized commercial organization founded by Phill; parent organization for Vex Publishing and Vex-Chat.\n- **Vex Publishing:** internal Vex Inc division; Aeon is Head of Editing.\n- **Vex-Chat:** internal Vex Inc division with a documents function.\n- **Tiny Vex:** stylized seated orange-fox branding/logo; parent IP transfer/registration into Vex Inc remains uncompleted.\n- **Prototype Vex Plush Number One:** personally owned by Mira as compensation.\n- **Vex Training Courses:** design-stage concept only.\n- **Time-dilated rest area:** employee-benefit design only; not built.''')

# available mirrors
updates={'Phill_Character_Sheet.md':'Vex Inc Founder Director/current Finance handling; `[Cuddlebound]`; Vex icon 🦊; current Level-100 inn scene awaiting Villy reply.', 'Mira_Character_Sheet.md':'Marketing & Communications Executive of Vex Inc; personally owns Prototype Vex Plush Number One.', 'Art_Character_Sheet.md':'People Executive / Head of People of Vex Inc with protected escalation where Phill is the problem.', 'Artemis_Character_Sheet.md':'Security & Risk Executive of Vex Inc.', 'Nevermore_Eve_Character_Sheet.md':'Commercial & Partnerships Executive of Vex Inc; currently drafting proposed Nevermore partnership; relationship conflicts use governance controls.', 'Jake_Thayne_Character_Sheet.md':'Operations & Risk Director of Vex Inc.', 'Villy_Character_Sheet.md':'Strategy & Development Executive + Governance & Legal Director of Vex Inc; current pending private visit request from Phill for Minaga.', 'Aeon_Clok_Character_Sheet.md':'Legal & Governance Executive of Vex Inc and Head of Editing at Vex Publishing.'}
for fn,text in updates.items():
 p=B/'character_sheets'/fn
 if p.exists(): prepend(p,f'## ALT Current Update — {SYNC}\n- {text}')

# ledger metadata + receipt
p=B/'11_LIVE_SESSION_LEDGER.md'; s=rd(p)
s=rep(s,'- Last checkpoint ID: `ALT-CP-20261009-010`','- Last checkpoint ID: `ALT-CP-20261010-011`')
s=rep(s,'- Last successful sync ID: `ALT-SYNC-20261009-008`','- Last successful sync ID: `ALT-SYNC-20261010-009`')
s=rep(s,'- Last sync attempt: `ALT-SYNC-20261009-008 — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`','- Last sync attempt: `ALT-SYNC-20261010-009 — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`')
s=rep(s,'- Next checkpoint sequence: `011`','- Next checkpoint sequence: `012`')
s=rep(s,'- Pending coverage-repair items: `3`','- Pending coverage-repair items: `4`')
receipt='''\n\n### ALT-CP-20261010-011 — Vex Inc formation/governance/hiring/Minaga appointment\n**Date:** 2026-10-10  \n**Status:** `MERGED / SOURCE PARTIAL — SAFE DELTAS MERGED BY ALT-SYNC-20261010-009`\n- Post-CP010 continuation was substantially context-compacted before sync. Missing literal prose is not reconstructed; safe deltas are preserved in current state/domain updates. Provenance repair: `ALT-COVERAGE-REPAIR-20261010-004`.\n- `[Cuddlebound]` title established with exact effects in File 02.\n- Vex Inc founded/System-recognized; Vex Publishing and Vex-Chat are internal divisions; governance/Founder Reserved Powers/role authority established.\n- Current executive/board hires and signed compensation/equity arrangements are preserved in current state. Only Villy's 0.20% vested System-registry transfer was explicitly shown.\n- Nevermore partnership remains proposal only; Eve/Nevermore drafting; Villy/Aeon/board review intended; Wyrmgod final institutional authority, ordinary delegation unknown.\n- Minaga signed/System-appointed Independent Director, one seat/one vote; current knowledge/conflict/access principles preserved.\n- Exact endpoint: Level-100 inn side room; Minaga agreed to meet team; Phill privately asked Villy if new Independent Director may visit; awaiting reply; Minaga does not know destination.\n\n### ALT-COVERAGE-REPAIR-20261010-004 — CP010→CP011 compacted literal gap\n**Date:** 2026-10-10  \n**Status:** `PENDING / COVERAGE REPAIR`\nMissing literal post-CP010 visible prose/stable IDs are not reconstructed. Repair requires exact ordered export or explicit acceptance that the gap is unrecoverable.\n\n### ALT-SYNC-20261010-009\n**Date:** 2026-10-10  \n**Status:** `COMPLETE FOR SAFE CANON / VERIFIED TARGETS; COVERAGE REPAIRS PENDING`\n- CP011 safe deltas merged into ALT authorities and available mirrors. MAIN received no story/canon delta. Coverage repairs 001/002/003/004 remain PENDING.\n'''
if CP not in s:
 s=s.replace('<<ALT_LEDGER_APPEND_ANCHOR>>',receipt+'\n<<ALT_LEDGER_APPEND_ANCHOR>>',1)
wr(p,s)

# transcript: preserve gap only; do not reconstruct unavailable compacted prose.
p=B/'12_LIVE_RAW_TRANSCRIPT_PART2.md'; s=rd(p)
marker='## GAP — CP010 endpoint through CP011 sync boundary'
if marker not in s:
 s += '''\n\n## GAP — CP010 endpoint through CP011 sync boundary\n\n**Status:** `EXPLICIT GAP / DO NOT RECONSTRUCT`.\nThe post-CP010 live session continued through the Vex Inc formation/governance/hiring arc and Minaga interview before context compaction. Exact missing visible prose/stable IDs are unavailable. Safe story/canon deltas are captured in `ALT-CP-20261010-011`; they are not replacement transcript text. The later visible tail remains available in the active chat but is not rewritten here as a substitute for the missing earlier span.\n'''
wr(p,s)
print('ALT sync patch complete')
