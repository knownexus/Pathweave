from pathlib import Path
import re

ROOT = Path('canons/ASCENDANT')
SYNC = 'ALT-SYNC-20261012-013'
CP = 'ALT-CP-20261012-015'


def read(rel):
    return (ROOT / rel).read_text(encoding='utf-8')


def write(rel, text):
    (ROOT / rel).write_text(text, encoding='utf-8')


def append_once(rel, marker, block):
    p = ROOT / rel
    text = p.read_text(encoding='utf-8')
    if marker not in text:
        if not text.endswith('\n'):
            text += '\n'
        text += '\n' + block.strip() + '\n'
        p.write_text(text, encoding='utf-8')

# Preserve exact visible tail after the repository-hosted 22:13:52 source import.
append_once('12_LIVE_RAW_TRANSCRIPT_PART3.md', '## CP015 exact visible live-chat tail', r'''
## CP015 exact visible live-chat tail

**Source boundary:** continues immediately after the repository-hosted 22:13:52 Comedic Dialogue Scene continuation, Part 8, where Liora says `You're in the party.` The following message bodies are copied from the still-visible live conversation in exact order.

USER:
*I wiggle happily*
YAY

ASSISTANT:
*Liora laughed softly as Scout wiggled against her shoulder.*

Liora: “Yay?”

*She looked at the others.*

Liora: “Very dignified.”

Support: “Extremely.”

Frontliner: “Fearsome adventurer.”

*Tavian gave Scout a solemn nod.*

Tavian: “Welcome to the party.”

A beat.

Tavian: “Try not to outlevel me before Floor Twenty-Seven.”

*Liora’s fingers gave Scout one gentle scratch behind the ear.*

Liora: “No promises.”

USER:
WHAT ON FLOOR 27?

USER:
[[sync]]
''')

# Current state metadata: story endpoint already checkpointed correctly.
rel = '00_CURRENT_STATE.md'
text = read(rel)
text = text.replace('- Last fully merged safe-canon sync ID: **ALT-SYNC-20261012-012**.', '- Last fully merged safe-canon sync ID: **ALT-SYNC-20261012-013**.')
text = text.replace('- Pending ASCENDANT checkpoints: **1** (`ALT-CP-20261012-015`).', '- Pending ASCENDANT checkpoints: **0**.')
text = text.replace('- Pending coverage-repair items: **4** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261012-006`). The 005 and 006 items are transcript-provenance-only; safe story canon may merge independently when supported.', '- Pending coverage-repair items: **3** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`). `ALT-COVERAGE-REPAIR-20261012-006` was resolved during ALT-SYNC-20261012-013 by the repository-hosted 22:13:52 source import plus the exact visible live-chat tail in Part 3.')
write(rel, text)

# File 02: no real progression change; add only supported current mechanics.
rel = '02_Phill_Stat_Sheet.md'
text = read(rel)
text = text.replace('Section 1 is verified current through ALT-CP-20261012-014 / ALT-SYNC-20261012-012 in ASCENDANT.', 'Section 1 is verified current through ALT-CP-20261012-015 / ALT-SYNC-20261012-013 in ASCENDANT.')
write(rel, text)
append_once(rel, '## ALT-SYNC-20261012-013 — Scout/Tavian Floor-26 mechanical currentization', r'''
## ALT-SYNC-20261012-013 — Scout/Tavian Floor-26 mechanical currentization
- Phill's authoritative real progression remains **Human (C) 346 / Relentless Hunter of Desolation 349 / Crafter of Worthy Prey 343**, with **9 confirmed Transcendences** and **1,024 stable demonstrated cognitive threads**. No real Phill level, attribute, title, rarity, Free Point, resource-pool or Transcendence change is established by CP015.
- During the Floor-26 mouse cover, `[Shroud of the Primordial]` now presents **`Field mouse — Level 6`**. This is presentation-layer substitution only; the apparent promotion from Level 5 to Level 6 is not actual progression.
- **Palimpsest Arcana — demonstrated structural vocabulary expansion:** after directly observing and understanding Tavian's Force structures, Phill reproduced bounded Force-like *behaviors* with his own Arcane mana: compact barriers, tiny floating planes/platforms, vector redirection, guided/curved projectiles, relative-position planes and low-force control effects. This is the existing learn-the-structure principle in action; it does **not** grant Force or Air affinity, Tavian's skill, staff conditioning, Records, conceptual dominion or authority.
- Current mouse-scale equipment includes **Trailmouse Mantle — Rare** and **Trailmouse Provision Pouch — Uncommon**. The mantle is a self-sizing weather-resistant cloak with mild environmental protection, subtle anti-fall anchoring/grip, tiny inner pocket and Scout-chosen Liora ranger insignia. The pouch keeps a small quantity of ordinary food/gathered materials dry/fresh and has mild anti-loss anchoring. Neither is established as a meaningful C-grade combat amplifier.
- The real System evolution in the Tavian teaching sequence belongs to **Tavian**, not Phill: `[Vector Cage]` evolved into `[Vector Dominion] — Rare`.
''')

