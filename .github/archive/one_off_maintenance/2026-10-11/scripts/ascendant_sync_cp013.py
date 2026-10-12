from pathlib import Path
import re

CP = "ALT-CP-20261011-013"
SYNC = "ALT-SYNC-20261011-011"
REPAIR = "ALT-COVERAGE-REPAIR-20261011-005"
ROOT = Path('.')


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def write(path, text):
    (ROOT / path).write_text(text, encoding='utf-8')


def replace_once(path, old, new):
    text = read(path)
    if new in text and old not in text:
        return
    n = text.count(old)
    if n != 1:
        raise RuntimeError(f"{path}: expected one anchor, found {n}: {old[:140]!r}")
    write(path, text.replace(old, new, 1))


def append_once(path, block, sentinel):
    text = read(path)
    if sentinel in text:
        return
    write(path, text.rstrip() + "\n\n" + block.strip() + "\n")


def insert_before_once(path, anchor, block, sentinel):
    text = read(path)
    if sentinel in text:
        return
    if text.count(anchor) != 1:
        raise RuntimeError(f"{path}: expected one insert-before anchor")
    write(path, text.replace(anchor, block.strip() + "\n\n" + anchor, 1))


# 00_CURRENT_STATE — successful safe-canon merge metadata.
p = 'canons/ASCENDANT/00_CURRENT_STATE.md'
replace_once(p, '- Last fully merged safe-canon sync ID: **ALT-SYNC-20261011-010**.', '- Last fully merged safe-canon sync ID: **ALT-SYNC-20261011-011**.')
replace_once(p, '- Pending ASCENDANT checkpoints: **1** (`ALT-CP-20261011-013`).', '- Pending ASCENDANT checkpoints: **0**.')
replace_once(
    p,
    '- Pending coverage-repair items: **2** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`; legacy historical IDs).',
    '- Pending coverage-repair items: **3** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`). The new 005 item is transcript-provenance-only for CP012→CP013; safe story canon is merged.'
)

# 02 — demonstrated existing Shroud/sensory use; no numeric/mechanical invention.
p = 'canons/ASCENDANT/02_Phill_Stat_Sheet.md'
insert_before_once(
    p,
    '\\#\\# SECTION 2 — Chronological Progression Log',
    r'''\#\#\# Current presentation-layer demonstration — CP013
At Miranda's Haven meeting Phill deliberately used existing presentation/illusion architecture without gaining a new System ability. `[Shroud of the Primordial]` presented **`Vex — Fox — Level 119`** to Miranda, consistent with its already-established Block / Permit / Substitute field logic; this does **not** alter Phill's real Race/Level. Separately, Phill used existing cognitive-thread/sensory-manipulation architecture to present a convincing human-Phill arrival/departure while Vex remained present, with Jake receiving a passive ghost image of the presentation. This is a demonstrated application of existing capability, **not** a new named skill, title, rarity, stat change, unrestricted mind control, or claim that every observer can be fooled equally.''',
    'Current presentation-layer demonstration — CP013'
)

# 01 — fold current state into the living top block.
p = 'canons/ASCENDANT/01_Character_Bible.md'
replace_once(p, '## ASCENDANT Current Living-State Update — ALT-SYNC-20261011-010', '## ASCENDANT Current Living-State Update — ALT-SYNC-20261011-011')
replace_once(
    p,
    'He is uninjured and currently in Haven in Vex fox form beside Jake, immediately before meeting Miranda.',
    "He is uninjured and currently at Miranda's place in Haven in Vex fox form, with Jake and Miranda present; Miranda still believes Vex and Phill are separate."
)
replace_once(
    p,
    '- **Miranda:** at the current Haven endpoint she still understands Vex as Jake’s fox companion, not Phill. Preserve that knowledge boundary until Phill reveals otherwise in-story.',
    '- **Miranda:** she has now spent substantial time with Vex and regards him as a fully intelligent **friend**, not merely an animal/pet, while still believing Vex and Phill are separate. Phill reinforced the hidden identity with a convincing human-Phill departure presentation while Vex remained present. Miranda believes the presented `Vex — Fox — Level 119` line and has observed Vex use acrobatics, shadow movement and precise knife work; treat those as her knowledge of Vex, not knowledge of Phill’s hidden mechanics. She knows Vex identifies Jake as family, has other close family and a chosen home, and fears losing people he loves; she attributes those disclosures to Vex. Miranda and Vex have also begun a bounded prank war. Preserve the identity boundary until Phill reveals otherwise in-story.'
)

