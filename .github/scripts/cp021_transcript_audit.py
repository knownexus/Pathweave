from pathlib import Path

SYNC = "ALT-SYNC-20261018-019"
CP = "ALT-CP-20261018-021"
SRC = "TX-ASC-20261018-002"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def write(path, text):
    Path(path).write_text(text, encoding="utf-8")


def append_once(path, marker, block):
    text = read(path)
    if marker in text:
        return
    write(path, text.rstrip() + "\n\n" + block.strip() + "\n")


def insert_before_once(path, anchor, marker, block):
    text = read(path)
    if marker in text:
        return
    if text.count(anchor) != 1:
        raise RuntimeError(f"{path}: expected one anchor {anchor!r}, found {text.count(anchor)}")
    write(path, text.replace(anchor, block.rstrip() + "\n\n" + anchor, 1))


def replace_line_prefix(path, prefix, new_line):
    text = read(path)
    lines = text.splitlines(keepends=True)
    hits = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if len(hits) != 1:
        raise RuntimeError(f"{path}: expected one line prefix {prefix!r}, found {len(hits)}")
    i = hits[0]
    ending = "\n" if lines[i].endswith("\n") else ""
    lines[i] = new_line + ending
    write(path, "".join(lines))


def replace_after_marker_once(path, marker, old, new):
    text = read(path)
    if marker not in text:
        raise RuntimeError(f"{path}: missing marker {marker!r}")
    head, tail = text.split(marker, 1)
    if old not in tail:
        raise RuntimeError(f"{path}: missing scoped text {old!r} after {marker!r}")
    write(path, head + marker + tail.replace(old, new, 1))


# 02 — authoritative Phill mechanics; explicit numeric mechanics remain unchanged.
stat = "canons/ASCENDANT/02_Phill_Stat_Sheet.md"
replace_line_prefix(
    stat,
    "**Currentization:**",
    "**Currentization:** Section 1 is verified current through ALT-CP-20261018-021 / ALT-SYNC-20261018-019 in ASCENDANT. The ALT- prefix is retained as the historical durable-ID namespace from before the story-canon rename. This sync integrates exact-source non-System cognition/memory-partitioning, voluntary usable-limit, willing-subject and mindscape novice-perspective mechanics from `TX-ASC-20261018-002`. No Race/Class/Profession levels, native attributes, resources, Free Points, Transcendence count or stable demonstrated cognition-thread count changed; no new System skill name is established. Older checkpoint/sync/coverage labels below remain audit history and do not cap Section 1's current state."
)
insert_before_once(
    stat,
    "## SECTION 2 — Chronological Progression Log",
    "### 1.12 Cognitive partitioning, voluntary usable limits, and novice-perspective operations — CP021",
    '''### 1.12 Cognitive partitioning, voluntary usable limits, and novice-perspective operations — CP021

**Source:** `TX-ASC-20261018-002`. These are demonstrated non-System cognition/mindscape mechanics. They do **not** establish a new named System skill, Title, Transcendence, stat increase, or cognition-thread increase.

- Phill can intentionally isolate a portion of his own processing and/or memories so access becomes deliberate rather than automatically foregrounded — his analogy was an archived document rather than one already on the desk. When he restores one of his own partitions, reconciliation is effectively immediate because of practice.
- He can voluntarily restrict the usable limits presented to a perspective so its apparent “full strength” is below his actual capacity. This does **not** genuinely weaken his body, reduce real durability/endurance, or manufacture false fatigue.
- Isolated abilities and expert instincts do not spontaneously leak back into the restricted perspective. Restoration is conscious or occurs through a deliberately defined contingency/trigger.
- Phill can allocate one of his own parallel cognition threads to a deliberately novice version of his perspective while the rest of him retains expertise. That novice is specifically novice-Phill, not a generic or universally representative beginner.
- With a willing/non-resistant subject, Phill demonstrated constructing an experience/memory-isolation partition with roughly ten seconds of active focus. Phill defines the partition, scope and restoration trigger. Where a trigger has been configured, the subject can restore by genuinely intending it; the subject does not thereby gain control over construction or scope.
- Phill cannot create a wholly independent parallel beginner perspective in another person from nothing. With a willing subject he can facilitate the split while acting as a bridge through sustained physical contact; head contact is easier, while hand contact can work. He can also project himself into the controlled mindscape.
- In the consensual Umbra experiment, the novice perspective retained Umbra's memories as non-integrated information while lacking the expert assassin instinct/competence attached to them. Original Umbra remained herself while the novice perspective existed; foreground could be switched between them, with the other paused.
- Knowledge can be partitioned by foreground: information given only to the novice perspective did not automatically appear in original Umbra's foreground awareness. Information genuinely learned by the novice becomes information of the underlying person, but access/integration between perspectives may still require time or skill.
- Multiple simultaneous independent perspectives are difficult. Phill later enabled direct Umbra↔Novi telepathy for the exercise; this is a facilitated mindscape arrangement, not proof of a permanent second person.
- The demonstrated facility scenario ran at approximately **150:1 relative time for that scenario**. Do not generalize this as a universal mindscape ratio, maximum or minimum.
- Phill described the underlying cognition/mindscape capability in-session as Transcendent in quality, but **no formal System skill name was established**. Stable demonstrated cognition therefore remains **1,024 threads**.
'''
)