# Character Bible: portrayal and knowledge boundaries.
append_once('01_Character_Bible.md', '## ASCENDANT Current Character Update — ALT-SYNC-20261012-013', r'''
## ASCENDANT Current Character Update — ALT-SYNC-20261012-013

### Liora — Floor-26/27 party context
- **Elf ranger, Level 224.** Competent, perceptive, practical and increasingly affectionate toward the field mouse she knows as **Scout**, while remaining protective rather than infantilizing.
- She learned Scout's tapped Morse alphabet plus numbers and `?` well enough to handle ordinary short exchanges and takes his warnings/route judgments seriously because they have repeatedly been useful.
- Liora believes Scout's cover story that the forest is his home and that he did not know Nevermore or levels. She does **not** know Scout is Phill and must not infer hidden identity/capabilities without in-story evidence.
- Their current bond is close **non-romantic companionship**: Scout said he likes Liora and wants to stay; Liora reciprocated and told him to stay. She has said `He's with me.` Mutual protection is explicit; Liora's durable correction is **helpful does not mean expendable**.
- Liora explicitly accepted Scout into her party at the Floor-26 reward area. Scout chose her ranger insignia for his Trailmouse Mantle.
- Bow specifics beyond Liora being an archer/ranger remain private/unestablished. Phill's standing etiquette against intrusive analysis of another archer's bow/technique remains applicable.

### Tavian — Floor-26/27 party context
- **Male caster, Level 221.** Primary affinity **Force**, secondary affinity **Air**. Exact race, wider spell list, personal history, staff name/rarity/materials and other biography remain unestablished.
- Tavian is competent, technically serious, dryly funny and teachable. Scout refined an already capable mage; he did not expose Tavian as incompetent.
- His C-grade staff is an important focus but not a crutch or spell-storage device. He can cast without it and deliberately practices doing so. `Stick Man` mildly annoys him but is friendly banter.
- Tavian accepted Scout as a teacher/friend and internalized **always ask why**. His favorite `[Vector Cage]` evolved to `[Vector Dominion] — Rare` after he reformulated it around only the vector relationships actually needed.
- Tavian knows only what Scout has shown/tapped in-story and does not know Scout is Phill.

### Liora's original party
- Liora 224 / frontliner 227 / Tavian 221 / support 218 entered Nevermore together at Floor 1 and have climbed continuously as a normal four-person progression party. Their goal is to push as deep as reasonably possible, gain levels/rewards/Records and improve as a team. No special Floor-26 faction mission is established.
- Frontliner/support names, races, exact classes/skills and personal histories remain unestablished.
''')