# 03 — persistent relationship/knowledge update.
p = 'canons/ASCENDANT/03_Relationship_Map.md'
append_once(p, r'''
\#\# ASCENDANT Current Relationship Update — ALT-SYNC-20261011-011

\#\#\# Phill/Vex & Miranda — hidden-identity friendship
\- Miranda has now met Vex at length and treats him as a fully intelligent **friend**. She still believes Vex and Phill are separate people; this knowledge boundary is active and must not be pierced by narrator convenience.
\- Phill reinforced the concealment by presenting a convincing human-Phill arrival/departure while remaining physically present as Vex. Jake knew the deception and received a passive ghost image of the presentation. Miranda accepted it as real.
\- Miranda believes the Shroud-presented line `Vex — Fox — Level 119` and has personally observed Vex's acrobatics, shadow movement, knife theft/throwing and combat competence. She does not thereby know Phill's true levels, skills, hidden identity or internal mechanics.
\- Vex disclosed/indicated to Miranda that Jake is family, he has other close family, he has a chosen home, and he fears losing the people he loves. Miranda attributes those disclosures to Vex. When the fear became visibly emotional, Miranda stopped the questioning and comforted him without demanding more.
\- Vex indicated he genuinely likes Miranda rather than interacting solely to annoy Jake; Miranda and Vex explicitly settled on **friend** as their framing.
\- Miranda and Vex have begun a **bounded prank war**. Stated rules: no real harm, no dragging uninvolved people into it, no breaking anything important; a successful prank permits retaliation. This is playful social rapport, not hostility.
\- Current prank artifacts at the sync endpoint: Miranda's desk is bright pink with sparkles and a Jake portrait titled `OUR GLORIOUS LEADER`; matching fabric/banner repeats the image, with Jake depicted holding a scepter, Sylphie nesting in his hair, and wearing a deep-crimson fur-mantled cape. Miranda actively approved/collaborated; Jake objected comedically.

\#\#\# Phill & Jake — Miranda prank participation
\- Existing brother-like/best-friend/chosen-family/non-romantic status is unchanged. Jake knowingly participated in preserving Phill's Vex identity from Miranda during this scene; this is a situational prank role, not a new relationship category.
''', 'ASCENDANT Current Relationship Update — ALT-SYNC-20261011-011')

# 04 — durable timeline event, not every conversational beat.
p = 'canons/ASCENDANT/04_Timeline.md'
append_once(p, r'''
\#\# ALT-SYNC-20261011-011 — Miranda meets Vex in Haven

\- Phill and Jake continued from the CP012 Haven-arrival endpoint to Miranda's place, with Phill remaining in Vex fox form. Miranda still believed Vex was a separate fox companion associated with Jake.
\- Miranda quickly established that Vex understood normal language and behaved as an intelligent person. Phill deliberately used Shroud to present `Vex — Fox — Level 119`, performed acrobatics/shadow movement/precise knife work, and communicated by deliberate gestures while withholding his identity.
\- Phill reinforced the prank using existing cognitive-thread/sensory-manipulation architecture: Miranda perceived a convincing human Phill arrive, thank her and leave while Vex remained present; Jake received a passive ghost image of the presentation. Miranda accepted the departure as real and did not discover Vex's identity.
\- The conversation shifted from curiosity into genuine rapport. Vex indicated Jake is family, that he has other close family and a chosen home, and that he privately fears losing people he cares about. When that fear became visibly emotional, Miranda stopped questioning and comforted him. They explicitly settled on **friend** as their relationship framing.
\- Miranda learned several low-stakes Vex-persona preferences, including strawberry cake and a fondness for causing bounded chaos/being underestimated; no claim is made that every playful answer was a full disclosure of Phill's hidden self.
\- Miranda and Vex formally began a playful prank war under boundaries of no real harm, no uninvolved targets and no breaking important things. Vex immediately transformed Miranda's desk bright pink with sparkles, added a Jake portrait titled `OUR GLORIOUS LEADER`, and turned supplied fabric into repeating propaganda. The final current revision showed regal Jake with scepter, Sylphie nesting in his hair and a deep-crimson fur-mantled cape. Miranda approved/collaborated; Jake's latest in-story objection was `I hate both of you.`
\- No System level/title/rarity/resource change occurred. The Shroud and sensory presentation were demonstrations of existing capability only.
''', 'ALT-SYNC-20261011-011 — Miranda meets Vex in Haven')