# 01 — character history/portrayal and domestic facts.
bible = "canons/ASCENDANT/01_Character_Bible.md"
append_once(
    bible,
    "## ASCENDANT Current Character Update — ALT-SYNC-20261018-019",
    '''## ASCENDANT Current Character Update — ALT-SYNC-20261018-019

**Source:** exact-normalized transcript package `TX-ASC-20261018-002` / checkpoint `ALT-CP-20261018-021`.

### Umbra — romantic history, loneliness, and current portrayal
- Umbra's most recent prior romantic love before Phill was a little over **40,000 years ago**, depending on where the relationship's end is counted.
- That partner was **Saelis**, a dark-elf scholar of vanished civilizations. They met after the Court already existed and after Umbra was already the Mistress / a god-level figure. Saelis disliked Umbra silently appearing and the recurring “use the front door” complaint became a private joke between them.
- Umbra and Saelis were together for a little over **600 years**. They separated kindly rather than through betrayal or catastrophe: Saelis wanted sustained travel, while Umbra would not abandon her responsibilities, and the long-distance version of the relationship did not work for them.
- Saelis died centuries later. Umbra learned of the death through a posthumous letter.
- Umbra had other meaningful relationships before Saelis, some brief and some lasting centuries. Do **not** portray her as having spent forty millennia romantically frozen, waiting for Phill, or incapable of attachment after Saelis.
- Umbra's occasional loneliness is ordinary peer loneliness rather than constant misery: wanting someone with whom she can complain about a book ending, her day, or a favourite chair without the exchange turning into worship, an audience, or a request for favour.
- Her relationship with Phill adds a new peer/domestic relationship to an already-lived life; it does not overwrite her history, independence, Court identity, responsibilities, or judgment.

### Umbra / Novi portrayal safeguard
- **Novi** is the conversational label used for Umbra's consensually created novice cognitive perspective during the mindscape training experiment. Novi is still Umbra-derived and is **not** established as a permanent independent canon person outside that controlled arrangement.
- Novi may be curious, enthusiastic and inexperienced without being reduced to a shouting punchline. She retains Umbra-derived intelligence, observation and emotional range even when expert assassin integration is partitioned away.

### Phill — cooking / baking domestic history
- Phill cooked and baked extensively before the System and he and Mira alternated cooking for years.
- He prefers baking and particularly enjoys the science and adaptation of recipes; cakes and pastries are favourites. He specifically described himself as good at cinnamon rolls.
- For cinnamon rolls he prefers a simple glaze when making them as a snack and cream-cheese icing when making them for guests. These are character/domestic facts, not a new Profession mechanic.
'''
)