# Relationship map.
append_once('03_Relationship_Map.md', '## ASCENDANT Current Relationship Update — ALT-SYNC-20261012-013', r'''
## ASCENDANT Current Relationship Update — ALT-SYNC-20261012-013

### Scout & Liora
- Floor-26 rapport developed into explicit **non-romantic close companionship and party membership**. Scout told Liora he likes her and wants to stay; Liora reciprocated, told him to stay, and later stated `He's with me.`
- Mutual protection is reciprocal rather than ownership: Scout protects Liora; Liora protects Scout. Her durable boundary is **helpful does not mean expendable**.
- Scout chose Liora's ranger insignia as the Trailmouse Mantle emblem, associating himself specifically with her.
- Liora explicitly welcomed Scout into the party at the Floor-26 reward area. The bond may be described as affectionate/adoption-like companionship, but it is **not romantic** and should not be overdefined as ownership.
- Knowledge wall remains strict: Liora believes Scout's forest-home / doesn't-know-Nevermore-or-levels cover and does not know he is Phill.

### Scout & Tavian
- A friendly teacher/student-peer rapport formed around magic. Scout's questions/demonstrations helped Tavian refine first-principles casting; Tavian's `[Vector Cage]` evolved to `[Vector Dominion] — Rare` during the lesson.
- Tavian sincerely accepted Scout's offer to teach and accepts `always ask why`. `Stick Man`/Teaching Mouse banter is friendly; Tavian remains a competent mage with independent expertise.

### Phill & Eve/Nevermore
- During the mouse excursion, the established romantic/mate relationship received an affectionate reaffirmation through the consensual weave. Phill sent intense love and `yours`; Eve answered that she is **choosing** Phill, reciprocated `yours`, and rejected treating the relationship as something with an assumed expiration date.
- This is reaffirmation of the existing relationship, **not** a new exclusivity promise, ownership claim or change to weave consent/agency boundaries.
''')

# Timeline.
append_once('04_Timeline.md', '## ASCENDANT Timeline Addition — ALT-CP-20261012-015', r'''
## ASCENDANT Timeline Addition — ALT-CP-20261012-015
- On Nevermore Floor 26, Scout deepened his bond with Liora, completed enough tapped Morse instruction for ordinary short communication, told her he likes her and wants to stay under his cover identity, and received reciprocal affection/permission to stay. Mutual protection was reaffirmed.
- The ordinary four-person party's run context became explicit: Liora 224, frontliner 227, Tavian 221, support 218; together since Floor 1 on a continuous Nevermore progression run.
- Scout and Tavian conducted a first-principles magic lesson covering mana structure, visibility/color, efficient minimum structure, spell packaging and focus use. Tavian's Force/Air affinities and staff mechanics became established. After Tavian reformulated his favorite spell around only needed vector relationships, `[Vector Cage]` evolved to **`[Vector Dominion] — Rare`**.
- Phill, still concealed as Scout, demonstrated Palimpsest Arcana reproducing understood Force-like *structural behaviors* without gaining Tavian's affinities/skill/authority. Scout's fake Shroud line advanced to **`Field mouse — Level 6`** as cover-story promotion; no real Phill progression occurred.
- The combined group continued across Floor 26 using safer rocky/hard-ground routes, avoided unnecessary combat and gave a territorial `[Stonehide Ridgebeast — Level 231]` wide space. A `[Bristletail Forager — Level 206]` was fed once at distance. Rootmaw signs reinforced hard-ground routing.
- Floor 26 was completed. Reward chests produced Stonebound Greaves (frontliner), Field Apothecary Kit (support), Compressed Gale Crystal (Tavian), Pathfinder's Quiver (Liora), and a **Trailmouse Provision Pouch — Uncommon** for Scout.
- Liora explicitly accepted Scout into the party. Exact endpoint: at the Floor-26 reward/transition area Scout asked **`WHAT ON FLOOR 27?`**; Floor-27 content is not yet established.
''')

# Open threads.
append_once('05_Open_Threads_and_Unfinished_Business.md', '## ASCENDANT Open-Thread Update — ALT-SYNC-20261012-013', r'''
## ASCENDANT Open-Thread Update — ALT-SYNC-20261012-013
- **Floor 26 progression — RESOLVED:** Liora's party plus the rescued adventurers reached the floor end; Floor 26 is complete and the shown reward chests were opened.
- **Floor 27 — OPEN / UNESTABLISHED:** Scout's latest in-story question is `WHAT ON FLOOR 27?`. No Floor-27 environment, enemies, objective, mechanics, rewards or party-knowledge answer has been established. Do not invent one without Phill's authorization.
- **Scout identity cover — OPEN:** Liora/Tavian/the ordinary party still believe Scout is an extraordinary field mouse. Liora specifically believes the forest-home / unfamiliar-with-Nevermore-and-levels cover. No identity reveal is scheduled.
- **Scout party membership — ACTIVE:** Liora explicitly accepted Scout into the party. No departure point or endpoint for the companionship is established.
- **Tavian magic learning — ACTIVE RELATIONSHIP, NOT AN OBLIGATION:** Tavian accepted Scout as a teacher/friend and the `always ask why` principle; no fixed curriculum, promised future evolution or mandatory lesson schedule is established.
''')