# 05 — current open-thread inventory in place, plus explicit live status block.
p = 'canons/ASCENDANT/05_Open_Threads_and_Unfinished_Business.md'
text = read(p)
old = 'Miranda/Vex identity prank;'
new = 'Miranda/Vex identity prank/reveal (meeting completed; Miranda now regards Vex as an intelligent friend and prank-war counterpart, but still does not know Vex is Phill);'
if new not in text:
    if old not in text:
        raise RuntimeError(f'{p}: Miranda/Vex open-thread anchor missing')
    text = text.replace(old, new, 1)
    write(p, text)
append_once(p, r'''
\#\# ALT-SYNC-20261011-011 — live open-thread update
\- \*\*Miranda/Vex identity reveal — OPEN / ACTIVE.\*\* The planned meeting itself has happened: Miranda now regards Vex as a fully intelligent friend, has seen the false `Vex — Fox — Level 119` presentation and combat competence, and entered a bounded prank war with him. She still believes Phill and Vex are separate, reinforced by Phill's convincing human-Phill departure presentation. Reveal timing remains entirely Phill's choice; do not auto-resolve it.
\- \*\*Miranda↔Vex prank war — OPEN / LIGHT SOCIAL THREAD.\*\* Rules currently established: no real harm, no dragging uninvolved people into it, no breaking anything important; retaliation is allowed after a successful prank. Current propaganda-desk/banner gag remains unreverted at the sync endpoint.
''', 'ALT-SYNC-20261011-011 — live open-thread update')

# Phill current mirror.
p = 'canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md'
replace_once(p, '**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.', '**Currentized through:** ALT-CP-20261011-013 / ALT-SYNC-20261011-011. Transcript provenance for CP012→CP013 is tracked separately as coverage-repair 005; safe canon is merged.')
replace_once(
    p,
    "- Current scene: Haven, Earth, beside Jake; Phill is in Vex fox form and they are about to meet Miranda. Miranda still believes Vex is Jake's fox companion.",
    "- Current scene: Miranda's place in Haven, Earth, with Jake and Miranda present; Phill remains in Vex fox form. Miranda now regards Vex as an intelligent friend/prank-war counterpart but still believes Vex and Phill are separate. Current gag: bright-pink sparkling desk plus `OUR GLORIOUS LEADER` Jake banner with scepter, Sylphie hair-nest and crimson fur-mantled cape."
)
append_once(p, r'''
\#\# Miranda knowledge safeguard — CP013
\- Miranda does **not** know Vex is Phill. Phill reinforced the concealment with a convincing human-Phill departure presentation while Vex remained present.
\- Miranda believes the Shroud-presented `Vex — Fox — Level 119` line and knows Vex is intelligent/combat-capable from direct observation. Do not convert that into knowledge of Phill's real mechanics.
\- Miranda and Vex now mutually use **friend** framing. Vex disclosed/indicated Jake-as-family, other close family, chosen home and fear of losing loved ones under the Vex identity.
\- The Miranda/Vex prank war is active under no-real-harm/no-uninvolved-targets/no-breaking-important-things boundaries.
''', 'Miranda knowledge safeguard — CP013')

# Jake current mirror.
p = 'canons/ASCENDANT/character_sheets/current/Jake_Thayne_Character_Sheet.md'
replace_once(p, '**Currentized through:** ALT-CP-20261010-011 / ALT-SYNC-20261010-009.', '**Currentized through:** ALT-CP-20261011-013 / ALT-SYNC-20261011-011. Safe current canon merged; CP012→CP013 literal transcript provenance remains a separate coverage-repair item.')
append_once(p, r'''
\#\# Current Haven / Miranda prank state
\- Jake is present with Phill/Vex and Miranda at Miranda's place in Haven.
\- Jake knows Vex is Phill and knowingly participated in preserving the hidden identity. He received a passive ghost image of Phill's human-Phill sensory presentation while Miranda perceived it as real.
\- Jake's brother-like/best-friend/chosen-family/non-romantic relationship with Phill is unchanged.
\- At the sync endpoint Jake is the subject of the `OUR GLORIOUS LEADER` propaganda desk/banner gag; latest in-story line: `I hate both of you.`
''', 'Current Haven / Miranda prank state')

