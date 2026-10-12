from pathlib import Path
import re

CP = "ALT-CP-20261011-013"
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
        raise RuntimeError(f"{path}: expected one anchor, found {n}: {old[:120]!r}")
    write(path, text.replace(old, new, 1))


def regex_once(path, pattern, replacement, sentinel):
    text = read(path)
    if sentinel in text:
        return
    text2, n = re.subn(pattern, replacement, text, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"{path}: regex anchor failed: {pattern[:120]!r}")
    write(path, text2)


def append_before_anchor(path, anchor, block, sentinel):
    text = read(path)
    if sentinel in text:
        return
    if text.count(anchor) != 1:
        raise RuntimeError(f"{path}: expected one append anchor")
    write(path, text.replace(anchor, block.strip() + "\n\n" + anchor, 1))


def append_once(path, block, sentinel):
    text = read(path)
    if sentinel in text:
        return
    write(path, text.rstrip() + "\n\n" + block.strip() + "\n")


# 00_CURRENT_STATE — exact checkpoint endpoint only.
p = 'canons/ASCENDANT/00_CURRENT_STATE.md'
replace_once(p, '- Last checkpoint ID: **ALT-CP-20261011-012**.', '- Last checkpoint ID: **ALT-CP-20261011-013**.')
replace_once(p, '- Pending ASCENDANT checkpoints: **0**.', '- Pending ASCENDANT checkpoints: **1** (`ALT-CP-20261011-013`).')

regex_once(
    p,
    r'## Exact Current Scene\n.*?(?=## Phill — Current Mechanical State)',
    '''## Exact Current Scene
- Current location: **Miranda's place in Haven, Earth**.
- Present: **Phill in Vex fox form, Jake, Miranda**.
- Miranda has now met Vex at length. She still believes **Vex is a separate intelligent fox companion/friend associated with Jake**, not Phill.
- Phill reinforced the concealment by using his established cognitive-thread/sensory-manipulation architecture to present a convincing human-Phill departure while Vex remained present; Jake passively received a ghost image of the presentation. Miranda accepted the departure as real. This is a demonstrated use of existing capabilities, not a new named skill.
- Miranda has observed Vex understanding normal language, answering through gestures, displaying an apparent Shroud presentation of **`Vex — Fox — Level 119`**, using shadow movement, acrobatics and precise knife throwing, and behaving as a fully intelligent person. The displayed level/race line is a chosen presentation, **not Phill's actual mechanical level/race**.
- Miranda and Vex have mutually treated each other as **friends**. Miranda knows Vex identifies Jake as family, has other close family, has a chosen home, and privately fears losing people he cares about; she attributes those disclosures to Vex, not Phill.
- A light prank war is now active between Miranda and Vex under stated boundaries: no real harm, no dragging uninvolved people into it, and no breaking anything important; successful pranks permit retaliation.
- Current prank props have not been reverted: Miranda's desk is bright pink with sparkles and a Jake portrait titled **`OUR GLORIOUS LEADER`**; matching fabric/banner repeats the image, with Jake depicted regally holding a scepter, Sylphie nesting in his hair, and wearing a deep-crimson fur-mantled cape.
- Exact story endpoint: Miranda has just presented/admired the completed propaganda art while Jake objected; Jake's latest line was **`I hate both of you.`** Phill then issued OOC `[[sync]]`.

''',
    'Current location: **Miranda\'s place in Haven, Earth**.'
)

replace_once(
    p,
    '- Miranda has already encountered the Vex fox identity under the running prank premise that Vex is Jake\'s fox companion. Current scene returns Phill/Jake to Haven because Miranda wanted to meet Vex.',
    '- Miranda has now spent substantial time with Vex under the prank premise that Vex is a separate intelligent fox companion/friend associated with Jake. She does **not** know Vex is Phill. Phill also presented a convincing human-Phill departure while Vex remained present, reinforcing the false model. Miranda now regards Vex as a friend and active prank-war counterpart.'
)