# Rules/system mechanics.
append_once('07_Rules_and_System_Mechanics.md', '## ALT-SYNC-20261012-013 — General mana theory and Tavian focus mechanics', r'''
## ALT-SYNC-20261012-013 — General mana theory and Tavian focus mechanics

### General mana theory established on Floor 26
1. **Mana is the magical working medium.** Personal mana is shaped by soul, development, Records, affinities and practiced habits. Ambient mana is less personal and can be used through suitable technique, often with more work for precision.
2. **Affinity is compatibility / behavioral bias, not merely an element.** Compatible mana accepts certain structures/expressions more readily, reducing control burden, waste and instability. Affinity does not automatically grant spell knowledge.
3. A magical effect can be analyzed through five interacting layers: **mana supply; alignment/property; structure/geometry; active control (timing/boundaries/targeting); final expression into reality**. System skills may package complexity; skilled casters may manually reproduce understood mechanisms. Reproducing geometry/mechanism does not copy inaccessible Records, divine authority, Bloodlines, Transcendences, Truesoul properties or System permissions.
4. **Spell quality is not just more mana.** Throughput, efficiency, stability, shaping precision, affinity compatibility and control all matter; pushing more mana through bad structure can simply produce a larger bad result.
5. **A focus/conduit offloads shaping.** It may guide mana through stable pathways, reduce turbulence/wasted control effort and hold broad recurring geometries. It does not cast by itself or grant knowledge.
6. **Receptive magical materials condition through repeated use.** Familiar casting establishes preferred pathways/magical wear patterns; a long-used focus may therefore be easier for its owner without being soulbound. Another caster may find those pathways mismatched to signature, cadence, affinity or habits.
7. **Grade raises the ceiling, not a substitute for technique.** Higher-grade mana can sustain stronger structures; technique still matters. Divine/domain authority can sit partly above ordinary mana engineering; seeing a mechanism does not imply possession of the authority behind it.
8. **A spell is a practiced repeatable solution/package — a habit with a name.** Packages are easier to teach, practice, repeat under pressure and reinforce through the System. Spell names are not necessarily fundamental categories of magic.
9. **Visible color is normally optional rather than functionally mandatory.** Appearance can result from affinity, density, personal signature, technique or light interaction. Deliberate visibility can provide feedback, communication, diagnostics or intimidation; purely aesthetic manifestation may simply add cost.
10. **Efficiency principle:** pay only for what the situation actually needs. Reducing unnecessary shape, visible manifestation, mana and active control can reduce cost/time, but minimal structures may sacrifice redundancy/robustness. `Smallest` and `best` are not synonyms.
11. Scout's shorthand `MANA WANT HELP / SHOW IT HOW` is pedagogical, not a rule that mana is literally sapient. The demonstrated lesson was to stop consciously over-correcting structure the caster already understands.

### Tavian's staff and spell model
- Tavian (Level 221) has primary **Force** affinity and secondary **Air** affinity. Force favors acceleration, pressure, redirection, impact transfer and controlled vectors. Tavian commonly uses weaker Air alignment for drag reduction, trajectory smoothing/stability and pressure differentials.
- His C-grade staff is a **focus, not spell storage**: a mana-conductive central spine with conditioned stabilizing/shaping pathways. Mana principally enters through the grip, is smoothed/organized through the conduit and routed toward the upper staff as shaping anchor/release point.
- The conditioned routes are reusable broad `grammar` — gather, hold, compress, divide, redirect, sustain, release — rather than complete spells. Tavian supplies affinity, detailed form, targeting, intensity and timing.
- Long use conditions those routes to Tavian's cadence/habits. He can cast without the staff, but then manually carries more broad geometry and typically spends more concentration/mana with slightly slower or less precise execution. Correct principle: **the focus extends mastery; it should not become the part that knows the spell.**
- Tavian's favorite `[Vector Cage]` controlled movement inside a bounded region through multiple interacting Force vectors. During Scout's lesson Tavian recognized he was often paying for a whole cage when a single relationship would solve the problem.
- **System evolution: `[Vector Cage]` → `[Vector Dominion] — Rare`.** The evolved skill supports only the vector relationships actually required, making single-vector uses faster/cheaper and allowing multi-vector structures to be assembled modularly. Staff assistance remains useful when genuinely coordinating several simultaneous vectors. The evolution grants no new affinity or external authority.

### Palimpsest interaction guard
Phill's post-observation barriers, planes, redirects and guided projectiles are governed by the already-established **Palimpsest Arcana** rule: understood structural behavior may be re-expressed through Phill's own Arcane mana where his own authority suffices. This is not acquisition/copying of Tavian's Force/Air affinities, `[Vector Dominion]`, focus conditioning, Records or conceptual authority.
''')

