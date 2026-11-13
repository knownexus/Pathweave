**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this file to update ROOT.

# Phill — Skills Reference

**Purpose:** every System skill Phill currently holds, with what it does and what it cannot do, in one place. Stats, titles, equipment and history are elsewhere.

**Authority:** a fast-reference mirror of `02_Phill_Stat_Sheet.md` Section 1 (§1.3–§1.8 and §1.14). If anything here disagrees with the stat sheet, the stat sheet wins; fix this file to match. Deeper mechanics: `07b_Mechanics_Reference.md` and the other files in this folder.

**Maintenance:** a `[[sync]]` that adds, evolves or re-rates a skill updates the stat sheet first, then this file, in the same commit (`control/00h` §3).

**Current through:** `ALT-SYNC-20261113-125`.

<a id="quick-index"></a>
## Quick index

**Sections:** [Transcendences](#transcendences) · [Class](#class-skills) · [Profession](#profession-skills) · [Race](#race-skills) · [Bloodline](#sovereign-of-the-hunt) · [Shroud](#shroud-of-the-primordial) · [Personal Authority](#nascent-personal-authority-principle-bound) · [Not System skills](#not-system-skills)

| Skill | Rarity | From |
|---|---|---|
| [\[Convergence of the Relentless Hunt\]](#convergence-of-the-relentless-hunt) | Transcendent | Class (Transcendence) |
| [\[Desolation of Connection\]](#desolation-of-connection) | Transcendent | Transcendence |
| [\[Identify Beyond Names\]](#identify-beyond-names) | Transcendent | Evolved Identify (Transcendence) |
| [\[Instincts of the Unwritten Hunt\]](#instincts-of-the-unwritten-hunt) | Transcendent | Class (Transcendence) |
| [\[Precognative Analysis\]](#precognative-analysis) | Transcendent | Bloodline-born (Transcendence) |
| [\[Stride Through Cause and Connection\]](#stride-through-cause-and-connection) | Transcendent | Class (Transcendence) |
| [\[The Hunt Takes What Is Returned\]](#the-hunt-takes-what-is-returned) | Transcendent | Class (Transcendence) |
| [\[The Hunter's Answer\]](#the-hunter-s-answer) | Transcendent | Transcendence |
| [\[Wounds the Soul Remembers\]](#wounds-the-soul-remembers) | Transcendent | Class (Transcendence) |
| [\[Archery of the Unwritten Hunt\]](#archery-of-the-unwritten-hunt) | Mythical | Class |
| [\[Arrow of Desolation\]](#arrow-of-desolation) | Ancient | Class |
| [\[Arsenal of the Desolate Hunter\]](#arsenal-of-the-desolate-hunter) | Ancient | Class |
| [\[Continuity of the Hunt\]](#continuity-of-the-hunt) | Legendary | Class |
| [\[Desolate Arcana\]](#desolate-arcana) | Legendary | Class |
| [\[Desolate Horizon\]](#desolate-horizon) | Mythical | Class |
| [\[Desolation of the Supporting Link\]](#desolation-of-the-supporting-link) | Mythical | Class |
| [\[Dominion of the Horizonless Hunt\]](#dominion-of-the-horizonless-hunt) | Mythical | Class |
| [\[Fangs of Desolation\]](#fangs-of-desolation) | Ancient | Class |
| [\[Mark of the Relentless Hunter\]](#mark-of-the-relentless-hunter) | Legendary | Class |
| [\[Reinforcement of the Living Hunt\]](#reinforcement-of-the-living-hunt) | Mythical | Class |
| [\[Relentless Hunt\]](#relentless-hunt) | Ancient | Class |
| [\[The Hunt Does Not End\]](#the-hunt-does-not-end) | Mythical | Class |
| [\[The Hunt Has No Prescribed Form\]](#the-hunt-has-no-prescribed-form) | Divine | Class |
| [\[The Hunt Proves Its Own Reach\]](#the-hunt-proves-its-own-reach) | Divine | Class |
| [\[Twin Fangs of the Relentless Hunt\]](#twin-fangs-of-the-relentless-hunt) | Ancient | Class |
| [\[Unseen Hunter Beyond Notice\]](#unseen-hunter-beyond-notice) | Mythical | Class |
| [\[Appraisal of Form, Record, Path, and Function\]](#appraisal-of-form-record-path-and-function) | Mythical | Profession |
| [\[Covenants of Living Connection\]](#covenants-of-living-connection) | Sacred | Profession |
| [\[Equipment That Walks Beside the Path\]](#equipment-that-walks-beside-the-path) | Sacred | Profession |
| [\[Form Follows the Living Legacy\]](#form-follows-the-living-legacy) | Mythical | Profession |
| [\[Harmonization of Material and Record\]](#harmonization-of-material-and-record) | Legendary | Profession |
| [\[Inheritance Without Possession\]](#inheritance-without-possession) | Sacred | Profession |
| [\[Interface Without Assimilation\]](#interface-without-assimilation) | Divine | Profession |
| [\[Legacy of Worthy Prey\]](#legacy-of-worthy-prey) | Mythical | Profession |
| [\[Perfect Desolate Separation\]](#perfect-desolate-separation) | Mythical | Profession |
| [\[Records of the Worthy Hunt\]](#records-of-the-worthy-hunt) | Mythical | Profession |
| [\[Repair Through Continuity\]](#repair-through-continuity) | Legendary | Profession |
| [\[Shadowed Assembly\]](#shadowed-assembly) | Legendary | Profession |
| [\[Workshop of the Unbound Maker\]](#workshop-of-the-unbound-maker) | Mythical | Profession |
| [\[Adaptive Spirit of Man\]](#adaptive-spirit-of-man) | Unique | Race |
| [\[Curious Spirit of Man\]](#curious-spirit-of-man) | Unique | Race |
| [\[The Abyss That Remembers You\]](#the-abyss-that-remembers-you) | Divine | Race |
| [\[Sovereign of the Hunt\]](#sovereign-of-the-hunt) | Unique | Bloodline |
| [\[Shroud of the Primordial\]](#shroud-of-the-primordial) | Divine | Title ([Holder of a Primordial's True Blessing]) |
| [Nascent Personal Authority — Principle-Bound](#nascent-personal-authority-principle-bound) | System recognition, not a skill | Phill's own standing |

Class: [Relentless Hunter of the Living Principle] (B-grade). Profession: [Crafter of Unbound Worth] (B-grade). Race: Human (B). Bloodline: [Sovereign of the Hunt]. Blessing: True Blessing of Aeon Clok.

[↑ Back to index](#quick-index)

---

<a id="transcendences"></a>
## 1. Transcendences (9)

**Price of Severance and the other prices (owner, 10 Nov):** [Desolation of Connection] originally cost Phill a random connection of equal value for every cut. His first use severed that cost. Of his eight later Transcendences, those whose price is collected after the effect had that link severed; those whose price is taken before activation had it looped, so activating them is the price. Which skill is which is not stated; do not invent prices.

<a id="convergence-of-the-relentless-hunt"></a>
### [Convergence of the Relentless Hunt] — Transcendent
- **Does:** keeps many models of an opponent's intent, behaviour, capability and response running at once, weighs them against evidence, and finds the dependencies and weak points shared across the plausible models instead of betting on one prediction.
- **Limits:** inference, not precognition or mind reading. "A map is never the prey."

<a id="desolation-of-connection"></a>
### [Desolation of Connection] — Transcendent
- **Does:** severs a relationship he genuinely perceives and understands, without necessarily destroying either end: wielder–weapon, mage–mana, soul–body, skill–user, summoner–summon, object–owner, action–consequence, fatal state–death and so on. Shown uses include cutting possibility and causality structures, **Directional Severance** (cutting one direction of a relationship), and **consequence routing** (keeping an action while redirecting where its harmful consequence lands, for example taking a willing ally's recoil away from them, or recycling his own backlash into a strike).
- **Absolute once done (owner, 5 Nov):** a successful severance stays gone until Phill deliberately restores it. No erosion, no reconnection, no upkeep. Direction and endpoint matter: cutting `ball → can be influenced by Villy` (recipient side) is a different and possibly much easier cut than `Villy → can influence the ball` (source side).
- **Limits:** the difficulty is in achieving the cut: understanding, Desolation output, opposing Records or Authority at the chosen endpoint, depth and age of the relationship, time to apply it, and whether the relationship is separable at all. Not unlimited deletion, not a defensive field and not automatic because a phrase is spoken. Consequence routing needs a distinct downstream consequence: if generating the output itself destroys the user, there is nothing to redirect. Death denial (cutting fatal state → death) does not heal, resurrect or grant invulnerability, and covers only the link that was cut.

<a id="identify-beyond-names"></a>
### [Identify Beyond Names] — Transcendent
- **Does:** builds an evolving identification from legitimately available information, sorting direct observation, System-confirmed facts, strong and weak inference, hidden information, unknowns, contradictions, possibly false labels, roles, relationships and behavioural invariants. It can identify what something does before what it is called. It can work without line of sight.
- **Limits:** not omniscience. It does not automatically pierce superior concealment, divine protection, Truesoul privacy, unknown Bloodlines or inaccessible Records.

<a id="instincts-of-the-unwritten-hunt"></a>
### [Instincts of the Unwritten Hunt] — Transcendent
- **Does:** turns what he can legitimately perceive, know or model (observations, principles, causal and relational structures, contradictions, uncertainties, grounded predictions) into a self-revising instinct. Information is prioritised, spread across his threads, compressed into action, and sent back for deeper review when a contradiction or new context makes the shortcut unsafe. Conflicting readings can stay open until evidence decides.
- **Limits:** creates no knowledge or certainty, does not make false models true, adds no raw thinking capacity, and cannot read or decide anyone else's choices. His cognitive threads are not part of this skill (see the end of this file).

<a id="precognative-analysis"></a>
### [Precognative Analysis] — Transcendent
- **Does:** gives true information from the future that actually happens (not a menu of possible futures). The prediction already accounts for Phill receiving it and acting on it. Randomness does not block it once the random result is part of the causal chain; causal connection matters more than distance in time. In practice he uses it narrowly, one question per use (for example "is the next play a bluff?").
- **Limits:** gives information, not solutions; compels nobody. It may return less detail, a shorter horizon, symbolic or structural hints, redactions or silence when no stable answer can be given. Facts whose disclosure would create a contradiction become inaccessible. Opposing Records reduce what it can reach but never make delivered information false; later answers may clarify but not contradict a concrete earlier one.
- **Knowledge wall:** these rules are continuity mechanics. Characters know only what Phill explained (Aeon, with Jake, Villy and Valdemar present) or what they have seen.
- **Phill's own rule:** he will not use it to predict Mira's, Art's or Eve's personal choices.
- **Distinction:** Convergence models what may happen; Precognative Analysis tells him what does happen.

<a id="stride-through-cause-and-connection"></a>
### [Stride Through Cause and Connection] — Transcendent
- **Does:** genuine connections are paths he can travel. The evolved skill also lets self-generated events and consequences be deferred, relocated, mirrored or routed through valid connections, and lets a severed-source consequence persist once established. Whole-person movement: he can move himself, another person or an object along a reachable relationship (for example Art through Phill↔Art).
- **Limits:** creates no action, force or consequence; grants no general time or causal authority and overrides nobody's agency. Superior Records or authority, inaccessible paths, contradiction, non-separable generation and poor understanding stop it. Consent eases a route but does not create one; unwilling subjects can resist and protected spaces can block transit. A delayed event keeps its own time: freezing Phill alone does not pause it. "A path is still not permission." Evolved from the Divine [Stride Along the Paths Between].

<a id="the-hunt-takes-what-is-returned"></a>
### [The Hunt Takes What Is Returned] — Transcendent
- **Does:** when prey commits force, structure, power, position or consequence in response to the hunt (reaction forces, parries, deflections, reinforcement, barriers, retaliation, counterspells, redirected momentum), that response becomes material the hunt can keep, redirect, chain or repurpose. "The greater the prey's commitment to opposing the Hunt, the more it has given the Hunt to use."
- **Limits:** creates no force, power or consequence that was never generated, and does not automatically overcome superior Records, authority or incompatible effects. Evolved from the Sacred [The Hunt Takes What Is Given].

<a id="the-hunter-s-answer"></a>
### [The Hunter's Answer] — Transcendent
- **Does:** Phill declares an intended outcome for a hunt (historically Victory or Escape). The skill finds a possible self for whom that outcome happens and gives him that self's Bloodline adaptations plus an instinctive pull in the right direction. It can be invoked before a fight, resolving adaptations from a successful future, including how the opponent will react to them: real recursive strategy, not fixed prophecy.
- **Limits:** not future memory and not precognition. Since he altered it with [Desolation of Connection], borrowed adaptations are no longer stripped afterwards: compatible ones may stay, unsupported ones fade. The trade-off is that it no longer protects him from adaptations his body or soul cannot safely tolerate; those simply fail, at real risk to him.

<a id="wounds-the-soul-remembers"></a>
### [Wounds the Soul Remembers] — Transcendent
- **Does:** ties a real, established wound to the target's Truesoul and soulshape, so the injury becomes part of what their body heals back towards. Body-only healing can then reproduce, reopen or regress to the wound; lasting healing needs the soul-level damage repaired, overridden, isolated or removed first or alongside.
- **Limits:** the wound must be real, belong to the target, and be understood well enough. It grants no general Truesoul reading, no identity rewriting and no invented wounds. Superior Records, Truesoul authority, soul defences and stronger healing can resist or overcome it.

[↑ Back to index](#quick-index)

---

<a id="class-skills"></a>
## 2. Class skills — [Relentless Hunter of the Living Principle] (B-grade)

The Transcendent class skills ([Convergence of the Relentless Hunt], [Stride Through Cause and Connection], [Instincts of the Unwritten Hunt], [Wounds the Soul Remembers]) are in section 1.

<a id="archery-of-the-unwritten-hunt"></a>
### [Archery of the Unwritten Hunt] — Mythical
- **Does:** arrows carry bounded hunting intent and conditional behaviour (acceleration, deceleration, curve, timing, orientation can stay unresolved until flight conditions occur). **Relational Pathing:** an arrow's route may run through connections he can legitimately reach, so it can leave one relationship line and arrive from another.
- **Limits:** arrows have no intelligence of their own. Arrows inside Jake's soulbound quiver cannot be pulled or taxed.

<a id="arrow-of-desolation"></a>
### [Arrow of Desolation] — Ancient
- **Does:** a physical arrow carries concentrated Desolation. (Legendary → Ancient at the B-grade rarity audit, 1 Nov; function unchanged.)

<a id="arsenal-of-the-desolate-hunter"></a>
### [Arsenal of the Desolate Hunter] — Ancient
- **Does:** treats bow and paired blades as equally his tools; fast transitions between Shadow, Desolation, mixed and mundane combat.

<a id="continuity-of-the-hunt"></a>
### [Continuity of the Hunt] — Legendary
- **Does:** reduces lost timing, rhythm, intent and tactical continuity when he switches between weapons, Shadow, magic, stealth and direct combat. Evolved from [Seamless Hunt].

<a id="desolate-arcana"></a>
### [Desolate Arcana] — Legendary
- **Does:** advanced shaping of Desolation.
- **Limits:** powerful and flexible, still short of complete mastery of the concept.

<a id="desolate-horizon"></a>
### [Desolate Horizon] — Mythical
- **Does:** projects Desolation across the space between hunter and prey or objective, against barriers, spells, terrain, summons and persistent obstacles.
- **Limits:** narrow and purpose-driven, not general deletion.

<a id="desolation-of-the-supporting-link"></a>
### [Desolation of the Supporting Link] — Mythical
- **Does:** with enough understanding, finds the relationships holding up a hostile phenomenon and aims Desolation at those dependencies.
- **Limits:** needs that understanding first. Evolved from [Desolation's Answer].

<a id="dominion-of-the-horizonless-hunt"></a>
### [Dominion of the Horizonless Hunt] — Mythical
- **Does:** a broad Shadow battlefield shroud, hostile to light, outside perception, foreign mana structures and persistent hostile effects.
- **Limits:** the System catching up to shadow manipulation Phill already did by hand; it did not create that manual work. Evolved from [Night Without Horizon] (Legendary).

<a id="fangs-of-desolation"></a>
### [Fangs of Desolation] — Ancient
- **Does:** contact-timed Desolation through the paired short swords; strong against compromised structures, reinforcement, wounds and linked chains. (Legendary → Ancient at the audit; function unchanged.)

<a id="mark-of-the-relentless-hunter"></a>
### [Mark of the Relentless Hunter] — Legendary
- **Does:** tracks a designated prey's individual existence, beyond ordinary mana-signature tracking.

<a id="reinforcement-of-the-living-hunt"></a>
### [Reinforcement of the Living Hunt] — Mythical
- **Does:** reinforces his body along active load paths, shifting smoothly between efficient sustained output and extreme bursts; can turn force he endures into repositioning or attacks.
- **Limits:** does not negate damage or create force.

<a id="relentless-hunt"></a>
### [Relentless Hunt] — Ancient
- **Does:** builds Hunting Momentum through genuine pursuit; better tracking, navigation, efficiency and sustained pressure.
- **Limits:** no free raw power. (Legendary → Ancient at the audit; function unchanged.)

<a id="the-hunt-does-not-end"></a>
### [The Hunt Does Not End] — Mythical
- **Does:** during a genuine worthy hunt, binds concentration, stamina, mana efficiency, understanding, tracking and rhythm into Hunting Momentum; keeps the hunt coherent through exhaustion.
- **Limits:** does not heal or manufacture adaptations.

<a id="the-hunt-has-no-prescribed-form"></a>
### [The Hunt Has No Prescribed Form] — Divine
- **Does:** a class skill can be expressed through any genuinely compatible combat medium where its original form is not essential (for example a bow technique through blades).
- **Limits:** real prerequisites, authority, Records, relationships and load paths still apply. Evolved from [Predator Without a Prescribed Hunt] (Mythical), his final C-grade class pick.

<a id="the-hunt-proves-its-own-reach"></a>
### [The Hunt Proves Its Own Reach] — Divine
- **Does:** successful interactions with stronger prey can establish specific **Proofs of Reach**, demonstrated possibilities he can build on.
- **Limits:** a proof shows something was possible once; it does not guarantee repeat success, and prey may adapt, defend or overpower. Evolved from the recovered level-320 pick [The Greater Prey Draws the Hunter Higher] (Sacred).

<a id="twin-fangs-of-the-relentless-hunt"></a>
### [Twin Fangs of the Relentless Hunt] — Ancient
- **Does:** an adaptive paired-short-sword framework: complementary blades, fast exploitation, transition and pressure.

<a id="unseen-hunter-beyond-notice"></a>
### [Unseen Hunter Beyond Notice] — Mythical
- **Does:** concealment that attacks each observer channel separately (sight, mana, sound, scent, disturbance, continuity, informational priority) and may plant plausible false evidence.
- **Limits:** not absolute invisibility.

[↑ Back to index](#quick-index)

---

<a id="profession-skills"></a>
## 3. Profession skills — [Crafter of Unbound Worth] (B-grade)

<a id="appraisal-of-form-record-path-and-function"></a>
### [Appraisal of Form, Record, Path, and Function] — Mythical
- **Does:** evidence-based appraisal of an item's form, Records, development, functions, compatibility and interactions; during observed use it can tell roles apart (substrate, catalyst, carrier, active property, contaminant, stabiliser, dependency). Repeated exposure refines the profile.
- **Limits:** gives no unknown recipes, inaccessible Records or unsupported properties; inference stays inference.

<a id="covenants-of-living-connection"></a>
### [Covenants of Living Connection] — Sacred
- **Does:** builds lasting relational architectures with distributed authority, consent, revocation, privacy and disclosure, withdrawal and dissolution. **Directional Authority:** legitimately changeable one-way functions can be inspected, redirected, suspended, made reciprocal or reversed. Current instance: the non-divine Phill↔Artemis Chooser↔Chosen Covenant (`[Chosen by Phill]`), revocable by either party, with a consent-gated "knock", a temporary deliberate-word message window, and request-specific travel permission.
- **Limits:** creates no authority that did not already exist; maker provenance does not override Covenant authority. The Artemis Covenant carries no Blessing, ownership, hierarchy, partner rights, passive sharing, tracking or standing invitation. Third-party Covenants that carry titles are untested. Evolved from [Sigils of Living Connection].

<a id="equipment-that-walks-beside-the-path"></a>
### [Equipment That Walks Beside the Path] — Sacred
- **Does:** equipment with a deep, valid relationship to its bearer can develop while keeping both its own identity and the bearer's independent Path.
- **Limits:** resists, and will not create, structures that overwrite, imprison or dependency-lock a living bearer.

<a id="form-follows-the-living-legacy"></a>
### [Form Follows the Living Legacy] — Mythical
- **Does:** a crafted form can express its current identity and Records instead of freezing a historical template.

<a id="harmonization-of-material-and-record"></a>
### [Harmonization of Material and Record] — Legendary
- **Does:** joins materials through physical and magical compatibility and how their Records express.

<a id="inheritance-without-possession"></a>
### [Inheritance Without Possession] — Sacred
- **Does:** recognises a separable legacy in a valid source and guides it straight into a compatible creation, without Phill claiming it first and without the inheritor becoming the source's continuation. It can carry proven qualities, principles, affinities, Record-bearing truths, tendencies or unfinished purpose. The source may stay intact, give up what is passed on, or be consumed for a deeper inheritance.
- **Limits:** cannot copy souls, Paths, skills, identities, ownership, authority, relationships or other inseparable Records; creates neither consent nor compatibility; cannot preserve what no longer exists. Evolved Epic → Sacred on 1 Nov from [Perfect Harvest of Worthy Prey] while crafting [Troublebug].

<a id="interface-without-assimilation"></a>
### [Interface Without Assimilation] — Divine
- **Does:** builds interfaces between fundamentally different systems (incompatible magic, souls and artificial systems, separate Record frameworks, different permission models, mixed technologies) so they can translate, route, mediate or isolate without either adopting the other's rules. Phill's aim: authority given through an interface belongs to the holder (for example a release the other person controls without needing his goodwill).
- **Limits:** cannot grant permission that was never given, affinity that does not exist, knowledge nobody has, or compatibility that is genuinely impossible. An interface is a third thing with its own state and failure modes. His final C-grade Profession pick (1 Nov).

<a id="legacy-of-worthy-prey"></a>
### [Legacy of Worthy Prey] — Mythical
- **Does:** the defining Records of slain worthy prey can become the foundation of a creation.
- **Limits:** does not copy the prey's soul or skills wholesale.

<a id="perfect-desolate-separation"></a>
### [Perfect Desolate Separation] — Mythical
- **Does:** applies Desolation with extreme precision to unwanted properties, contamination or attachments while keeping the useful parts.

<a id="records-of-the-worthy-hunt"></a>
### [Records of the Worthy Hunt] — Mythical
- **Does:** perceives crafting-relevant Records from the hunt itself, not just from the killed creature.

<a id="repair-through-continuity"></a>
### [Repair Through Continuity] — Legendary
- **Does:** repairs an item through continuity between its surviving structure, compatible material, and the Records of what the item has become.

<a id="shadowed-assembly"></a>
### [Shadowed Assembly] — Legendary
- **Does:** subtle, precise shadow-oriented assembly and crafting (used to make Sable).
- **Limits:** no effect beyond the evolved concept is established. Upgraded Ancient → Legendary when he built the Shadownet translator.

<a id="workshop-of-the-unbound-maker"></a>
### [Workshop of the Unbound Maker] — Mythical
- **Does:** a cross-disciplinary workshop combining materials, mana architecture, inscriptions, conceptual supports and Record-bearing components.

[↑ Back to index](#quick-index)

---

<a id="race-skills"></a>
## 4. Race skills — Human (B)

<a id="adaptive-spirit-of-man"></a>
### [Adaptive Spirit of Man] — Unique
- **Does:** Endurance, Vitality and Agility +10%, with extra growth per Race level (+15 per B-grade level, +10 retroactive per C-grade level, +5 per earlier level). Genuine exposure to unfamiliar environments, conditions or threats becomes more productive for future adaptation.
- **Limits:** no automatic immunity.

<a id="curious-spirit-of-man"></a>
### [Curious Spirit of Man] — Unique
- **Does:** Perception, Intelligence and Willpower +10%, same growth pattern. Genuine investigation of unknown things becomes more productive; sharpens [Sovereign of the Hunt].

<a id="the-abyss-that-remembers-you"></a>
### [The Abyss That Remembers You] — Divine
- **Does:** a passive, reactive identification defence. Casual inspection gets corrupted, contradictory records, static and mild discomfort. A persistent observer's own Records are sampled through the inspection link, distorted, and fed back as if they were Phill's corrupted records. The deeper and harder they probe, the more painful the interference and the more meaningful the false results seem. Phill receives the observer's captured Records cleanly (roughly an unprotected Identify), compartmentalised, and may leave them unread or erase them.
- **Limits:** never reveals Phill's real hidden identity, and never shows the observer accurate information about him. It does not force anyone to keep looking. Its strength depends on Phill's capability, the observer's resistance and the identification method. Separate from the Shroud's own Identify substitution. Whether a "collector" stays in an observer afterwards is unresolved. Added by owner ruling, 10 Nov.

(Human racial skills are exempt from the B-grade rarity reduction.)

[↑ Back to index](#quick-index)

---

<a id="sovereign-of-the-hunt"></a>
## 5. Bloodline — [Sovereign of the Hunt] (Unique)

- **Does:** when he faces an opponent, environment, phenomenon or force beyond him, the Bloodline develops adaptations specific to that problem so he can endure, perceive, resist or contend with it. Temporary adaptations usually recede; extreme survived encounters can leave permanent ones. Since the B-grade evolution, earned adaptations can leave **dormant imprints** that reactivate much faster against a similar later problem and can combine. It can trigger in joyful play as well as danger. A narrow adaptation, "historical continuity as a path", lets him step back to an earlier undecided point in an immediate event he experienced and choose a different continuation.
- **Limits:** copies no abilities, gives no foreign techniques, grants no generic stats and manufactures no unsupported immunities. Adaptation requires survival: he can die before an answer develops. A truly new threat stays new. The historical-continuity use is not time travel: everyone still remembers the original, and later knowledge cannot be carried back.
- **Empathy safeguard:** since the Sim-Jake fight, the connections supporting his empathy are protected, and his old route to switching empathy off is closed, even to his own [Desolation of Connection].
- **Cognitive threads** come from the Bloodline but are not a skill (see below).

[↑ Back to index](#quick-index)

---

<a id="shroud-of-the-primordial"></a>
## 6. From his Blessing — [Shroud of the Primordial] (Divine)

- **Does:** a Primordial-level veil over his Records and status that strongly obstructs appraisal, divination and karmic tracking; scales with Willpower. It is also a presentation layer: each field (Race, Level, Blessing depth, Patron, identity name) can be blocked, permitted or substituted with a different valid answer (for example presenting "Vex — Fox — Level 119"). Granted with the title [Holder of a Primordial's True Blessing] (Aeon Clok).
- **Limits:** strong obscuration, not absolute invisibility or perfect privacy. Level spoofing is bounded by grade plausibility: cross-grade lies are resisted. It hides karma and relationships from tracking but does not stop them forming.

[↑ Back to index](#quick-index)

---

<a id="nascent-personal-authority-principle-bound"></a>
## 7. System recognition — Nascent Personal Authority (Principle-Bound)

Not a discrete System skill, title or affinity, but System-recognised, so it is listed here. Foundational principle: **A Path Is Not Permission**.

- **Does:** direct expression of his own Record-derived standing through understanding and intent: friction, gravity, inertia and entropy changes (for example no friction under a person by changing the ground), moving objects, persistent instructions, anchoring constructs to his claim, and contesting foreign assertions through Standing, Relevance, Scope, Premise and Choice. Since 27 Oct it has a **causal aspect**: it can act on the causal relationship that makes a present consequence true, so the event stays true but the injury, break, poison or fatigue stops being true (causal rejection and the save state).
- **Limits:** poor understanding, competing Authority, superior Records or Domains and System restrictions can defeat it. Not universal anti-Authority, universal jurisdiction or a right to reject any disliked consequence. Causal rejection is easiest on his own body, harder on others (eased by their consent, most by their own rejection of the injury) and untested on unwilling targets, true death, soul injury and large objects. Detail: `Phill_Causal_Rejection_and_Save_State.md`.

[↑ Back to index](#quick-index)

---

<a id="not-system-skills"></a>
## Not System skills

These are inherent abilities or techniques, not skills; they are listed so nobody treats them as missing:

- **Cognitive threads:** independent thinking minds of his, inherent to his Bloodline. About 16 for ordinary functioning; 2,048 comfortable, each about twice as fast as before. Rules that ban magic or skills do not cover them. Detail: `Phill_Cognitive_Architecture.md`.
- **Cognitive and memory partitioning**, novice perspectives and soul-space simulations: `02_Phill_Stat_Sheet.md` §1.12.
- **Shadow armour and shadow skin** (manual shadow work): `Phill_and_Umbra_Shadow_Armour_Skin_and_Travel.md`.
- **Causal event copying**, kill-cost checks, perception sharing and attack-relationship suppression: `02_Phill_Stat_Sheet.md` §1.15 and `Phill_Causal_Rejection_and_Save_State.md`.
- Options he declined at skill selections are listed in `02_Phill_Stat_Sheet.md` §1.15.