replace_once(
    p,
    '- Preserve previously open items unless explicitly resolved: combat-book revisions; Minaga-guide revisions; Morenaga 10%/foreword; time-dilated rest area design; System-entity future choice conversation; Academy/Duskleaf prank; Aeon residence; Jake retreat; unread Jake reports; next alchemy goal; Villy private conversation only if Villy initiates; outstanding Jake slap; Tiny Vex IP transfer; equity registry updates; succession planning; Nevermore negotiations; Altmar trip scheduling.',
    '- Miranda/Vex identity prank remains **ACTIVE**: the meeting occurred, friendship/prank-war rapport is established, but Miranda still does not know Vex is Phill and no reveal is scheduled.\n- Preserve previously open items unless explicitly resolved: combat-book revisions; Minaga-guide revisions; Morenaga 10%/foreword; time-dilated rest area design; System-entity future choice conversation; Academy/Duskleaf prank; Aeon residence; Jake retreat; unread Jake reports; next alchemy goal; Villy private conversation only if Villy initiates; outstanding Jake slap; Tiny Vex IP transfer; equity registry updates; succession planning; Nevermore negotiations; Altmar trip scheduling.'
)

regex_once(
    p,
    r'## Exact Resume Point\n.*\Z',
    '''## Exact Resume Point
Phill remains in **Vex fox form at Miranda's place in Haven**, with Miranda and Jake present. Miranda still believes Vex and Phill are separate; she regards Vex as an intelligent friend and has entered a bounded prank war with him. The bright-pink sparkling desk and the `OUR GLORIOUS LEADER` propaganda banner currently remain as last presented. Jake's latest in-story line is `I hate both of you.` Resume from there without revealing Vex's identity unless Phill does so in-story.
''',
    "Jake's latest in-story line is `I hate both of you.`"
)

# Ledger metadata + PENDING checkpoint.
p = 'canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md'
replace_once(p, '- Last checkpoint ID: `ALT-CP-20261011-012`', '- Last checkpoint ID: `ALT-CP-20261011-013`')
replace_once(p, '- Next checkpoint sequence: `013`', '- Next checkpoint sequence: `014`')
replace_once(p, '- Pending ASCENDANT checkpoints: `0`', '- Pending ASCENDANT checkpoints: `1` (`ALT-CP-20261011-013`)')

checkpoint = r'''
## ALT-CP-20261011-013 — Miranda meets Vex / hidden-identity friendship and prank war
**Date/session label:** 2026-10-11 — current live ASCENDANT session  
**Status:** `PENDING`  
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
- PENDING canon sync/verification.
'''
append_before_anchor(p, '<<ASCENDANT_LEDGER_APPEND_ANCHOR>>', checkpoint, '## ALT-CP-20261011-013 — Miranda meets Vex')

# Raw transcript — explicit gap, not reconstructed dialogue.
p = 'canons/ASCENDANT/12_LIVE_RAW_TRANSCRIPT_PART2.md'
append_once(p, r'''
## GAP — CP012→CP013 Miranda/Vex Haven scene — 2026-10-11
**Status:** `EXPLICIT GAP / DO NOT RECONSTRUCT`.
The current runtime did not expose the active ChatGPT conversation as a byte-verifiable exportable transcript source before `ALT-CP-20261011-013`. The visible scene remained available in active context during checkpointing, but manually recreating dozens of turns here would violate the literal-transcript rule by pretending a hand-built copy was verified source.

Safe durable deltas are captured conservatively in `ALT-CP-20261011-013`. This marker is **not replacement dialogue/narration**. If Phill later supplies an exact chat export, it may be imported to repair this coverage gap without changing supported canon.

- Start: `ALT-CP-20261011-012` — Haven arrival; Phill in Vex fox form beside Jake; Miranda had not yet interacted in the resumed scene.
- End: `ALT-CP-20261011-013` — Miranda's place; Miranda still believes Vex and Phill are separate; Miranda/Vex friendship and prank war established; current gag is the bright-pink desk plus `OUR GLORIOUS LEADER` Jake banner with scepter, Sylphie hair-nest and crimson fur-mantled cape; Jake's latest in-story line is `I hate both of you.`
''', '## GAP — CP012→CP013 Miranda/Vex Haven scene — 2026-10-11')

# Guard checks after mutation.
state = read('canons/ASCENDANT/00_CURRENT_STATE.md')
ledger = read('canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md')
transcript = read('canons/ASCENDANT/12_LIVE_RAW_TRANSCRIPT_PART2.md')
assert 'Last checkpoint ID: **ALT-CP-20261011-013**' in state
assert 'Pending ASCENDANT checkpoints: **1** (`ALT-CP-20261011-013`)' in state
assert '## ALT-CP-20261011-013 — Miranda meets Vex' in ledger
assert '**Status:** `PENDING`' in ledger.split('## ALT-CP-20261011-013 — Miranda meets Vex',1)[1]
assert '## GAP — CP012→CP013 Miranda/Vex Haven scene — 2026-10-11' in transcript
print('CP013 checkpoint patch applied and locally verified')