# Glossary.
append_once('10_World_Glossary.md', '## ASCENDANT Glossary Additions — ALT-SYNC-20261012-013', r'''
## ASCENDANT Glossary Additions — ALT-SYNC-20261012-013

**Liora** — Elf ranger, Level 224, member of a four-person ordinary Nevermore progression party that entered together at Floor 1. On Floor 26 she befriended the field mouse `Scout`, learned his tapped Morse and explicitly accepted him into the party. She believes Scout's cover story and does not know he is Phill.

**Tavian** — Male caster, Level 221, in Liora's party. Primary affinity Force, secondary Air. Competent and technically minded; uses a conditioned C-grade focus staff. Scout nicknamed him `Stick Man`. His favorite `[Vector Cage]` evolved on Floor 26 to `[Vector Dominion] — Rare` after a first-principles lesson.

**[Vector Dominion] — Rare** — Tavian's evolved Force spell/skill, descended from `[Vector Cage]`. Establishes only movement/vector relationships actually needed; single-vector use is cheaper/faster and multi-vector control is modular. Does not confer new affinities/authority.

**Stonehide Ridgebeast** — Territorial C-grade four-legged creature with high toughness/endurance and charge potential. The identified Floor-26 individual was Level 231. Defensive/territorial rather than actively predatory; exact level is not species-universal.

**Bristletail Forager** — C-grade cautious opportunistic omnivore/scavenger. The identified Floor-26 individual was Level 206. Curious around camp food and generally nonaggressive unless cornered; exact level is not species-universal.

**Rootmaw Burrower** — Aggressive heavy C-grade burrowing predator. The identified example was Level 234. Strong in loose-earth mobility with high toughness/endurance; hard-packed/rocky ground reduces its subterranean advantage. Exact level is not species-universal.

**Trailmouse Mantle — Rare** — Tiny self-sizing weather-resistant cloak with hood, mild environmental protection, subtle anti-fall anchoring/grip, a tiny inner pocket and an owner-chosen emblem. Scout chose Liora's ranger insignia. No meaningful C-grade combat amplification established.

**Trailmouse Provision Pouch — Uncommon** — Mouse-sized self-sizing travel pouch worn beneath Scout's mantle. Keeps a small quantity of ordinary food/gathered material dry/fresh and provides mild anchoring against accidental loss. No meaningful combat amplification established.
''')

# Phill fast-reference mirror.
append_once('character_sheets/current/Phill_Character_Sheet.md', '## CP015 / ALT-SYNC-20261012-013 current mouse-run update', r'''
## CP015 / ALT-SYNC-20261012-013 current mouse-run update
- Current story presentation: **Scout**, Shroud-presented `Field mouse — Level 6`, at the Floor-26 reward/transition area immediately before Floor 27. This is a false presentation only; real progression remains File 02.
- Scout is now explicitly a member of Liora's party and wears **Trailmouse Mantle — Rare** with Liora's ranger insignia plus **Trailmouse Provision Pouch — Uncommon**.
- Liora believes the forest-home / unfamiliar-with-Nevermore-and-levels cover. Tavian and the others do not know Scout is Phill. Preserve that knowledge wall.
- Phill demonstrated Palimpsest Arcana reproducing understood Force-like structural behaviors after Tavian's lesson, but has **not** acquired Force/Air affinity, Tavian's `[Vector Dominion]`, staff conditioning or authority.
- Latest in-story message: **`WHAT ON FLOOR 27?`**. Floor-27 content is unestablished; ask Phill OOC before inventing it.
''')