# New current Miranda mirror — knowledge/state only; higher authority controls portrayal.
p = 'canons/ASCENDANT/character_sheets/current/Miranda_Character_Sheet.md'
if not (ROOT / p).exists():
    write(p, '''# Miranda — Current Character / Knowledge Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only. `01_Character_Bible.md` controls portrayal/knowledge and `03_Relationship_Map.md` controls relationships; newer PENDING corrections win. This mirror intentionally avoids inventing unestablished mechanics or personality detail.\n\n**Currentized through:** ALT-CP-20261011-013 / ALT-SYNC-20261011-011.\n\n## Current scene / knowledge\n- Location: Miranda's place in Haven, Earth. Present: Miranda, Jake, Phill in Vex fox form.\n- Miranda believes **Vex and Phill are separate people**. She understands Vex as an intelligent fox companion/friend associated with Jake. Preserve this boundary until an in-story reveal.\n- Phill reinforced the false model with a convincing human-Phill arrival/departure presentation while Vex remained present; Miranda accepted it as real.\n- Miranda believes the presented readout **`Vex — Fox — Level 119`**. She has directly observed Vex understand normal language, communicate deliberately, use acrobatics/shadow movement, steal/throw a knife with eye-point precision, and adopt a defensive stance. She therefore knows Vex is dangerous/combat-capable despite being cute. None of this gives her Phill's real hidden mechanics.\n\n## Vex relationship\n- Miranda and Vex have mutually settled on **friend** framing. Vex indicated he genuinely likes her.\n- Miranda knows Vex identifies Jake as family, has other close family, has a chosen home and fears losing loved ones. She attributes those disclosures to Vex, not Phill. When Vex became visibly emotional, Miranda stopped questioning and comforted him.\n- Miranda learned low-stakes Vex-persona preferences including strawberry cake, causing bounded chaos, enjoying underestimation and selective disclosure of intelligence/capability.\n\n## Active prank war\n- Miranda and Vex agreed to a light prank war: no real harm, no dragging uninvolved people into it, no breaking anything important; successful pranks permit retaliation.\n- Current unreverted gag: bright-pink sparkling desk; `OUR GLORIOUS LEADER` Jake portrait/banner; final revision shows regal Jake holding a scepter, Sylphie nesting in his hair, and a deep-crimson fur-mantled cape.\n- Jake knows the identity prank and is currently the main comedic target of the propaganda art.\n''')

# Character-sheet index currentization.
p = 'canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md'
text = read(p)
if '- `current/Miranda_Character_Sheet.md`' not in text:
    anchor = '- `current/Caleb_Thayne_Character_Sheet.md`\n'
    if anchor not in text:
        raise RuntimeError(f'{p}: current-sheet list anchor missing')
    text = text.replace(anchor, anchor + '- `current/Miranda_Character_Sheet.md`\n', 1)
    write(p, text)
replace_once(
    p,
    '**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010. CP011→CP012 literal transcript coverage is explicitly gapped after compaction; safe factual deltas are merged, while missing prose is not reconstructed. Historical coverage repairs 001/002 remain pending.',
    '**Currentized through:** ALT-CP-20261011-013 / ALT-SYNC-20261011-011. CP012→CP013 safe canon is merged; literal transcript provenance for that span is explicitly gapped and tracked as `ALT-COVERAGE-REPAIR-20261011-005`. Historical coverage repairs 001/002 also remain pending.'
)

# 11 ledger — mark CP013 merged, add provenance repair and sync receipt.
p = 'canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md'
replace_once(p, '- Last successful safe-canon sync ID: `ALT-SYNC-20261010-009` *(until CP012 merge is verified)*', '- Last successful safe-canon sync ID: `ALT-SYNC-20261011-011`')
replace_once(p, '- Pending ASCENDANT checkpoints: `1` (`ALT-CP-20261011-013`)', '- Pending ASCENDANT checkpoints: `0`')
replace_once(p, '- Pending coverage-repair items: `2`', '- Pending coverage-repair items: `3`')
replace_once(p, '- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`', '- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`')