# 03 — relationship milestone and training-boundary refinement.
rel = "canons/ASCENDANT/03_Relationship_Map.md"
append_once(
    rel,
    "## ASCENDANT Relationship Currentization — ALT-SYNC-20261018-019",
    '''## ASCENDANT Relationship Currentization — ALT-SYNC-20261018-019

**Source:** `TX-ASC-20261018-002` / `ALT-CP-20261018-021`.

### Phill & Umbra — overnight/morning milestone
- After their mutual love declarations, Phill asked whether Umbra wanted him to spend the night. Umbra explicitly said she wanted him to stay, sleep beside her and wake with her; the expectation established in that conversation was affectionate sleep/cuddling, not an automatic sexual escalation.
- They changed for sleep, cuddled/spooned, slept together, woke together, lingered in bed and then made/ate breakfast. The entire captured overnight/morning sequence is affectionate and nonsexual.
- Phill wore blue sleepwear patterned with little Vex figures. Their morning included ordinary domestic cooperation, including Phill preparing a French-style omelette, and a breakfast toast to newly found love.
- This strengthens the established boyfriend/girlfriend/partner relationship and demonstrates comfortable domestic compatibility. It does **not** create blanket consent for future physical or sexual steps; current, scoped consent continues to control.

### Assassination-training relationship boundary
- Phill explicitly does **not** want Umbra to soften his assassination training because he is her boyfriend, and he does not want instructors handling him with kid gloves because they fear he might complain to her.
- Umbra will not manufacture arbitrary brutality or humiliation for appearances. She will preserve fundamentals, correct real mistakes, calibrate thresholds to Phill's demonstrated capability, and demand more where he can genuinely do more.
- Higher individualized standards may legitimately make Phill's grades look ordinary beside less capable recruits without falsifying results. Instructors should remain free to correct him normally; relationship status is not a professional shield.
- Phill's preference for fewer allowances is therefore a training-standard agreement, not permission for uncontrolled harm and not a waiver of ordinary safety/consent boundaries.

### Umbra's prior relationship context
- Saelis, Umbra's most recent prior romantic love, was a dark-elf scholar of vanished civilizations; their relationship lasted a little over six hundred years and ended kindly when sustained travel and Umbra's responsibilities proved incompatible. Umbra had other meaningful relationships before Saelis as well. This history is part of Umbra's own life, not a comparison ladder for Phill.
'''
)