# Dedicated current mirrors.
current_dir = ROOT / 'character_sheets/current'
current_dir.mkdir(parents=True, exist_ok=True)
(current_dir / 'Liora_Character_Sheet.md').write_text(r'''**BRANCH GUARD: ASCENDANT persistent canon only. Convenience mirror; higher-authority files govern.**

# Liora — Current Character Sheet

## Identity / mechanics
- Elf ranger, **Level 224**.
- Member of an ordinary four-person Nevermore progression party with frontliner 227, Tavian 221 and support 218; together since Floor 1.
- Exact class name, skills, bow name/rarity/materials/enchantments, faction and personal backstory remain unestablished.

## Portrayal
Competent, perceptive, practical, playful when safe and protective without infantilizing. She takes Scout's warnings seriously because he has repeatedly proved useful. Her affection does not erase her own judgment, agency, moods or boundaries.

## Scout relationship / knowledge
- Calls the field mouse **Scout**. Learned tapped Morse A–Z, 0–9 and `?` well enough for ordinary short exchanges.
- Believes his cover story: the forest is home; he did not know Nevermore or levels.
- Scout said he likes her and wants to stay; she said she likes him too and told him to stay. `He's with me.`
- Mutual protection: Scout protects Liora; Liora protects Scout. Durable boundary: **helpful does not mean expendable**.
- Scout chose her ranger insignia for his Trailmouse Mantle. She understands the emblem associates him specifically with her.
- At the Floor-26 reward area she explicitly accepted Scout into the party.
- This is close, affectionate, adoption-like **non-romantic companionship**, not ownership.
- She does **not** know Scout is Phill, his real levels, wider abilities, Palimpsest name/mechanics or his private Eve/Nevermore connection.

## Current endpoint
Floor 26 is complete; rewards opened. Scout has just asked `WHAT ON FLOOR 27?`. Floor-27 content is unestablished.
''', encoding='utf-8')

(current_dir / 'Tavian_Character_Sheet.md').write_text(r'''**BRANCH GUARD: ASCENDANT persistent canon only. Convenience mirror; higher-authority files govern.**

# Tavian — Current Character Sheet

## Identity / mechanics
- Male caster, **Level 221**, member of Liora's Floor-1-continuous Nevermore party.
- Primary affinity: **Force**. Secondary affinity: **Air**.
- Exact race, class name, broader spell list, biography, staff name/rarity/materials and faction remain unestablished.

## Portrayal
Competent, technically serious, dryly humorous and teachable. He accepts correction when the reasoning is sound without becoming worshipful or incompetent. Scout's `Stick Man` nickname mildly annoys him but is friendly banter.

## Staff
Flexible C-grade focus, not spell storage. A conductive central spine and conditioned shaping pathways carry broad reusable structures such as gather/hold/compress/divide/redirect/sustain/release. Tavian supplies affinity, form, targeting, intensity and timing. He can cast without it; the staff provides leverage/efficiency rather than being the part that knows the spell.

## Current skill development
- Favorite original spell: `[Vector Cage]`, multi-vector control inside a bounded region.
- Scout's first-principles lesson led Tavian to ask what movement actually needs changing rather than automatically building the whole cage.
- System evolution: **`[Vector Dominion] — Rare`**. Only necessary vector relationships need be instantiated; single-vector use is faster/cheaper, multi-vector control modular; focus assistance remains useful for genuinely complex simultaneous control.
- Tavian internalized **always ask why** and accepted Scout as a teacher/friend.

## Knowledge wall
Tavian knows the extraordinary things Scout has openly demonstrated and tapped. He does **not** know Scout is Phill and has no basis to know Phill's hidden identity, real mechanics, Records or relationship with Eve.

## Current endpoint
Floor 26 complete/rewards opened. Scout is officially in the party and has just asked `WHAT ON FLOOR 27?`; Floor-27 content remains unestablished.
''', encoding='utf-8')