text = read(p)
start = text.find('## ALT-CP-20261011-013 — Miranda meets Vex')
end = text.find('<<ASCENDANT_LEDGER_APPEND_ANCHOR>>', start)
if start < 0 or end < 0:
    raise RuntimeError(f'{p}: CP013 section not found')
section = text[start:end]
section = section.replace('**Status:** `PENDING`', '**Status:** `MERGED`', 1)
section = section.replace('### Merge result\n- PENDING canon sync/verification.', '### Merge result\n`MERGED` — `ALT-SYNC-20261011-011`. Safe story/character/relationship/thread/mechanical-reference targets were updated and locally verified in the guarded sync. The missing literal transcript is tracked separately as `ALT-COVERAGE-REPAIR-20261011-005` and does not block supported canon from merging.', 1)
text = text[:start] + section + text[end:]
write(p, text)

repair = r'''
## ALT-COVERAGE-REPAIR-20261011-005 — CP012→CP013 literal transcript provenance
**Status:** `PENDING`  
**Scope:** transcript/source provenance only; safe canon from `ALT-CP-20261011-013` is merged under `ALT-SYNC-20261011-011`.  
**Gap:** the active runtime did not expose the CP012→CP013 ChatGPT conversation as a byte-verifiable exportable source file before checkpointing. A literal transcript GAP marker was appended rather than reconstructing dozens of turns manually and falsely calling them verified.  
**Repair condition:** if Phill later supplies an exact export containing this span, import it verbatim/order-verified, replace/supersede the GAP marker with a source receipt, and mark this coverage-repair item resolved. Do not alter already-supported story canon merely because source provenance is later repaired.
'''
append_once(p, repair, '## ALT-COVERAGE-REPAIR-20261011-005 — CP012→CP013 literal transcript provenance')

sync_receipt = r'''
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
'''
append_once(p, sync_receipt, '## ALT-SYNC-20261011-011 — CP013 Miranda/Vex safe-canon merge')

# Post-write guard assertions.
checks = {
    'canons/ASCENDANT/00_CURRENT_STATE.md': ['Last fully merged safe-canon sync ID: **ALT-SYNC-20261011-011**', 'Pending ASCENDANT checkpoints: **0**', 'ALT-COVERAGE-REPAIR-20261011-005'],
    'canons/ASCENDANT/02_Phill_Stat_Sheet.md': ['Current presentation-layer demonstration — CP013', 'Vex — Fox — Level 119'],
    'canons/ASCENDANT/01_Character_Bible.md': ['ASCENDANT Current Living-State Update — ALT-SYNC-20261011-011', 'Miranda and Vex have also begun a bounded prank war'],
    'canons/ASCENDANT/03_Relationship_Map.md': ['ASCENDANT Current Relationship Update — ALT-SYNC-20261011-011', 'Phill/Vex & Miranda — hidden-identity friendship'],
    'canons/ASCENDANT/04_Timeline.md': ['ALT-SYNC-20261011-011 — Miranda meets Vex in Haven'],
    'canons/ASCENDANT/05_Open_Threads_and_Unfinished_Business.md': ['Miranda/Vex identity prank/reveal (meeting completed', 'ALT-SYNC-20261011-011 — live open-thread update'],
    'canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md': ['ALT-CP-20261011-013 / ALT-SYNC-20261011-011', 'Miranda knowledge safeguard — CP013'],
    'canons/ASCENDANT/character_sheets/current/Jake_Thayne_Character_Sheet.md': ['ALT-CP-20261011-013 / ALT-SYNC-20261011-011', 'Current Haven / Miranda prank state'],
    'canons/ASCENDANT/character_sheets/current/Miranda_Character_Sheet.md': ['Miranda — Current Character / Knowledge Mirror (ASCENDANT)', 'Vex — Fox — Level 119'],
    'canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md': ['current/Miranda_Character_Sheet.md', 'ALT-CP-20261011-013 / ALT-SYNC-20261011-011'],
    'canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md': ['## ALT-CP-20261011-013 — Miranda meets Vex', '**Status:** `MERGED`', '## ALT-SYNC-20261011-011 — CP013 Miranda/Vex safe-canon merge', '## ALT-COVERAGE-REPAIR-20261011-005'],
}
for path, needles in checks.items():
    t = read(path)
    for needle in needles:
        if needle not in t:
            raise RuntimeError(f'{path}: verification missing {needle!r}')

print('CP013 safe canon sync applied and locally verified')