# 04 — exact-source chronology through unresolved endpoint.
timeline = "canons/ASCENDANT/04_Timeline.md"
append_once(
    timeline,
    "## ASCENDANT Timeline Currentization — ALT-SYNC-20261018-019",
    '''## ASCENDANT Timeline Currentization — ALT-SYNC-20261018-019

**Exact-source basis:** `TX-ASC-20261018-002`; semantic checkpoint `ALT-CP-20261018-021`.

1. **Second-date night / overnight:** after privately reaffirming mutual love, Phill asks to stay the night. Umbra explicitly wants him to stay, sleep beside her and wake with her. They change for sleep, cuddle/spoon, sleep and wake together; the captured sequence is affectionate and nonsexual.
2. **Morning domestic interval:** they linger together, then make and eat breakfast. Phill's pre-System cooking/baking history and his years of alternating cooking with Mira are discussed. Breakfast includes a toast to newly found love.
3. **Training-standard discussion:** Phill asks for fewer allowances rather than more because he is Umbra's boyfriend. Umbra distinguishes legitimate higher individualized standards from arbitrary brutality or false grading; fundamentals, correction and safety remain intact.
4. **Cognition-partition explanation:** Phill explains deliberate isolation of memories/processing, voluntary restriction of usable limits, conscious/triggered restoration and use of a novice self-perspective without physically weakening his actual body. No new System skill name or stat change is established.
5. **Consensual Umbra/Novi experiment:** Umbra agrees only with her real knowledge/abilities untouched, the novice kept as a separate perspective, an immediate end available on request, no permanent mental alteration without discussion, and conversational testing before physical training. The novice retains memories without expert integration. “Novi” is adopted only as a conversational label. Original Umbra remains herself while the novice is foregrounded/paused as needed.
6. **Knowledge/communication testing:** foreground knowledge can be partitioned; information supplied only to Novi does not automatically appear in original Umbra's foreground. Phill later enables direct Umbra↔Novi telepathy for the exercise. Multiple simultaneous independent perspectives remain difficult.
7. **Observer exercise:** in the controlled mindscape, the novice works through classroom/courtyard/forest observation problems; the red-sky state marks material that has been both seen and recognized. This trains deliberate observation rather than importing expert assassin instinct.
8. **Facility-infiltration exercise begins:** the scenario runs at roughly 150:1 relative time for this exercise. Umbra and Novi, using mundane Court equipment plus Umbra's three gifted legendary shadow daggers, must obtain one intact document from three marked rooms, reach the treeline/outside with Novi alive, while Phill defends. Detection by itself is not a loss condition.
9. **Defensive architecture / capture:** Phill uses shadow-fox patrol constructs, door-crack alarms, a cupcake containment trap and small Desolation-mana droplet tripwires. Through a fox he captures Novi. Phill uses the resulting hostage/tea situation to teach counter-espionage and double-agent reasoning; he promises safety/no torture while the document condition is relevant and does not actually turn Novi.
10. **Five-hunter encounter:** Umbra is engaged by five roughly 1.5m bladed shadow hunters carrying Phill-derived melee technique without his System skills and at approximately similar stats. They share one viewpoint and suffer a small switch hesitation; their blade-arm/body plan also creates exploitable weaknesses. Umbra defeats them while wounded.
11. **Document reversals:** a small shadow fox escapes with one rolled document through a door vortex. Umbra/Novi later obtain two other papers (a kitchen-consumables inventory and a document-transfer authorization), but the concealed shadow attached beneath Umbra's pouch attacks, wounds her, tears both recovered documents apart and manifests another fox/vortex.
12. **Phill's intervention / current endpoint:** Phill steps through, states that one document remains and he remains the defender, challenges the failure to search Novi after release, tosses Umbra a healing potion and leaves. Umbra checks then drinks it; her injuries improve. Umbra and Novi inspect one another for additional trackers and begin circling back by a different route.
13. **Unresolved:** the exercise remains active. **One intact document remains; no winner has been established; its precise current location is not established and must not be invented.**
'''
)

# 05 — current open threads; preserve old historical prose as audit history.
threads = "canons/ASCENDANT/05_Open_Threads_and_Unfinished_Business.md"
append_once(
    threads,
    "## ASCENDANT Open-Thread Currentization — ALT-SYNC-20261018-019",
    '''## ASCENDANT Open-Thread Currentization — ALT-SYNC-20261018-019

**Source:** `TX-ASC-20261018-002` / `ALT-CP-20261018-021`.

- **Umbra/Novi facility infiltration — OPEN / ACTIVE.** One intact document remains in play; Umbra and Novi have completed a mutual tracker sweep and are circling toward a different approach. Phill remains the active defender. No victory/defeat has been declared. Do not invent the remaining document's precise location.
- **Assassination training — OPEN / ADVANCED IN PLANNING.** Phill still wants genuine fundamentals and explicitly wants boyfriend status to produce no softening. Umbra may calibrate stricter legitimate standards to his actual capability, but will not falsify grades, manufacture arbitrary brutality, or discard training safety for the reveal.
- **Official partner meeting including Umbra — OPEN.** The previously established meeting remains outstanding; nothing in the overnight/mindscape sequence resolves it.
- **`ALT-COVERAGE-REPAIR-20261017-009` — SOURCE-GAP ISSUE RESOLVED, not an open story thread.** Exact-normalized package `TX-ASC-20261018-002` supplies the previously unavailable source span. Historical GAP receipts remain provenance; they do not keep the source gap open.
'''
)