# Character-sheet index.
rel = 'character_sheets/00_Character_Sheets_INDEX.md'
text = read(rel)
if '- `current/Liora_Character_Sheet.md`' not in text:
    anchor = '- `current/Miranda_Character_Sheet.md`'
    if anchor in text:
        text = text.replace(anchor, anchor + '\n- `current/Liora_Character_Sheet.md`\n- `current/Tavian_Character_Sheet.md`')
    else:
        text += '\n- `current/Liora_Character_Sheet.md`\n- `current/Tavian_Character_Sheet.md`\n'
text = re.sub(r'\*\*Currentized through:\*\*[^\n]*', '**Currentized through:** ALT-CP-20261012-015 / ALT-SYNC-20261012-013. CP015 safe canon is merged; older explicitly listed transcript-coverage repairs remain separate.', text, count=1)
write(rel, text)

# Ledger finalize and resolve CP015 provenance repair with the newly routed source.
rel = '11_LIVE_SESSION_LEDGER.md'
text = read(rel)
text = text.replace('- Last successful safe-canon sync ID: `ALT-SYNC-20261012-012`', '- Last successful safe-canon sync ID: `ALT-SYNC-20261012-013`')
text = text.replace('- Pending ASCENDANT checkpoints: `1` (`ALT-CP-20261012-015`)', '- Pending ASCENDANT checkpoints: `0`')
text = text.replace('- Pending coverage-repair items: `4`', '- Pending coverage-repair items: `3`')
text = text.replace('- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261012-006`', '- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`')
cp_marker = '## ALT-CP-20261012-015 — Floor-26 completion, Scout party membership, Tavian magic lesson, and rewards'
pos = text.index(cp_marker)
tail = text[pos:]
tail = tail.replace('**Status:** `PENDING`', '**Status:** `MERGED`', 1)
text = text[:pos] + tail
repair = '## ALT-COVERAGE-REPAIR-20261012-006 — CP014→CP015 literal transcript provenance'
if repair in text:
    rpos = text.index(repair)
    section = text[rpos:]
    section = section.replace('**Status:** `PENDING`', '**Status:** `RESOLVED`', 1)
    text = text[:rpos] + section
write(rel, text)
append_once(rel, '### Resolution — ALT-COVERAGE-REPAIR-20261012-006', r'''
### Resolution — ALT-COVERAGE-REPAIR-20261012-006
`RESOLVED` during `ALT-SYNC-20261012-013`.
- Repository source import `Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `PART8.md` preserves the ordered continuation from the CP014 neighborhood through Liora's explicit `You're in the party.` acceptance, with source receipt `README_COMEDIC_DIALOGUE_SCENE_221352_TRANSCRIPT_SOURCE.md` (232 cleaned messages; SHA-256 recorded there).
- The still-visible exact live-chat tail after Part 8 is preserved in `12_LIVE_RAW_TRANSCRIPT_PART3.md`: Phill wiggles/`YAY`, Tavian welcomes him, Phill asks `WHAT ON FLOOR 27?`, then issues `[[sync]]` before any Floor-27 answer.
- This repair is provenance-only and does not create a second occurrence of any story event.
''')
append_once(rel, '## ALT-SYNC-20261012-013 — CP015 safe-canon merge', r'''
## ALT-SYNC-20261012-013 — CP015 safe-canon merge
**Checkpoint range:** `ALT-CP-20261012-015`  
**Status:** `COMPLETE — SAFE CANON MERGED / CP015 SOURCE COVERAGE RESOLVED`

### Applied
- Current state remains at the Floor-26 reward/transition endpoint with Scout's latest question `WHAT ON FLOOR 27?`; Floor 27 remains deliberately unestablished.
- File 02 currentized without changing Phill's real 346/349/343 progression: fake `Field mouse — Level 6`, bounded Palimpsest Force-like structural demonstrations and mouse equipment recorded.
- Character Bible and Relationship Map currentized for Liora/Scout, Tavian/Scout and the Eve reaffirmation while preserving knowledge walls and non-romantic Scout/Liora framing.
- Timeline and Open Threads advanced through Floor-26 completion/rewards and the unresolved Floor-27 question.
- Rules/System Mechanics currentized with the established general mana theory, Tavian focus model and `[Vector Cage]` → `[Vector Dominion] — Rare` evolution.
- World Glossary currentized for Liora, Tavian, Vector Dominion, Floor-26 creatures and mouse equipment.
- Phill current mirror updated; dedicated current Liora and Tavian sheets created and indexed.
- CP015 transcript provenance resolved using the repository-hosted 22:13:52 continuation source plus the exact visible live-chat tail.

### Still pending
- Historical/source-provenance repairs `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, and `ALT-COVERAGE-REPAIR-20261011-005`.
- All unrelated pre-existing open story/business threads not explicitly resolved by CP015.
''')

# Hard verification: abort instead of committing a partial merge.
required = {
    '00_CURRENT_STATE.md': [SYNC, 'Pending ASCENDANT checkpoints: **0**', 'WHAT ON FLOOR 27?', 'Pending coverage-repair items: **3**'],
    '02_Phill_Stat_Sheet.md': ['ALT-SYNC-20261012-013 — Scout/Tavian Floor-26 mechanical currentization', 'Human (C) 346', 'Relentless Hunter of Desolation 349', 'Crafter of Worthy Prey 343', 'Field mouse — Level 6'],
    '01_Character_Bible.md': ['ASCENDANT Current Character Update — ALT-SYNC-20261012-013', 'helpful does not mean expendable'],
    '03_Relationship_Map.md': ['ASCENDANT Current Relationship Update — ALT-SYNC-20261012-013', 'Scout & Liora'],
    '04_Timeline.md': ['ASCENDANT Timeline Addition — ALT-CP-20261012-015', 'Vector Dominion'],
    '05_Open_Threads_and_Unfinished_Business.md': ['ASCENDANT Open-Thread Update — ALT-SYNC-20261012-013', 'Floor 27 — OPEN / UNESTABLISHED'],
    '07_Rules_and_System_Mechanics.md': ['ALT-SYNC-20261012-013 — General mana theory and Tavian focus mechanics', 'Vector Dominion'],
    '10_World_Glossary.md': ['ASCENDANT Glossary Additions — ALT-SYNC-20261012-013', 'Trailmouse Provision Pouch'],
    'character_sheets/current/Phill_Character_Sheet.md': ['CP015 / ALT-SYNC-20261012-013 current mouse-run update'],
    'character_sheets/00_Character_Sheets_INDEX.md': ['current/Liora_Character_Sheet.md', 'current/Tavian_Character_Sheet.md', 'ALT-CP-20261012-015 / ALT-SYNC-20261012-013'],
    '11_LIVE_SESSION_LEDGER.md': ['ALT-SYNC-20261012-013 — CP015 safe-canon merge', 'ALT-COVERAGE-REPAIR-20261012-006', '**Status:** `RESOLVED`'],
    '12_LIVE_RAW_TRANSCRIPT_PART3.md': ['CP015 exact visible live-chat tail', 'WHAT ON FLOOR 27?', '[[sync]]'],
}
for rel, needles in required.items():
    body = read(rel)
    for needle in needles:
        assert needle in body, f'{rel}: missing {needle!r}'
assert 'Pending ASCENDANT checkpoints: `0`' in read('11_LIVE_SESSION_LEDGER.md')
assert 'Pending coverage-repair items: `3`' in read('11_LIVE_SESSION_LEDGER.md')
assert (current_dir / 'Liora_Character_Sheet.md').exists()
assert (current_dir / 'Tavian_Character_Sheet.md').exists()
# Floor 27 must remain explicitly unestablished in both current-state and open-thread authority.
assert 'Floor 27 content remains **unestablished**' in read('00_CURRENT_STATE.md')
assert 'Floor 27 — OPEN / UNESTABLISHED' in read('05_Open_Threads_and_Unfinished_Business.md')
print('ALT-SYNC-20261012-013 guarded canon assertions passed.')