# Mirrors, only after higher-authority edits above.
cog = "canons/ASCENDANT/skill_sheets/Phill_Cognitive_Architecture.md"
append_once(
    cog,
    "## CP021 exact-source cognition currentization",
    '''## CP021 exact-source cognition currentization

**Authority:** `02_Phill_Stat_Sheet.md`; source `TX-ASC-20261018-002`. This mirror does not create mechanics.

- Stable demonstrated parallel cognition remains **1,024 threads**.
- Phill can deliberately partition his own memories/processing so access requires conscious retrieval; restoration of his own partitions is effectively immediate with practice.
- He can voluntarily restrict usable limits for a perspective without physically weakening his real body or fabricating lower durability/endurance/fatigue.
- Expert abilities/instincts do not spontaneously leak into the restricted perspective; restoration is conscious or trigger/contingency based.
- One Phill cognition thread can be run as deliberately novice-Phill while the rest retains expertise. This is not a generic universal-novice simulator.
- With a willing/non-resistant other, Phill can construct an experience/memory-isolation partition with roughly ten seconds of active focus and can facilitate a novice perspective while bridging through sustained physical contact. The subject may use a configured restoration trigger but does not control partition construction/scope.
- The Umbra/Novi test demonstrated retained-but-non-integrated memories, switchable foreground, partitioned foreground knowledge and later facilitated Umbra↔Novi telepathy. Novi is not thereby a permanent independent person.
- Approximate **150:1** relative time is established only for the demonstrated exercise, not as a universal mindscape limit.
- The underlying capability was described in-session as Transcendent in quality, but **no formal System skill name is established**.
'''
)

umbra = "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md"
append_once(
    umbra,
    "## CP021 exact-source currentization",
    '''## CP021 exact-source currentization

**Higher authorities:** `01_Character_Bible.md`, `03_Relationship_Map.md`; source `TX-ASC-20261018-002`.

- Most recent prior romantic love before Phill: **Saelis**, dark-elf scholar of vanished civilizations; met after the Court existed and Umbra was already Mistress/god-level; relationship lasted a little over 600 years and ended kindly over incompatible sustained travel vs responsibilities. Saelis died centuries later; Umbra learned through a posthumous letter. Umbra had other meaningful relationships before Saelis.
- Ordinary peer loneliness has occurred at times, but Umbra is not defined by forty millennia of waiting or misery.
- Phill and Umbra have now deliberately shared an affectionate, nonsexual overnight/morning together: sleep/cuddling, waking together and breakfast. This adds domestic compatibility without creating blanket consent.
- As Phill's assassination instructor, Umbra will not soften fundamentals because he is her boyfriend. She also will not manufacture arbitrary brutality or humiliation. Standards may be legitimately calibrated upward to his demonstrated ability; instructors remain free to correct him normally.
- Novi is a consensually created novice cognitive perspective of Umbra used inside the controlled mindscape, not a permanent second canon person. Novi remains Umbra-derived, retaining intelligence/emotional range even while expert assassin integration is partitioned.
'''
)

# Current-state metadata only after authorities/mirrors above stage cleanly.
state = "canons/ASCENDANT/00_CURRENT_STATE.md"
replace_line_prefix(state, "- Last fully merged safe-canon sync ID:", "- Last fully merged safe-canon sync ID: **ALT-SYNC-20261018-019**.")
replace_line_prefix(state, "- Latest sync attempt:", "- Latest sync attempt: **ALT-SYNC-20261018-019** (`COMPLETE — CP021 exact-source semantic merge verified from TX-ASC-20261018-002`).")
replace_line_prefix(state, "- Pending ASCENDANT checkpoints:", "- Pending ASCENDANT checkpoints: **0**.")
text = read(state)
old_heading = "### Authority targets queued by this checkpoint"
if old_heading in text:
    text = text.replace(old_heading, "### Authority targets merged and verified under ALT-SYNC-20261018-019", 1)
write(state, text)
append_once(
    state,
    "# Merge Receipt — ALT-SYNC-20261018-019",
    '''# Merge Receipt — ALT-SYNC-20261018-019
- `ALT-CP-20261018-021` has been merged from exact-normalized source package `TX-ASC-20261018-002` into its queued long-term authority files and affected mirrors.
- No Race/Class/Profession level, native attribute/resource/Free Point, Transcendence count, or stable cognition-thread count changed.
- The facility exercise remains unresolved at the same endpoint: one intact document remains, Phill remains defender, Umbra/Novi are circling back after the tracker sweep, and no winner/document location is invented.
'''
)

# Ledger metadata and CP021 status last.
ledger = "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md"
replace_line_prefix(ledger, "- Last successful safe-canon sync ID:", "- Last successful safe-canon sync ID: `ALT-SYNC-20261018-019`")
replace_line_prefix(ledger, "- Latest sync attempt:", "- Latest sync attempt: `ALT-SYNC-20261018-019` (`COMPLETE — CP021 exact-source semantic merge verified from TX-ASC-20261018-002`)")
replace_line_prefix(ledger, "- Pending ASCENDANT checkpoints:", "- Pending ASCENDANT checkpoints: `0`")
replace_after_marker_once(ledger, "## ALT-CP-20261018-021", "**Status:** `PENDING`", "**Status:** `MERGED — ALT-SYNC-20261018-019`")
replace_after_marker_once(ledger, "## ALT-CP-20261018-021", "### Authority/mirror targets still to merge", "### Authority/mirror targets merged and verified under ALT-SYNC-20261018-019")
append_once(
    ledger,
    "## ALT-SYNC-20261018-019 — CP021 exact-source semantic merge",
    '''## ALT-SYNC-20261018-019 — CP021 exact-source semantic merge
**Status:** `COMPLETE`  
**Checkpoint merged:** `ALT-CP-20261018-021`  
**Exact source:** `TX-ASC-20261018-002`

### Verified merge scope
- `02_Phill_Stat_Sheet.md` — cognition/memory partitioning, voluntary usable limits, willing-subject partitioning and mindscape novice-perspective mechanics; explicit numeric mechanics preserved.
- `01_Character_Bible.md` — Umbra/Saelis/prior-relationship and ordinary peer-loneliness history; Novi portrayal safeguard; Phill cooking/baking domestic facts.
- `03_Relationship_Map.md` — overnight/morning milestone, scoped nonsexual consent/domestic compatibility, and boyfriend/training-standard refinement.
- `04_Timeline.md` — exact-source chronology through the unresolved facility-infiltration endpoint.
- `05_Open_Threads_and_Unfinished_Business.md` — active facility exercise retained OPEN; partner meeting/training retained open; source-repair 009 explicitly not an open story thread.
- `skill_sheets/Phill_Cognitive_Architecture.md` and `character_sheets/current/Umbra_Character_Sheet.md` — updated only after their higher-authority material was staged.

### Guards
- No new formal System skill name was invented for Phill's cognition/mindscape capability.
- Race/Class/Profession levels, native attributes/resources/Free Points, nine confirmed Transcendences and stable demonstrated **1,024** cognition threads are unchanged.
- `150:1` is preserved as scenario-specific demonstrated relative time, not generalized into a universal mindscape bound.
- Novi remains a consensual novice perspective of Umbra inside the controlled arrangement, not a permanent independent canon person.
- The active exercise remains unresolved: one intact document remains, no winner exists, and the document's precise current location is not established.
'''
)

print("CP021 exact-source integration staged")
