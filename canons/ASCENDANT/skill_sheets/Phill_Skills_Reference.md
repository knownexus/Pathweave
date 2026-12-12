**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this file to update ROOT.

# Phill — Skills Reference

**Purpose:** every System skill Phill currently holds, with what it does and what it cannot do, in one place. Stats, equipment and history are elsewhere; **titles are in `Phill_Titles_Reference.md`** (moved 4 Dec 2026).

**Authority:** a fast-reference mirror of `02_Phill_Stat_Sheet.md` Section 1 (§1.3–§1.8 and §1.14). If anything here disagrees with the stat sheet, the stat sheet wins; fix this file to match. Deeper mechanics: `07b_Mechanics_Reference.md` and the other files in this folder.

**Maintenance:** a `[[sync]]` that adds, evolves or re-rates a skill updates the stat sheet first, then this file, in the same commit (`control/00h` §3).

**Current through:** 12 Dec 2026, Day 112 (`ALT-SYNC-20261212-201`): **Phill's skills are now the Seven Absolute skills** (next section). The Transcendence, Class and Profession entries further down are **historical lineage**, incorporated into the seven and kept for reference, not as separate invocations; Race, Bloodline, Blessing skills, divine faculties and Authority entries remain current. Earlier: 5 Dec 2026, Day 110 (`ALT-SYNC-20261205-189`: the three evolutions of that morning, [Archery Beyond the Foundations of Existence], [The Answer Beyond Possibility] and [Covenants Beyond the Foundations of Existence], are written out below; the new Class skill [Sanctuary Beyond the Reach of Harm] came on 5 Dec); **fully consolidated** from A-grade to divinity on 4 Dec: every track lists only skills he holds now; evolved skills are gone from the lists and recorded in [History of skill changes](#history-of-skill-changes).

## Quick index

**Sections:** [**The Seven Absolute skills (current)**](#the-seven-absolute-skills-current-12-dec) · [Transcendences](#transcendences) · [Class](#class-skills) · [Profession](#profession-skills) · [Race](#race-skills) · [Bloodlines and Blessing skills](#sovereign-of-the-hunt) · [Divine faculties and Authority](#divine-faculties-and-authority) · [Not System skills](#not-system-skills) · [History of skill changes](#history-of-skill-changes)

<!--idx-fold--><details open><summary><b>Quick index table</b> (click to collapse)</summary>

| Skill | Rarity | Track |
|---|---|---|
| [\[Convergence of the Relentless Hunt\]](#convergence-of-the-relentless-hunt) | Transcendent | Transcendence (Class) |
| [\[Desolation of Connection\]](#desolation-of-connection) | Transcendent | Transcendence (own) |
| [\[Identify Beyond Names\]](#identify-beyond-names) | Transcendent | Transcendence (evolved Identify) |
| [\[Instincts of the Unwritten Hunt\]](#instincts-of-the-unwritten-hunt) | Transcendent | Transcendence (Class) |
| [\[Precognative Analysis\]](#precognative-analysis) | Transcendent | Transcendence (Bloodline-born) |
| [\[Stride Through Cause and Connection\]](#stride-through-cause-and-connection) | Transcendent | Transcendence (Class) |
| [\[The Hunt Answers All Opposition\]](#the-hunt-answers-all-opposition) | Transcendent | Transcendence (Class) |
| [\[The Forged Origin\]](#the-forged-origin) | Transcendent | Transcendence (own) |
| [\[The Answer Beyond Possibility\]](#the-answer-beyond-possibility) | Transcendent | Transcendence (evolved from The Hunter's Answer, 5 Dec) |
| [\[Wounds the Soul Remembers\]](#wounds-the-soul-remembers) | Transcendent | Transcendence (Class) |
| [\[That Which Was Shall Be Again\]](#that-which-was-shall-be-again) | Transcendent | Transcendence (Profession) |
| [\[The Principle That Becomes Reality\]](#the-principle-that-becomes-reality) | Transcendent | Transcendence (Profession) |
| [\[Understanding Beyond the Known\]](#understanding-beyond-the-known) | Transcendent | Transcendence (own (13th)) |
| [\[Existence Beyond Necessity\]](#existence-beyond-necessity) | Transcendent | Transcendence (own (14th)) |
| [\[Archery Beyond the Foundations of Existence\]](#archery-beyond-the-foundations-of-existence) | Divine | Class (evolved from Archery of the Unwritten Hunt, 5 Dec) |
| [\[Arrows of the Unmaking Horizon\]](#arrows-of-the-unmaking-horizon) | Sacred | Class |
| [\[The Arsenal That Has Not Chosen\]](#the-arsenal-that-has-not-chosen) | Sacred | Class |
| [\[Avatars of the Unbroken Self\]](#avatars-of-the-unbroken-self) | Divine | Class |
| [\[Continuity of the Hunt\]](#continuity-of-the-hunt) | Legendary | Class |
| [\[Desolate Horizon\]](#desolate-horizon) | Mythical | Class |
| [\[Desolation of the Closed Path\]](#desolation-of-the-closed-path) | Divine | Class |
| [\[Desolation of the Inevitable\]](#desolation-of-the-inevitable) | Divine | Class |
| [\[Sanctuary Beyond the Reach of Harm\]](#sanctuary-beyond-the-reach-of-harm) | Divine | Class |
| [\[Desolation of the Supporting Link\]](#desolation-of-the-supporting-link) | Mythical | Class |
| [\[Fangs of the Ruined Foundation\]](#fangs-of-the-ruined-foundation) | Sacred | Class |
| [\[Freedom of Expression\]](#freedom-of-expression) | Divine | Class |
| [\[The Freedom to Become\]](#the-freedom-to-become) | Divine | Class |
| [\[A Future Worth Preserving\]](#a-future-worth-preserving) | Divine | Class |
| [\[The Hunt Does Not End\]](#the-hunt-does-not-end) | Mythical | Class |
| [\[The Hunt Has No Prescribed Form\]](#the-hunt-has-no-prescribed-form) | Divine | Class |
| [\[The Hunt Proves Its Own Reach\]](#the-hunt-proves-its-own-reach) | Divine | Class |
| [\[The Hunt That Transcends the Journey\]](#the-hunt-that-transcends-the-journey) | Divine | Class |
| [\[The Killing Ground Without Horizon\]](#the-killing-ground-without-horizon) | Divine | Class |
| [\[Mark of the Relentless Hunter\]](#mark-of-the-relentless-hunter) | Legendary | Class |
| [\[No Existence Owes Its Freedom\]](#no-existence-owes-its-freedom) | Divine | Class |
| [\[The Principle of Unrestricted Expression\]](#the-principle-of-unrestricted-expression) | Divine | Class |
| [\[Protection Beyond Presence\]](#protection-beyond-presence) | Divine | Class |
| [\[Reinforcement of the Living Hunt\]](#reinforcement-of-the-living-hunt) | Mythical | Class |
| [\[The Sanctuary No Will May Violate\]](#the-sanctuary-no-will-may-violate) | Divine | Class |
| [\[Silence Beyond the Witness\]](#silence-beyond-the-witness) | Divine | Class |
| [\[Sovereign Arcana of Desolation\]](#sovereign-arcana-of-desolation) | Divine | Class |
| [\[The Unbroken War of a Thousand Fangs\]](#the-unbroken-war-of-a-thousand-fangs) | Sacred | Class |
| [\[The Unseen Architecture of Opposition\]](#the-unseen-architecture-of-opposition) | Divine | Class |
| [\[The World Beyond Opposition\]](#the-world-beyond-opposition) | Divine | Class |
| [\[Architecture Beyond the Foundations of Reality\]](#architecture-beyond-the-foundations-of-reality) | Divine | Profession |
| [\[Comprehension of the Foundational Whole\]](#comprehension-of-the-foundational-whole) | Divine | Profession |
| [\[Covenants Beyond the Foundations of Existence\]](#covenants-beyond-the-foundations-of-existence) | Divine | Profession (evolved from Covenants of Living Connection, 5 Dec) |
| [\[The Craft of the Immaterial World\]](#the-craft-of-the-immaterial-world) | Divine | Profession |
| [\[The Creation That Surpasses Its Maker\]](#the-creation-that-surpasses-its-maker) | Divine | Profession |
| [\[Equipment That Walks Beside the Path\]](#equipment-that-walks-beside-the-path) | Sacred | Profession |
| [\[The Forge of Unbounded Existence\]](#the-forge-of-unbounded-existence) | Divine | Profession |
| [\[Form Follows the Living Legacy\]](#form-follows-the-living-legacy) | Mythical | Profession |
| [\[The Form That Carries No Shape\]](#the-form-that-carries-no-shape) | Divine | Profession |
| [\[The Foundations of Another's Path\]](#the-foundations-of-anothers-path) | Divine | Profession |
| [\[Foundations of the Unwritten Future\]](#foundations-of-the-unwritten-future) | Divine | Profession |
| [\[Foundations Without a Prescribed Horizon\]](#foundations-without-a-prescribed-horizon) | Divine | Profession |
| [\[Harmonization of Material and Record\]](#harmonization-of-material-and-record) | Legendary | Profession |
| [\[Knowledge That Outlives Its Pioneer\]](#knowledge-that-outlives-its-pioneer) | Divine | Profession |
| [\[The Language Beneath Creation\]](#the-language-beneath-creation) | Divine | Profession |
| [\[Legacy of Worthy Prey\]](#legacy-of-worthy-prey) | Mythical | Profession |
| [\[The Open Workshop of Creation\]](#the-open-workshop-of-creation) | Divine | Profession |
| [\[Perfect Desolate Separation\]](#perfect-desolate-separation) | Mythical | Profession |
| [\[Records of the Worthy Hunt\]](#records-of-the-worthy-hunt) | Mythical | Profession |
| [\[Understanding Without Inheritance\]](#understanding-without-inheritance) | Divine | Profession |
| [\[Unity Without Surrender\]](#unity-without-surrender) | Divine | Profession |
| [\[The Workshop of Infinite Inquiry\]](#the-workshop-of-infinite-inquiry) | Divine | Profession |
| [\[Workshop of the Unbound Maker\]](#workshop-of-the-unbound-maker) | Mythical | Profession |
| [\[Existence Without an Ultimate Form\]](#existence-without-an-ultimate-form) | Unique | Race |
| [\[The Possibility That Remains\]](#the-possibility-that-remains) | Unique | Race |
| [\[One Self Across Infinite Horizons\]](#one-self-across-infinite-horizons) | Unique | Race |
| [\[The Divinity That Remains Free\]](#the-divinity-that-remains-free) | Unique | Race |
| [\[Potential Without Precedent\]](#potential-without-precedent) | Unique | Race |
| [\[Adaptive Spirit of Man\]](#adaptive-spirit-of-man) | Unique | Race |
| [\[Curious Spirit of Man\]](#curious-spirit-of-man) | Unique | Race |
| [\[The Abyss That Remembers You\]](#the-abyss-that-remembers-you) | Divine | Race |
| [\[Sovereign of the Hunt\]](#sovereign-of-the-hunt) | Unique | Bloodline |
| [\[The Self-Sown Voice\]](#the-self-sown-voice) | Unique | Bloodline (Forged) |
| [\[The Thousandfold Soul\]](#the-thousandfold-soul) | Unique | Bloodline (Forged) |
| [\[The Bloodline Beyond the Foundations of Infinite Becoming\]](#the-bloodline-beyond-the-foundations-of-infinite-becoming) | Bloodline architecture | Acquired (Project Homecoming) |
| [\[Shroud of the Primordial\]](#shroud-of-the-primordial) | Divine | From [Holder of a Primordial's True Blessing] (kept after the Blessing culminated) |
| [\[The Shadow Cast by All Things\]](#the-shadow-cast-by-all-things) | Divine | From Umbra's True Blessing (kept after it culminated) |
| [\[A Moment Without End\]](#a-moment-without-end) | Divine | Standalone (granted by Clara, 9 Dec) |
| [\[Presence Beyond the Horizon\]](#presence-beyond-the-horizon) | Intrinsic divine faculty | Divine faculty |
| [\[Sanctuary of Self-Determination\]](#sanctuary-of-self-determination) | Intrinsic divine faculty | Divine faculty |
| [\[The Open Path\]](#the-open-path) | Intrinsic divine faculty | Divine faculty |
| [\[Inheritance Without a Ceiling\]](#inheritance-without-a-ceiling) | Intrinsic divine faculty | Divine faculty |
| [\[Divinity Without Dependency\]](#divinity-without-dependency) | Intrinsic divine faculty | Divine faculty |
| [\[The Freedom to Choose Otherwise\]](#the-freedom-to-choose-otherwise) | Intrinsic divine faculty | Divine faculty |
| [\[No Path Is a Prison\]](#no-path-is-a-prison) | Intrinsic divine faculty | Divine faculty |
| [\[Freedom Without Allegiance\]](#freedom-without-allegiance) | Intrinsic divine faculty | Divine faculty |
| [\[The Inviolable Freedom of Being\]](#the-inviolable-freedom-of-being) | Authority | Authority |
| [\[The Sovereignty Beyond the Foundations of All Becoming\]](#the-sovereignty-beyond-the-foundations-of-all-becoming) | Authority | Authority (second; Project Homecoming) |
| [\[Convergence Without Horizons\]](#convergence-without-horizons) | Shared progression architecture | Shared architecture |
</details><!--/idx-fold-->

<!--skill-views:begin-->

**Filtered views** (click to open; markdown has no live filters, so the table above is also grouped here):

<details><summary><b>Filter by rarity</b></summary>

<details><summary>Transcendent (14)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Convergence of the Relentless Hunt\]](#convergence-of-the-relentless-hunt) | Model opponents and identify vulnerabilities across plausible behaviours. |
| [\[Desolation of Connection\]](#desolation-of-connection) | Sever understood connections without necessarily destroying either endpoint. |
| [\[Identify Beyond Names\]](#identify-beyond-names) | Identify what something is and does from available evidence. |
| [\[Instincts of the Unwritten Hunt\]](#instincts-of-the-unwritten-hunt) | Turn knowledge and analysis into adaptive, actionable instincts. |
| [\[Precognative Analysis\]](#precognative-analysis) | Obtain reliable information about the actual future. |
| [\[Stride Through Cause and Connection\]](#stride-through-cause-and-connection) | Travel through genuine connections and relocate or defer causal effects. |
| [\[The Hunt Answers All Opposition\]](#the-hunt-answers-all-opposition) | Turn genuine opposition into leverage against it. |
| [\[The Forged Origin\]](#the-forged-origin) | Create genuine new Bloodlines from understood principles. |
| [\[The Answer Beyond Possibility\]](#the-answer-beyond-possibility) | Find attainable successful possibilities and acquire compatible Bloodline adaptations. |
| [\[Wounds the Soul Remembers\]](#wounds-the-soul-remembers) | Bind existing injuries to the soul so ordinary healing cannot simply erase them. |
| [\[That Which Was Shall Be Again\]](#that-which-was-shall-be-again) | Restore lost, destroyed or deceased existences, including unrealised possibilities. |
| [\[The Principle That Becomes Reality\]](#the-principle-that-becomes-reality) | Use understood principles as construction materials. |
| [\[Understanding Beyond the Known\]](#understanding-beyond-the-known) | Discover new principles beyond established explanations through recursive inquiry. |
| [\[Existence Beyond Necessity\]](#existence-beyond-necessity) | Replace the conditions something depends on to exist. |

</details>

<details><summary>Divine (40)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Archery Beyond the Foundations of Existence\]](#archery-beyond-the-foundations-of-existence) | Express archery through unconventional media and custom existential frameworks. |
| [\[Avatars of the Unbroken Self\]](#avatars-of-the-unbroken-self) | Manifest additional independent bodies of the same self. |
| [\[Desolation of the Closed Path\]](#desolation-of-the-closed-path) | Remove imposed restrictions on development without destroying the subject. |
| [\[Desolation of the Inevitable\]](#desolation-of-the-inevitable) | Challenge imposed inevitability and reopen genuine alternative outcomes. |
| [\[Sanctuary Beyond the Reach of Harm\]](#sanctuary-beyond-the-reach-of-harm) | Protect willing recipients from harmful interactions and hostile environments. |
| [\[Freedom of Expression\]](#freedom-of-expression) | Recompose existing capabilities into alternative compatible expressions. |
| [\[The Freedom to Become\]](#the-freedom-to-become) | Free future development from restrictions on a person's present state. |
| [\[A Future Worth Preserving\]](#a-future-worth-preserving) | Preserve opportunities for recovery, survival and independent development. |
| [\[The Hunt Has No Prescribed Form\]](#the-hunt-has-no-prescribed-form) | Express Class techniques through alternative compatible combat media. |
| [\[The Hunt Proves Its Own Reach\]](#the-hunt-proves-its-own-reach) | Build on demonstrated successes against stronger opposition. |
| [\[The Hunt That Transcends the Journey\]](#the-hunt-that-transcends-the-journey) | Preserve Hunting Momentum across interruptions and concurrent manifestations. |
| [\[The Killing Ground Without Horizon\]](#the-killing-ground-without-horizon) | Establish a distributed Shadow-based combat domain. |
| [\[No Existence Owes Its Freedom\]](#no-existence-owes-its-freedom) | Free willing individuals from existential restrictions on their choices. |
| [\[The Principle of Unrestricted Expression\]](#the-principle-of-unrestricted-expression) | Develop and express Class techniques independently of their original implementation. |
| [\[Protection Beyond Presence\]](#protection-beyond-presence) | Provide sustained protection without needing to be personally present. |
| [\[The Sanctuary No Will May Violate\]](#the-sanctuary-no-will-may-violate) | Protect willing individuals' identity and autonomy against external interference. |
| [\[Silence Beyond the Witness\]](#silence-beyond-the-witness) | Selectively conceal presence and activity from compatible forms of perception. |
| [\[Sovereign Arcana of Desolation\]](#sovereign-arcana-of-desolation) | Shape and manipulate Desolation as a conceptual magical medium. |
| [\[The Unseen Architecture of Opposition\]](#the-unseen-architecture-of-opposition) | Understand opposition through its interconnected principles and dependencies. |
| [\[The World Beyond Opposition\]](#the-world-beyond-opposition) | Make genuinely compatible but conflicting principles coexist. |
| [\[Architecture Beyond the Foundations of Reality\]](#architecture-beyond-the-foundations-of-reality) | Build independent spatial, temporal, magical and conceptual architectures. |
| [\[Comprehension of the Foundational Whole\]](#comprehension-of-the-foundational-whole) | Audit how creations and systems actually work and where they can improve. |
| [\[Covenants Beyond the Foundations of Existence\]](#covenants-beyond-the-foundations-of-existence) | Build independent connections and covenants across incompatible forms of existence. |
| [\[The Craft of the Immaterial World\]](#the-craft-of-the-immaterial-world) | Create functional things from information, relationships and other immaterial foundations. |
| [\[The Creation That Surpasses Its Maker\]](#the-creation-that-surpasses-its-maker) | Create things capable of independently surpassing their maker. |
| [\[The Forge of Unbounded Existence\]](#the-forge-of-unbounded-existence) | Construct or transform the foundations sustaining independent existence. |
| [\[The Form That Carries No Shape\]](#the-form-that-carries-no-shape) | Translate functional designs between compatible implementations. |
| [\[The Foundations of Another's Path\]](#the-foundations-of-anothers-path) | Build personalised learning and development environments. |
| [\[Foundations of the Unwritten Future\]](#foundations-of-the-unwritten-future) | Make previously unattainable possibilities accessible through new foundations. |
| [\[Foundations Without a Prescribed Horizon\]](#foundations-without-a-prescribed-horizon) | Build domains and architectures that can develop beyond their original design. |
| [\[Knowledge That Outlives Its Pioneer\]](#knowledge-that-outlives-its-pioneer) | Create independently developing knowledge and teaching systems. |
| [\[The Language Beneath Creation\]](#the-language-beneath-creation) | Represent underlying principles in a functional symbolic language. |
| [\[The Open Workshop of Creation\]](#the-open-workshop-of-creation) | Build shared research and crafting environments for independent collaborators. |
| [\[Understanding Without Inheritance\]](#understanding-without-inheritance) | Reconstruct how phenomena work without inheriting their creator's Path. |
| [\[Unity Without Surrender\]](#unity-without-surrender) | Integrate independent beings or systems without assimilating them. |
| [\[The Workshop of Infinite Inquiry\]](#the-workshop-of-infinite-inquiry) | Build persistent, configurable environments for concurrent experimentation. |
| [\[The Abyss That Remembers You\]](#the-abyss-that-remembers-you) | Defend against appraisal by reflecting distorted Records back to observers. |
| [\[Shroud of the Primordial\]](#shroud-of-the-primordial) | Conceal or selectively present identity, status and Records. |
| [\[The Shadow Cast by All Things\]](#the-shadow-cast-by-all-things) | Create interactive shadow representations of accessible phenomena for study. |
| [\[A Moment Without End\]](#a-moment-without-end) | Create an invitation-only sanctuary with adjustable time for shared comfort. |

</details>

<details><summary>Sacred (5)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Arrows of the Unmaking Horizon\]](#arrows-of-the-unmaking-horizon) | Carry magical Desolation along a projectile's reachable connections. |
| [\[The Arsenal That Has Not Chosen\]](#the-arsenal-that-has-not-chosen) | Keep multiple viable offensive options open until committing. |
| [\[Fangs of the Ruined Foundation\]](#fangs-of-the-ruined-foundation) | Extend magical Desolation through the foundations supporting a struck target. |
| [\[The Unbroken War of a Thousand Fangs\]](#the-unbroken-war-of-a-thousand-fangs) | Coordinate multiple genuine offensive fronts within one combat architecture. |
| [\[Equipment That Walks Beside the Path\]](#equipment-that-walks-beside-the-path) | Make equipment that develops alongside its bearer. |

</details>

<details><summary>Mythical (9)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Desolate Horizon\]](#desolate-horizon) | Project Desolation across intervening space and obstacles. |
| [\[Desolation of the Supporting Link\]](#desolation-of-the-supporting-link) | Apply Desolation to the dependencies sustaining hostile phenomena. |
| [\[The Hunt Does Not End\]](#the-hunt-does-not-end) | Maintain endurance, focus and efficiency throughout a worthy hunt. |
| [\[Reinforcement of the Living Hunt\]](#reinforcement-of-the-living-hunt) | Reinforce the body for efficient exertion and powerful bursts. |
| [\[Form Follows the Living Legacy\]](#form-follows-the-living-legacy) | Shape creations to express their current identity and Records. |
| [\[Legacy of Worthy Prey\]](#legacy-of-worthy-prey) | Use the defining Records of worthy prey as crafting foundations. |
| [\[Perfect Desolate Separation\]](#perfect-desolate-separation) | Precisely remove unwanted properties and attachments from useful materials. |
| [\[Records of the Worthy Hunt\]](#records-of-the-worthy-hunt) | Harvest crafting-relevant understanding of Records from the hunt itself. |
| [\[Workshop of the Unbound Maker\]](#workshop-of-the-unbound-maker) | Combine multiple crafting disciplines within one workshop. |

</details>

<details><summary>Legendary (3)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Continuity of the Hunt\]](#continuity-of-the-hunt) | Switch combat methods without losing rhythm or continuity. |
| [\[Mark of the Relentless Hunter\]](#mark-of-the-relentless-hunter) | Track a designated prey by its individual existence. |
| [\[Harmonization of Material and Record\]](#harmonization-of-material-and-record) | Combine materials according to physical, magical and Record compatibility. |

</details>

<details><summary>Unique (10)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Existence Without an Ultimate Form\]](#existence-without-an-ultimate-form) | Develop new forms and existential properties without a fixed final state. |
| [\[The Possibility That Remains\]](#the-possibility-that-remains) | Discover unrealised developmental possibilities and their prerequisites. |
| [\[One Self Across Infinite Horizons\]](#one-self-across-infinite-horizons) | Maintain specialised manifestations of one self across independent realities. |
| [\[The Divinity That Remains Free\]](#the-divinity-that-remains-free) | Develop divine identity without being permanently bound to its original form. |
| [\[Potential Without Precedent\]](#potential-without-precedent) | Develop innate racial capabilities beyond inherited species traits. |
| [\[Adaptive Spirit of Man\]](#adaptive-spirit-of-man) | Improve physical attributes and adaptation to unfamiliar conditions. |
| [\[Curious Spirit of Man\]](#curious-spirit-of-man) | Improve mental attributes and learning through investigation. |
| [\[Sovereign of the Hunt\]](#sovereign-of-the-hunt) | Develop problem-specific adaptations through genuine encounters. |
| [\[The Self-Sown Voice\]](#the-self-sown-voice) | Perceive and communicate directly with botanical life. |
| [\[The Thousandfold Soul\]](#the-thousandfold-soul) | Exist in multiple authentic physical bodies sharing one Truesoul and awareness. |

</details>

<details><summary>Authority (2)</summary>

| Skill | Purpose |
| --- | --- |
| [\[The Inviolable Freedom of Being\]](#the-inviolable-freedom-of-being) | Exercise divine Authority to protect freedom, identity and voluntary choice. |
| [\[The Sovereignty Beyond the Foundations of All Becoming\]](#the-sovereignty-beyond-the-foundations-of-all-becoming) | Second Authority: dominion over what was, is and may yet be, and over the foundations through which things become. |

</details>

<details><summary>Intrinsic divine faculty (8)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Presence Beyond the Horizon\]](#presence-beyond-the-horizon) | Extend divine presence across realities to answer requests for help. |
| [\[Sanctuary of Self-Determination\]](#sanctuary-of-self-determination) | Protect existence, identity and independent choice through divine architectures. |
| [\[The Open Path\]](#the-open-path) | Provide accessible knowledge, training and development without imposed allegiance. |
| [\[Inheritance Without a Ceiling\]](#inheritance-without-a-ceiling) | Enable recipients to independently improve upon inherited knowledge and creations. |
| [\[Divinity Without Dependency\]](#divinity-without-dependency) | Sustain divinity without worship or submission. |
| [\[The Freedom to Choose Otherwise\]](#the-freedom-to-choose-otherwise) | Reveal compromised choices and establish genuine alternatives. |
| [\[No Path Is a Prison\]](#no-path-is-a-prison) | Free individuals from unjust restrictions tied to origin, Path or destiny. |
| [\[Freedom Without Allegiance\]](#freedom-without-allegiance) | Provide divine benefits without requiring allegiance or obedience. |

</details>

<details><summary>Bloodline architecture (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[The Bloodline Beyond the Foundations of Infinite Becoming\]](#the-bloodline-beyond-the-foundations-of-infinite-becoming) | Acquired evolved Bloodline architecture: the hunter's adaptation carried beyond its original foundations into permanent, self-directed becoming. |

</details>

<details><summary>Shared progression architecture (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Convergence Without Horizons\]](#convergence-without-horizons) | Share discoveries and development across compatible aspects of Phill's Path. |

</details>

</details>
<details><summary><b>Filter by track</b></summary>

<details><summary>Class (30)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Archery Beyond the Foundations of Existence\]](#archery-beyond-the-foundations-of-existence) | Express archery through unconventional media and custom existential frameworks. |
| [\[Arrows of the Unmaking Horizon\]](#arrows-of-the-unmaking-horizon) | Carry magical Desolation along a projectile's reachable connections. |
| [\[The Arsenal That Has Not Chosen\]](#the-arsenal-that-has-not-chosen) | Keep multiple viable offensive options open until committing. |
| [\[Avatars of the Unbroken Self\]](#avatars-of-the-unbroken-self) | Manifest additional independent bodies of the same self. |
| [\[Continuity of the Hunt\]](#continuity-of-the-hunt) | Switch combat methods without losing rhythm or continuity. |
| [\[Desolate Horizon\]](#desolate-horizon) | Project Desolation across intervening space and obstacles. |
| [\[Desolation of the Closed Path\]](#desolation-of-the-closed-path) | Remove imposed restrictions on development without destroying the subject. |
| [\[Desolation of the Inevitable\]](#desolation-of-the-inevitable) | Challenge imposed inevitability and reopen genuine alternative outcomes. |
| [\[Sanctuary Beyond the Reach of Harm\]](#sanctuary-beyond-the-reach-of-harm) | Protect willing recipients from harmful interactions and hostile environments. |
| [\[Desolation of the Supporting Link\]](#desolation-of-the-supporting-link) | Apply Desolation to the dependencies sustaining hostile phenomena. |
| [\[Fangs of the Ruined Foundation\]](#fangs-of-the-ruined-foundation) | Extend magical Desolation through the foundations supporting a struck target. |
| [\[Freedom of Expression\]](#freedom-of-expression) | Recompose existing capabilities into alternative compatible expressions. |
| [\[The Freedom to Become\]](#the-freedom-to-become) | Free future development from restrictions on a person's present state. |
| [\[A Future Worth Preserving\]](#a-future-worth-preserving) | Preserve opportunities for recovery, survival and independent development. |
| [\[The Hunt Does Not End\]](#the-hunt-does-not-end) | Maintain endurance, focus and efficiency throughout a worthy hunt. |
| [\[The Hunt Has No Prescribed Form\]](#the-hunt-has-no-prescribed-form) | Express Class techniques through alternative compatible combat media. |
| [\[The Hunt Proves Its Own Reach\]](#the-hunt-proves-its-own-reach) | Build on demonstrated successes against stronger opposition. |
| [\[The Hunt That Transcends the Journey\]](#the-hunt-that-transcends-the-journey) | Preserve Hunting Momentum across interruptions and concurrent manifestations. |
| [\[The Killing Ground Without Horizon\]](#the-killing-ground-without-horizon) | Establish a distributed Shadow-based combat domain. |
| [\[Mark of the Relentless Hunter\]](#mark-of-the-relentless-hunter) | Track a designated prey by its individual existence. |
| [\[No Existence Owes Its Freedom\]](#no-existence-owes-its-freedom) | Free willing individuals from existential restrictions on their choices. |
| [\[The Principle of Unrestricted Expression\]](#the-principle-of-unrestricted-expression) | Develop and express Class techniques independently of their original implementation. |
| [\[Protection Beyond Presence\]](#protection-beyond-presence) | Provide sustained protection without needing to be personally present. |
| [\[Reinforcement of the Living Hunt\]](#reinforcement-of-the-living-hunt) | Reinforce the body for efficient exertion and powerful bursts. |
| [\[The Sanctuary No Will May Violate\]](#the-sanctuary-no-will-may-violate) | Protect willing individuals' identity and autonomy against external interference. |
| [\[Silence Beyond the Witness\]](#silence-beyond-the-witness) | Selectively conceal presence and activity from compatible forms of perception. |
| [\[Sovereign Arcana of Desolation\]](#sovereign-arcana-of-desolation) | Shape and manipulate Desolation as a conceptual magical medium. |
| [\[The Unbroken War of a Thousand Fangs\]](#the-unbroken-war-of-a-thousand-fangs) | Coordinate multiple genuine offensive fronts within one combat architecture. |
| [\[The Unseen Architecture of Opposition\]](#the-unseen-architecture-of-opposition) | Understand opposition through its interconnected principles and dependencies. |
| [\[The World Beyond Opposition\]](#the-world-beyond-opposition) | Make genuinely compatible but conflicting principles coexist. |

</details>

<details><summary>Profession (23)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Architecture Beyond the Foundations of Reality\]](#architecture-beyond-the-foundations-of-reality) | Build independent spatial, temporal, magical and conceptual architectures. |
| [\[Comprehension of the Foundational Whole\]](#comprehension-of-the-foundational-whole) | Audit how creations and systems actually work and where they can improve. |
| [\[Covenants Beyond the Foundations of Existence\]](#covenants-beyond-the-foundations-of-existence) | Build independent connections and covenants across incompatible forms of existence. |
| [\[The Craft of the Immaterial World\]](#the-craft-of-the-immaterial-world) | Create functional things from information, relationships and other immaterial foundations. |
| [\[The Creation That Surpasses Its Maker\]](#the-creation-that-surpasses-its-maker) | Create things capable of independently surpassing their maker. |
| [\[Equipment That Walks Beside the Path\]](#equipment-that-walks-beside-the-path) | Make equipment that develops alongside its bearer. |
| [\[The Forge of Unbounded Existence\]](#the-forge-of-unbounded-existence) | Construct or transform the foundations sustaining independent existence. |
| [\[Form Follows the Living Legacy\]](#form-follows-the-living-legacy) | Shape creations to express their current identity and Records. |
| [\[The Form That Carries No Shape\]](#the-form-that-carries-no-shape) | Translate functional designs between compatible implementations. |
| [\[The Foundations of Another's Path\]](#the-foundations-of-anothers-path) | Build personalised learning and development environments. |
| [\[Foundations of the Unwritten Future\]](#foundations-of-the-unwritten-future) | Make previously unattainable possibilities accessible through new foundations. |
| [\[Foundations Without a Prescribed Horizon\]](#foundations-without-a-prescribed-horizon) | Build domains and architectures that can develop beyond their original design. |
| [\[Harmonization of Material and Record\]](#harmonization-of-material-and-record) | Combine materials according to physical, magical and Record compatibility. |
| [\[Knowledge That Outlives Its Pioneer\]](#knowledge-that-outlives-its-pioneer) | Create independently developing knowledge and teaching systems. |
| [\[The Language Beneath Creation\]](#the-language-beneath-creation) | Represent underlying principles in a functional symbolic language. |
| [\[Legacy of Worthy Prey\]](#legacy-of-worthy-prey) | Use the defining Records of worthy prey as crafting foundations. |
| [\[The Open Workshop of Creation\]](#the-open-workshop-of-creation) | Build shared research and crafting environments for independent collaborators. |
| [\[Perfect Desolate Separation\]](#perfect-desolate-separation) | Precisely remove unwanted properties and attachments from useful materials. |
| [\[Records of the Worthy Hunt\]](#records-of-the-worthy-hunt) | Harvest crafting-relevant understanding of Records from the hunt itself. |
| [\[Understanding Without Inheritance\]](#understanding-without-inheritance) | Reconstruct how phenomena work without inheriting their creator's Path. |
| [\[Unity Without Surrender\]](#unity-without-surrender) | Integrate independent beings or systems without assimilating them. |
| [\[The Workshop of Infinite Inquiry\]](#the-workshop-of-infinite-inquiry) | Build persistent, configurable environments for concurrent experimentation. |
| [\[Workshop of the Unbound Maker\]](#workshop-of-the-unbound-maker) | Combine multiple crafting disciplines within one workshop. |

</details>

<details><summary>Transcendence (14)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Convergence of the Relentless Hunt\]](#convergence-of-the-relentless-hunt) | Model opponents and identify vulnerabilities across plausible behaviours. |
| [\[Desolation of Connection\]](#desolation-of-connection) | Sever understood connections without necessarily destroying either endpoint. |
| [\[Identify Beyond Names\]](#identify-beyond-names) | Identify what something is and does from available evidence. |
| [\[Instincts of the Unwritten Hunt\]](#instincts-of-the-unwritten-hunt) | Turn knowledge and analysis into adaptive, actionable instincts. |
| [\[Precognative Analysis\]](#precognative-analysis) | Obtain reliable information about the actual future. |
| [\[Stride Through Cause and Connection\]](#stride-through-cause-and-connection) | Travel through genuine connections and relocate or defer causal effects. |
| [\[The Hunt Answers All Opposition\]](#the-hunt-answers-all-opposition) | Turn genuine opposition into leverage against it. |
| [\[The Forged Origin\]](#the-forged-origin) | Create genuine new Bloodlines from understood principles. |
| [\[The Answer Beyond Possibility\]](#the-answer-beyond-possibility) | Find attainable successful possibilities and acquire compatible Bloodline adaptations. |
| [\[Wounds the Soul Remembers\]](#wounds-the-soul-remembers) | Bind existing injuries to the soul so ordinary healing cannot simply erase them. |
| [\[That Which Was Shall Be Again\]](#that-which-was-shall-be-again) | Restore lost, destroyed or deceased existences, including unrealised possibilities. |
| [\[The Principle That Becomes Reality\]](#the-principle-that-becomes-reality) | Use understood principles as construction materials. |
| [\[Understanding Beyond the Known\]](#understanding-beyond-the-known) | Discover new principles beyond established explanations through recursive inquiry. |
| [\[Existence Beyond Necessity\]](#existence-beyond-necessity) | Replace the conditions something depends on to exist. |

</details>

<details><summary>Divine faculty (8)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Presence Beyond the Horizon\]](#presence-beyond-the-horizon) | Extend divine presence across realities to answer requests for help. |
| [\[Sanctuary of Self-Determination\]](#sanctuary-of-self-determination) | Protect existence, identity and independent choice through divine architectures. |
| [\[The Open Path\]](#the-open-path) | Provide accessible knowledge, training and development without imposed allegiance. |
| [\[Inheritance Without a Ceiling\]](#inheritance-without-a-ceiling) | Enable recipients to independently improve upon inherited knowledge and creations. |
| [\[Divinity Without Dependency\]](#divinity-without-dependency) | Sustain divinity without worship or submission. |
| [\[The Freedom to Choose Otherwise\]](#the-freedom-to-choose-otherwise) | Reveal compromised choices and establish genuine alternatives. |
| [\[No Path Is a Prison\]](#no-path-is-a-prison) | Free individuals from unjust restrictions tied to origin, Path or destiny. |
| [\[Freedom Without Allegiance\]](#freedom-without-allegiance) | Provide divine benefits without requiring allegiance or obedience. |

</details>

<details><summary>Race (8)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Existence Without an Ultimate Form\]](#existence-without-an-ultimate-form) | Develop new forms and existential properties without a fixed final state. |
| [\[The Possibility That Remains\]](#the-possibility-that-remains) | Discover unrealised developmental possibilities and their prerequisites. |
| [\[One Self Across Infinite Horizons\]](#one-self-across-infinite-horizons) | Maintain specialised manifestations of one self across independent realities. |
| [\[The Divinity That Remains Free\]](#the-divinity-that-remains-free) | Develop divine identity without being permanently bound to its original form. |
| [\[Potential Without Precedent\]](#potential-without-precedent) | Develop innate racial capabilities beyond inherited species traits. |
| [\[Adaptive Spirit of Man\]](#adaptive-spirit-of-man) | Improve physical attributes and adaptation to unfamiliar conditions. |
| [\[Curious Spirit of Man\]](#curious-spirit-of-man) | Improve mental attributes and learning through investigation. |
| [\[The Abyss That Remembers You\]](#the-abyss-that-remembers-you) | Defend against appraisal by reflecting distorted Records back to observers. |

</details>

<details><summary>Bloodline (3)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Sovereign of the Hunt\]](#sovereign-of-the-hunt) | Develop problem-specific adaptations through genuine encounters. |
| [\[The Self-Sown Voice\]](#the-self-sown-voice) | Perceive and communicate directly with botanical life. |
| [\[The Thousandfold Soul\]](#the-thousandfold-soul) | Exist in multiple authentic physical bodies sharing one Truesoul and awareness. |

</details>

<details><summary>Authority (2)</summary>

| Skill | Purpose |
| --- | --- |
| [\[The Inviolable Freedom of Being\]](#the-inviolable-freedom-of-being) | Exercise divine Authority to protect freedom, identity and voluntary choice. |
| [\[The Sovereignty Beyond the Foundations of All Becoming\]](#the-sovereignty-beyond-the-foundations-of-all-becoming) | Second Authority: dominion over what was, is and may yet be, and over the foundations through which things become. |

</details>

<details><summary>From Umbra's True Blessing (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[The Shadow Cast by All Things\]](#the-shadow-cast-by-all-things) | Create interactive shadow representations of accessible phenomena for study. |

</details>

<details><summary>From [Holder of a Primordial's True Blessing] (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Shroud of the Primordial\]](#shroud-of-the-primordial) | Conceal or selectively present identity, status and Records. |

</details>

<details><summary>Standalone (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[A Moment Without End\]](#a-moment-without-end) | Create an invitation-only sanctuary with adjustable time for shared comfort. |

</details>

<details><summary>Acquired Bloodline architecture (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[The Bloodline Beyond the Foundations of Infinite Becoming\]](#the-bloodline-beyond-the-foundations-of-infinite-becoming) | Acquired evolved Bloodline architecture: the hunter's adaptation carried beyond its original foundations into permanent, self-directed becoming. |

</details>

<details><summary>Shared architecture (1)</summary>

| Skill | Purpose |
| --- | --- |
| [\[Convergence Without Horizons\]](#convergence-without-horizons) | Share discoveries and development across compatible aspects of Phill's Path. |

</details>

</details>
<!--skill-views:end-->


**Phill now (5 Dec 2026, Day 110): Divine**, [God of Freedom and Unbound Potential], "The Unbound". Race **[Eidolon of Unbound Becoming]** (kept through Project Homecoming, 12 Dec, `02` §1.39; 4,000 from 6 Dec, `02` §1.37; was 1,874; Unique Lifeform, ×6.0), Class **[Guardian of the Inviolable Choice]** (4,000; was 1,752; **[Unwritten Guardian of the Inviolable Choice]** from 12 Dec, `02` §1.39), Profession **[Architect of Unbound Horizons]** (4,000; was 1,996; **[Genesis Architect of Unbound Horizons]** from 12 Dec); **Fourth Circle**; **14 Transcendences**; Bloodlines [Sovereign of the Hunt], [The Self-Sown Voice], [The Thousandfold Soul], plus the acquired [The Bloodline Beyond the Foundations of Infinite Becoming] (12 Dec); Authority [The Inviolable Freedom of Being]; second Authority [The Sovereignty Beyond the Foundations of All Becoming] (12 Dec, Project Homecoming). Chosen: Aven, Clara, Novi.

**How this sheet is organised:** each track lists **every skill he holds now**, whatever grade it was gained at. Skills gained at A-grade, S-grade and divinity are all simply his Class, Profession or Race skills. When a skill evolved, the new skill **replaces** the old entry and names its predecessor; the old skill no longer exists (the full chain is in [History of skill changes](#history-of-skill-changes)). The System confirmed at each evolution that existing skills not evolved are kept (`TX-ASC-20261203-082`, `-084`, `-092`).


[↑ Back to index](#quick-index)

---

## The Seven Absolute skills (current, 12 Dec)

*Owner-confirmed 12 Dec 2026; `02` §1.39 wins on conflict. Source `TX-ASC-20261212-001` msg 1366. One line per aspect: what it does at full strength, and its source-stated limits. Full descriptions with scale, examples and combinations: `Phill_Seven_Absolute_Skills.md`. The constituents they hold (227 distinct; the System counted 228): `Phill_Absolute_Constituent_Audit.md`. Where each former skill went, and the slot count (79 registered skills before, 18 after): `Phill_Skill_Slot_Accounting.md`.*

**Invocation:** `[Skill: Aspect + Aspect]`; aspects combine across skills. **Costs:** no mandatory sacrifice; ordinary costs of the action. **Shared:** every aspect is independently accessible, self-developing and may evolve on its own; no predetermined qualitative ceiling.

### 1. [The Unwritten Hunt] — Absolute Class
*Every fight, from the first shot to the last. Cut anything, end anything reachable, kill gods.*

- **Desolation** (*cut any relationship in existence*): Desolation severs relationships between things and leaves both ends intact. The relationship can be physical, magical, spiritual, causal, temporal, conceptual or existential. Nothing is inherently exempt, whether existence, divinity, Authority or established truth. A cut stays cut, with no upkeep, until Phill chooses to restore it. **Limits:** a consequence can be redirected only once it exists, so damage already taken cannot be redirected. Cutting "fatal" from "death" does not heal the wound. A target's real conceptual resistance and existential weight still count.
- **Finality** (*reach the ending without fighting the fight*): Finality realises a genuinely attainable outcome directly, without performing the intermediate steps. It can also **widen what counts as attainable.** It changes the conditions that block an outcome, opens routes that skip normal cause and effect, and resolves contradictory prerequisites. Several endings can be realised at once. **Limits:** the outcome must really be attainable through his capabilities. Declaring it does nothing. Finality can't turn a logically or existentially impossible outcome into a guaranteed one. It can't ignore genuinely superior opposition.
- **Godfall** (*the god-killing toolkit*): Godfall fights divinity on its own terms. It attacks the **principles** an Authority runs on, not just the Authority's output. It neutralises divine power and removes the advantages a god gets purely from rank. **Limits:** Godfall never takes another being's Authority, Records, divinity or identity. Repeated, trivial opposition doesn't give endless growth.
- **Archery** (*the bow as a discipline, not a weapon*): Archery is mastery of the shot through any medium: physical, magical, spiritual, spatial or conceptual. It needs no bow if anything else will serve. Every projectile is programmable. **Limits:** force and energy are split between projectiles, not copied. One shot split into a thousand carries a thousandth of the force each.
- **Arsenal** (*every weapon, one fighter*): Arsenal is combat mastery that is not locked to any weapon. Blades, bows, fists, shadows, magic and constructs run as one continuous sequence. Phill can take an enemy's technique apart and rebuild it as his own. **Limits:** ordinary combat costs only.
- **Opposition** (*their strength becomes his*): whatever an opponent commits becomes leverage. That includes force, mana, a defence, soul pressure, exercised Authority and Records-backed resistance. The opposition also makes him permanently stronger. **Limits:** the opposition must be real. The aspect doesn't invent a response the enemy never made, steal Authority, or grow from repetitive, trivial opposition.
- **Dominion** (*the battlefield obeys him*): Dominion builds combat realities whose laws are his hunting principles. It contests the rules of a hostile reality he is fighting in. **Limits:** bounded by his available power, understanding and the principles opposing him.
- **Pursuit** (*nothing he hunts escapes*): Pursuit locks on, tracks and stays on a target across any compatible boundary: distance, reality, concealment or time. It hunts along *attainable* paths, not only visible ones. **Limits:** none stated beyond power and opposition.
- **Soulwound** (*injuries that healing cannot fix*): Soulwound binds a wound to the target's soulshape and Truesoul, so that ordinary healing **reproduces or reopens it**. **Limits:** Soulwound can't create injuries, doesn't give unrestricted Truesoul access and doesn't automatically bypass a target's soul protections.
- **Reinforcement** (*body and weapon at impossible output*): Reinforcement strengthens bodies and manifested structures along their actual load paths. Phill can switch instantly between efficient sustained effort and extreme bursts, and he turns force he endures into motion or counterattack. **Limits:** force and resources aren't duplicated.

**Signature combinations:** `[Archery + Desolation]`: a shot that cuts whatever it hits. `[Finality + Godfall]`: a god's defeat made the attainable ending. `[Pursuit + Finality]` (with Unwitnessed Action): the hunt that ends before anyone knows it started.

### 2. [Inviolable Existence] — Absolute Class
*He cannot be unmade, and neither can what he protects. Defence, restoration, continuity, and freedom for others.*

- **Aegis** (*protection that never needs him awake*): Aegis is a layered, redundant, self-improving defence against every category of harm: physical, magical, spiritual, conceptual, causal, temporal and existential. It runs **without awareness or reaction.** It contests whether his defeat is attainable at all. **Limits:** truly unknown sovereign principles beyond anything tested are met with adaptive resistance, which the source marks unverified. Voluntary contact, healing and consensual change pass through by design.
- **Restoration** (*nothing he cares about stays lost*): Restoration brings back what was damaged, destroyed, dead or annihilated through its authentic identity, with no time reversal needed. It can also make real the **successful version of something that never existed**. **Limits:** a restored person is the original person, independent, and not a copy. A creation can come back with the Records of its success but without the knowledge of how it was made.
- **Sanctuary** (*safe ground anywhere, for anyone he chooses*): Sanctuary creates independently maintained protective environments around himself or willing recipients. They keep people safe while those people still interact normally with the world. **Limits:** recipients control their participation and can leave. (The temporal sanctuary [A Moment Without End] is a separate, standalone skill.)
- **Continuity** (*he survives the end of everything around him*): Continuity gives him redundant, independent foundations of his existence. His identity, mind, memories, abilities and Records survive the loss of any body, anchor or supporting reality. **Limits:** none stated beyond real compatibility in transitions.
- **Manifestation** (*many of him, one self*): Manifestation runs several independently sustained manifestations of one authentic existence at once. Each can have its own form, focus and abilities, and all share one identity. **Limits:** manifestations don't duplicate his attributes, resources or Records.
- **Liberation** (*break the chains on anyone who wants free*): Liberation finds and breaks imposed dependencies, compulsion, identity restrictions, stolen Records and anything else limiting a person's self-determination. It then builds a viable alternative so that freedom doesn't kill them. **Limits:** freedom includes the freedom to keep a relationship, duty or purpose. He gains no ownership over anyone he frees and doesn't decide their choices.
- **Personhood** (*make the made into someone*): Personhood helps beings born of constructs, simulations, collectives or dependent realities become fully independent persons. It preserves who they already are. **Limits:** compatibility and consent are needed. The aspect doesn't assume every construct or simulation is conscious. A consciousness that emerges stays outside the creator's identity and control.
- **Preservation** (*nothing lost in transition*): Preservation carries identities, abilities, Records, relationships, equipment and infrastructure through existential transitions intact. It authenticates who is crossing and blocks replacement or duplication. **Limits:** matching memories or an identical signature alone don't prove identity. Replacement, duplication and accidental assimilation are blocked.

**Signature combinations:** `[Aegis + Continuity]`: effectively unkillable in tested models. `[Sanctuary + Liberation]`: free someone and keep them safe while they rebuild. `[Restoration + Personhood]`: bring someone back as their own independent self.

### 3. [Beyond the Veil] — Absolute Class
*He is seen only when he chooses, by whom he chooses, as much as he chooses. Even at full power, even by gods.*

- **Concealment** (*invisible to gods, even at full output*): Concealment is intrinsic, selective concealment of everything about his presence: appearance, sound, scent, mana, hostility and magic. Power doesn't give him away. He can hide while exerting everything he has. **Limits:** genuinely superior conceptual perception can still see through it. It doesn't automatically beat every observer or erase existing relationships.
- **Knowability** (*control what anyone can know about him*): Knowability is sovereign control over information about his existence: identity, abilities, Records, Truesoul and nature. It resists even **Authorities whose purpose is discovery, revelation and truth**. **Limits:** information he deliberately discloses stays available on the terms he set. It doesn't erase what others already know.
- **Unwitnessed Action** (*acts with no trail*): Unwitnessed Action separates what he does from every trace of it: evidence, signature, origin and the chain of inference. Consequences happen, and nobody can tie them to him unless he wants them to. **Limits:** contestable by genuinely opposing principles.
- **Shadow** (*darkness as a medium*): Shadow uses shadow and darkness as working materials for concealment, movement, observation, interaction and sustained constructs. They need not behave like optical shadows. **Limits:** none stated beyond opposing principles.
- **Assassination** (*the mortal who kills gods unseen*): Assassination is the precise covert killing approach: authentic observation, structural analysis and exploited weakness. Intent, preparation and delivery are all concealed. The simulation rebuilt his Class around one goal: to make killing a god viable. **Limits:** Assassination doesn't guarantee victory, damage or passage through defences that are genuinely superior.
- **Privacy** (*spaces even the System can't see*): Privacy creates sustained private spaces, channels, research environments and information systems. These are closed to anyone he hasn't authorised, including System-level and divine observation where his sovereignty suffices. **Limits:** none beyond what his sovereign capability can actually hold.

**Signature combinations:** `[Knowability + Unwitnessed Action]`: unknowable and untraceable. `[Concealment + Assassination]` (with Finality): the god-kill nobody sees. `[Privacy + Athenaeum]`: secret research at time-dilated speed.

### 4. [Genesis Unbound] — Absolute Profession
*Create anything he understands, at any rarity, in any medium, including things that outgrow him.*

- **Artifice** (*crafting with no rarity ceiling*): Artifice designs, builds, enchants, refines, repairs and transforms physical, magical, spiritual and conceptual artefacts from understanding, not recipes. He can originate **entirely new kinds of item function** and push items **past existing rarity classifications**. **Limits:** real materials and energy are still required.
- **Immaterial Craft** (*build with ideas*): Immaterial Craft makes working creations out of information, relationships, processes, concepts, Records and principles. No physical substrate is needed. **Limits:** unsupported concepts and resources can't be conjured by declaring them.
- **Principle** (*discovered laws as building material*): Principle uses discovered principles as the foundations of creations. They are the material itself, not enchantments laid on top. An improvement to one principle propagates to every compatible principle. **Limits:** requires genuine understanding and validation.
- **Worldmaking** (*build realities, nest them, set their time*): Worldmaking designs and sustains independent realities with their own spatial, temporal, physical, magical, conceptual and existential laws. These realities run their own infrastructure, can persist without him and can outgrow their design. Realities can build further realities. **Limits:** opposing Authority and fundamentally incompatible conditions still apply.
- **Bloodline Forge** (*create Bloodlines*): Bloodline Forge originates genuine Bloodlines by rebuilding an understood capability as an innate trait of a Truesoul. Each Bloodline has its own identity, Records and growth potential. **Limits:** this needs genuine understanding, real compatibility and the recipient's consent. No foreign Bloodline, Truesoul or identity is taken. The price is the earned knowledge, and it isn't consumed.
- **Living Legacy** (*gear that grows with its bearer*): Living Legacy preserves, refines and passes on separable legacies. It makes equipment that develops alongside its bearer and shares discoveries without duplicating anything. **Limits:** the gear never overrides the bearer's Path or makes them dependent on it.
- **Independent Creation** (*creations that surpass their creator*): Independent Creation gives creations real progression, qualitative evolution and the ability to make discoveries **beyond Phill's own skill**. The creator is no longer the ceiling. **Limits:** genuine research is still required. Non-conscious creations don't become people through autonomy alone, and conscious ones own their discoveries.
- **Workshop** (*self-building, self-running production*): Workshop builds independently sustained crafting, manufacturing and experimental infrastructure. It is automated, parallel and non-sequential, and it improves its own operation. **Limits:** resources, capacity and unique Records are tracked honestly. Nothing is duplicated for free. (The Genesis Nexus is a separate, independent foundation.)
- **Embodiment** (*build bodies and the foundations of being*): Embodiment constructs and transforms the foundations that sustain living, distributed, collective and multiversal existences. That includes personal faculties and intrinsic capabilities. **Limits:** compatibility, and consent when another person's existence is involved.

**Signature combinations:** `[Principle + Worldmaking]`: a reality built on his own laws. `[Artifice + Independent Creation]`: gear that outgrows its maker. `[Workshop + Time]`: years of production per external hour.

### 5. [The Infinite Mind] — Absolute Profession
*A mind that multiplies, never overloads, sees the true future, and invents new ways to think.*

- **Cognition** (*many minds, one self, never overwhelmed*): Cognition lets him split, combine and develop many cognitive processes inside one identity. His mind invents new ways of thinking and can't be overloaded. **Limits:** his innate cognitive capacity stays his own. The skill shapes how that capacity is used and expanded.
- **Identification** (*know what anything is*): Identification recognises people, items, systems, phenomena, principles and relationships from accessible evidence. It labels exactly how sure he is. **Limits:** superior privacy and genuinely inaccessible information still stop it.
- **Analysis** (*see the whole architecture and its weak points*): Analysis understands systems as interconnected wholes. It models abilities, intent, Records, dependencies and potential, and finds the vulnerabilities common to every plausible explanation. Its understanding is recursive and accelerates under pressure. **Limits:** models stay models. They don't become fact through confidence or computing power.
- **Instinct** (*understanding compressed into reflex*): Instinct turns everything he has genuinely learned into immediate, self-revising instinct. **Limits:** instincts stay open to revision.
- **Precognition** (*read the real future*): Precognition gets information from **the future that actually happens**, including the effects of his own knowing it. Random outcomes are included when they're part of the causal chain. **Limits:** It can't give a false concrete answer. Opposing Records can restrict it but never make delivered information false. It gives information, not control over outcomes or others' choices. His commitments about predicting Mira's, Art's and Eve's personal choices still stand. This aspect comes from the real Path. It is distinct from the simulation's prospective analysis.
- **Discovery** (*invent new ways to discover*): Discovery investigates genuinely new principles beyond known explanations, without needing to go step by step. Every discovery improves the discovering itself. **Limits:** genuine research is still required, and knowledge isn't manufactured.
- **Prospective Research** (*research the discoveries he hasn't made yet*): Prospective Research investigates attainable future discoveries, experiments and development paths. It sets up their conditions, validates them and brings back understood results. **Limits:** it doesn't manufacture unsupported knowledge or hand over finished inventions arbitrarily.
- **Athenaeum** (*a self-running research institute*): Athenaeum is an autonomous, non-conscious research architecture. It is distributed across independent environments and time rates, runs experiments, validates them and improves its own methods. **Limits:** the research systems stay non-conscious.
- **Language** (*understand and speak anything*): Language understands, develops and translates communication of every kind: linguistic, mathematical, magical, conceptual and existential. **Limits:** it gives no unrestricted access to thoughts or private knowledge.

**Signature combinations:** `[Identification + Analysis]`: total read of an opponent. `[Athenaeum + Time + Privacy]`: secret research at a millionfold speed. `[Precognition + Possibility]`: the real future against every attainable alternative.

### 6. [Beyond Every Horizon] — Absolute Class
*Go anywhere, any when-rate, along any connection; rewrite what is possible.*

- **Stride** (*travel along connections, not distance*): Stride moves through any legitimately accessible relationship: physical, spatial, magical, spiritual, causal or conceptual. It steps along the link between two people, objects or places instead of crossing the space between them. Its principles refine themselves beyond spatial, causal and temporal pathways. **Limits:** a connection doesn't give permission to enter protected spaces or move unwilling people.
- **Space** (*geometry on command*): Space manipulates spatial relationships, geometry and distance, and builds sustained spatial structures. **Limits:** none stated beyond power and opposing principles.
- **Time** (*millionfold dilation and climbing*): Time accelerates, decelerates, suspends and synchronises time, and builds independent temporal environments. Temporal architectures **improve their own acceleration with no preset ceiling** and can be nested. **Limits:** none stated beyond power and the attainable principles available.
- **Causality** (*move cause and effect*): Causality manipulates accessible causal relationships: the timing, location and destination of events and consequences. It sits under his Authority over what was, is and may yet be. **Limits:** it doesn't duplicate force, energy or events. A deferred event keeps its own time progression unless separately altered.
- **Possibility** (*make the impossible attainable*): Possibility explores possible histories, futures and alternative states, and finds real paths to a goal. It also **expands what is possible**, building the supporting principles that turn a previously unattainable outcome into an attainable one. **Limits:** possibility isn't certainty. The foundations must be genuinely achievable.
- **The Answer** (*borrow from his own successful futures*): The Answer finds the versions of himself that succeed at a chosen goal and takes their adaptations into his Bloodline. That includes versions that need causal, temporal or existential developments he can really bring about. **Limits:** unsupported adaptations may fade, and unsafe ones can still hurt him. It never takes foreign Bloodlines, skills, Authority or future memories.
- **Passage** (*travel between realities*): Passage traverses between independent realities and existential frameworks. It works even where no spatial, temporal or causal pathway exists, by building the supporting principles. It authenticates destinations and keeps travellers and their infrastructure intact. **Limits:** the destination must be genuinely compatible. Opposing principles count, and consent is required.

**Signature combinations:** `[Stride + Causality]`: arrive before the effect does. `[Time + Workshop]`: centuries of work in an evening. `[Possibility + Finality]`: build the route to the impossible ending, then take it.

### 7. [The Freedom to Become] — Absolute Profession
*His growth answers to no system. Rewrite how he levels, evolve any ability beyond its tier, originate new powers, and keep everything.*

- **Ascendancy** (*rewrite his own growth, retroactively*): Ascendancy researches and refines his own growth: schedules, attribute gains, intrinsic development and how Records turn into power. Improvements apply **retroactively**, rewriting past growth at the better rate, and keep working even when ordinary levelling is capped. **Limits:** it rests on authentic achievement only. Nothing is manufactured or counted twice.
- **Apotheosis** (*evolve any ability past its tier*): Apotheosis researches and realises qualitative evolution of any skill, aspect, faculty or intrinsic trait, independently. That includes evolution beyond every established rarity class, with no godhood required. **Limits:** a new tier needs a real functional or foundational advance. Better naming doesn't count.
- **Origin** (*create powers no system offers*): Origin creates genuinely new capabilities, disciplines, principles and ways of developing. It can make whole new aspects or domains when nothing existing fits a discovery, with no System offering required. **Limits:** it rests on genuine understanding.
- **Architecture** (*rebuild his own power without losing anything*): Architecture lets him restructure, split, merge and refine conceptual architectures, his skills included, with **guaranteed zero loss** of function, potency, independence, Records or potential. **Limits:** no new mandatory dependencies, and severed prices stay severed.
- **Expression** (*one principle, any medium*): Expression separates a capability's principle from how it was first implemented and expresses it through any compatible medium. **Limits:** the expressions must be genuinely compatible.
- **Convergence** (*everything strengthens everything*): Convergence creates voluntary, reciprocal development between independent abilities, people, artefacts and systems. A gain in one feeds the others, with no shared point of failure and no forced merging. **Limits:** it never forces integration or costs anyone their individuality.
- **Covenant** (*bonds that outlast their foundations*): Covenant builds sustained relationships between people, objects, principles, systems and realities. They can be consent-based exchanges, communication links, delegations of Authority or shared purposes, and they **survive changes to whatever first supported them**. **Limits:** it doesn't manufacture consent or grant powers the participants don't legitimately have. Existing covenants keep their exact terms.
- **Potential** (*unlock what others could become*): Potential sees a person's unrealised potential and builds the foundation through which they can genuinely use it. It helps them find their own Path without choosing it for them. **Limits:** they keep independence and ownership, and can refuse, withdraw or choose otherwise.
- **Sovereignty** (*his own foundations, no god required*): Sovereignty establishes independent foundational principles within his own legitimate sovereign scope. It contests imposed limits and reconciles opposing principles without either losing what defines it. **Limits:** it gives no unconditional superiority over anyone else's sovereignty.

**Signature combinations:** `[Architecture + Apotheosis]`: rebuild and evolve any ability losslessly. `[Ascendancy + The Answer]`: grow toward a successful future self. `[Origin + Expression]`: a new power, usable in every medium.

[↑ Back to index](#quick-index)

---
## Transcendences

*Historical lineage since 12 Dec (incorporated into the Seven Absolute skills above).*

<!--category-fold--><details open><summary><b>View transcendences (14 entries)</b></summary>

**Fourteen held.** Known positions: **5th** [The Hunt Takes What Is Returned] (Ch. 51; now [The Hunt Answers All Opposition]), **6th** [Precognative Analysis], **10th** [The Forged Origin] (20 Nov), **11th** [That Which Was Shall Be Again] (26 Nov), **12th** [The Principle That Becomes Reality] (2–3 Dec), **13th** [Understanding Beyond the Known] (3 Dec), **14th** [Existence Beyond Necessity] (4 Dec); the others are [Desolation of Connection], [Convergence of the Relentless Hunt], [Stride Through Cause and Connection], [Instincts of the Unwritten Hunt], [Wounds the Soul Remembers], [Identify Beyond Names] and [The Hunter's Answer] (order in `02` §1.3 and `07b`). Some came from his Class or Profession and still belong to that Path; they are listed here, not in the track lists. (A 3 Dec message saying "twelve" was stale; owner, 4 Dec.)

**Prices (owner, 10 Nov):** [Desolation of Connection] originally cost a random connection of equal value for every cut; his first use severed that cost. Of the later Transcendences, those whose price is collected after the effect had that link severed; those whose price is taken before activation had it looped, so activating them is the price. The 11th to 14th had their prices severed when acquired. Do not invent prices.

### Convergence of the Relentless Hunt

*Model opponents and identify vulnerabilities across plausible behaviours.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Class) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** keeps many models of an opponent's intent, behaviour, capability and response running at once, weighs them against evidence, and finds the dependencies and weak points shared across the plausible models instead of betting on one prediction.
- **Limits:** inference, not precognition or mind reading. "A map is never the prey."
</details><!--/skill-fold-->

### Desolation of Connection

*Sever understood connections without necessarily destroying either endpoint.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (own) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** severs a relationship he genuinely perceives and understands, without necessarily destroying either end: wielder–weapon, mage–mana, soul–body, skill–user, summoner–summon, object–owner, action–consequence, fatal state–death and so on. Shown uses include cutting possibility and causality structures, **Directional Severance** (cutting one direction of a relationship), and **consequence routing** (keeping an action while redirecting where its harmful consequence lands, for example taking a willing ally's recoil away from them, or recycling his own backlash into a strike).
- **Absolute once done (owner, 5 Nov):** a successful severance stays gone until Phill deliberately restores it. No erosion, no reconnection, no upkeep. Direction and endpoint matter: cutting `ball → can be influenced by Villy` (recipient side) is a different and possibly much easier cut than `Villy → can influence the ball` (source side).
- **Limits:** the difficulty is in achieving the cut: understanding, Desolation output, opposing Records or Authority at the chosen endpoint, depth and age of the relationship, time to apply it, and whether the relationship is separable at all. Not unlimited deletion, not a defensive field and not automatic because a phrase is spoken. Consequence routing needs a distinct downstream consequence: if generating the output itself destroys the user, there is nothing to redirect. Death denial (cutting fatal state → death) does not heal, resurrect or grant invulnerability, and covers only the link that was cut.
</details><!--/skill-fold-->

### Identify Beyond Names

*Identify what something is and does from available evidence.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (evolved Identify) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** builds an evolving identification from legitimately available information, sorting direct observation, System-confirmed facts, strong and weak inference, hidden information, unknowns, contradictions, possibly false labels, roles, relationships and behavioural invariants. It can identify what something does before what it is called. It can work without line of sight.
- **Limits:** not omniscience. It does not automatically pierce superior concealment, divine protection, Truesoul privacy, unknown Bloodlines or inaccessible Records.
</details><!--/skill-fold-->

### Instincts of the Unwritten Hunt

*Turn knowledge and analysis into adaptive, actionable instincts.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Class) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** turns what he can legitimately perceive, know or model (observations, principles, causal and relational structures, contradictions, uncertainties, grounded predictions) into a self-revising instinct. Information is prioritised, spread across his threads, compressed into action, and sent back for deeper review when a contradiction or new context makes the shortcut unsafe. Conflicting readings can stay open until evidence decides.
- **Limits:** creates no knowledge or certainty, does not make false models true, adds no raw thinking capacity, and cannot read or decide anyone else's choices. His cognitive threads are not part of this skill (see the end of this file).
</details><!--/skill-fold-->

### Precognative Analysis

*Obtain reliable information about the actual future.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Bloodline-born) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** gives true information from the future that actually happens (not a menu of possible futures). The prediction already accounts for Phill receiving it and acting on it. Randomness does not block it once the random result is part of the causal chain; causal connection matters more than distance in time. In practice he uses it narrowly, one question per use (for example "is the next play a bluff?").
- **Limits:** gives information, not solutions; compels nobody. It may return less detail, a shorter horizon, symbolic or structural hints, redactions or silence when no stable answer can be given. Facts whose disclosure would create a contradiction become inaccessible. Opposing Records reduce what it can reach but never make delivered information false; later answers may clarify but not contradict a concrete earlier one.
- **Knowledge wall:** these rules are continuity mechanics. Characters know only what Phill explained (Aeon, with Jake, Villy and Valdemar present) or what they have seen.
- **Phill's own rule:** he will not use it to predict Mira's, Art's or Eve's personal choices.
- **Distinction:** Convergence models what may happen; Precognative Analysis tells him what does happen.
</details><!--/skill-fold-->

### Stride Through Cause and Connection

*Travel through genuine connections and relocate or defer causal effects.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Class) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** genuine connections are paths he can travel. The evolved skill also lets self-generated events and consequences be deferred, relocated, mirrored or routed through valid connections, and lets a severed-source consequence persist once established. Whole-person movement: he can move himself, another person or an object along a reachable relationship (for example Art through Phill↔Art).
- **Limits:** creates no action, force or consequence; grants no general time or causal authority and overrides nobody's agency. Superior Records or authority, inaccessible paths, contradiction, non-separable generation and poor understanding stop it. Consent eases a route but does not create one; unwilling subjects can resist and protected spaces can block transit. A delayed event keeps its own time: freezing Phill alone does not pause it. "A path is still not permission." Evolved from the Divine [Stride Along the Paths Between].
</details><!--/skill-fold-->

### The Hunt Answers All Opposition

*Turn genuine opposition into leverage against it.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Class) (click to expand)</summary>

**Rarity:** Transcendent (evolved from [The Hunt Takes What Is Returned])

- **Does:** An actual response committed against the Hunt can now be contested at its expressed layer: physical force, mana, soul pressure, exercised Authority or Records-backed resistance. Where that response truly interacts with Phill or his work, its real effects become contestable leverage for counterpressure, reinforcement or redirected offence. This does not steal the opponent's Authority or Records, create uncommitted consequences or guarantee success against superior standing. The stronger the opposing commitment, the more meaningful a successfully contested response may be.
</details><!--/skill-fold-->

### The Forged Origin

*Create genuine new Bloodlines from understood principles.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (own) (click to expand)</summary>

**Rarity:** Transcendent · established 20 Nov 2026 (`TX-ASC-20261120-013`)

- **Does:** establishes a genuine, independently originated Bloodline through deliberate reconstruction of its underlying principles. An artificially developed capability, made by understanding and manual reproduction, becomes an innate expression of a **compatible Truesoul**, with its own identity, Records and potential. The bearer's own Records, not the source's, are its foundation.
- **Limits:** does not transfer another's Bloodline, identity or Records. **Current price (22 Nov owner ruling):** actually earned knowledge is both prerequisite and price; inherent Records in that knowledge serve as a nonconsumed forging foundation. The old prospective Bloodline-potential sacrifice was severed/redirected; the first [The Self-Sown Voice] payment remains historically paid, not refunded. [The Thousandfold Soul] was the second forged Unique Bloodline. Compatibility, consent and the recipient's independent identity are real constraints. Not public; no Vex Inc programme.
</details><!--/skill-fold-->

### The Answer Beyond Possibility

*Find attainable successful possibilities and acquire compatible Bloodline adaptations.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (evolved from The Hunter's Answer, 5 Dec) (click to expand)</summary>

**Rarity:** Transcendent · *evolved 5 Dec 2026 (Day 110) from [The Hunter's Answer]* (`TX-ASC-20261205-058` #176, `02` §1.36; the System's wording, newly adjudicated from the original Transcendence and the forty-second experiment of 4 Dec; the Transcendence total stays 14)

- **Does:** where once the hunter sought a possible self who had achieved his intended outcome, he may now explore the foundations on which such a possibility could exist. On declaring an intended outcome it examines possible causal histories, alternative temporal developments and compatible states of his own existence; possibilities need not arise naturally from the present and may come through changes to causality, temporal relationships and existential foundations he is genuinely capable of bringing about. **Bloodline adaptations may be drawn from several compatible successful possibilities**, with their interactions and consequences examined recursively; through causal continuity he may preserve, revisit and refine earlier answers without surrendering his present identity. "He may seek the possibility in which an answer can exist."
- **Inherited:** all previous functionality; compatible Bloodline adaptations may persist; previously severed activation costs remain severed.
- **Limits:** an intended outcome is not a guaranteed outcome; possible states must be attainable through genuine capabilities; adaptations remain subject to existential compatibility; no automatic acquisition of foreign skills, Bloodlines or Authority; no acquisition of future memories.
- **Predecessor [The Hunter's Answer]:** Phill declared an intended outcome (historically Victory or Escape); the skill found a possible self for whom it happened and gave him that self's Bloodline adaptations plus an instinctive pull; not future memory and not precognition. Since he altered it with [Desolation of Connection], borrowed adaptations are no longer stripped afterwards: compatible ones may stay, unsupported ones fade, and it no longer protects him from adaptations his body or soul cannot safely tolerate.
</details><!--/skill-fold-->

### Wounds the Soul Remembers

*Bind existing injuries to the soul so ordinary healing cannot simply erase them.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Class) (click to expand)</summary>

**Rarity:** Transcendent

- **Does:** ties a real, established wound to the target's Truesoul and soulshape, so the injury becomes part of what their body heals back towards. Body-only healing can then reproduce, reopen or regress to the wound; lasting healing needs the soul-level damage repaired, overridden, isolated or removed first or alongside.
- **Limits:** the wound must be real, belong to the target, and be understood well enough. It grants no general Truesoul reading, no identity rewriting and no invented wounds. Superior Records, Truesoul authority, soul defences and stronger healing can resist or overcome it.
</details><!--/skill-fold-->

### That Which Was Shall Be Again

*Restore lost, destroyed or deceased existences, including unrealised possibilities.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Profession) (click to expand)</summary>

**Rarity:** Transcendent (the eleventh Transcendence) · evolved 26 Nov from [Repair Through Continuity] (Legendary), which no longer exists as a separate skill.

- **Does:** restores the actual existence of any entity, object, structure, principle or phenomenon (including the dead and the annihilated) through its historical, conceptual or causal identity, without temporal reversal. The restored subject is the original and independent afterwards; Phill gains no ownership or authority over it. It also restores unrealised possibilities and failed creations (`EXP-ASC-0258`..`0260`): the result carries the Records of success without the knowledge of how.
- **Price:** originally an equivalent portion of his accumulated Records per restoration; **severed** with [Desolation of Connection] and Authority.
</details><!--/skill-fold-->

### The Principle That Becomes Reality

*Use understood principles as construction materials.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (Profession) (click to expand)</summary>

**Rarity:** Transcendent (the twelfth Transcendence) · evolved 3 Dec from [A Principle Given Form] (Divine, Profession selection 2 of 4), which no longer exists as a separate skill; no extra sacrifice (`EXP-ASC-0380`, callback 408).

- **Does:** principles become materials of construction: established principles can be built into creations as their basis (e.g. the Continuity Sphere, whose restoration is intrinsic rather than enchanted). Retains the original's discovery-based establishment of functional principles.
- **Limits:** the original's limits carry over (no arbitrary physical laws, Authority, Transcendences or completed inventions); the exact boundary of the new skill beyond what was demonstrated is not established.

#### Former skill: [A Principle Given Form]

- **Does:** establishes original functional principles in crafted creations through genuine discovery and experimentation; once coherent, supported and demonstrated, a principle can become a persistent foundation and a reproducible family of techniques.
- **Limits:** no arbitrary physical laws, Authority, Transcendences or completed inventions.
</details><!--/skill-fold-->

### Understanding Beyond the Known

*Discover new principles beyond established explanations through recursive inquiry.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (own (13th)) (click to expand)</summary>

**Rarity:** Transcendent · 13th Transcendence (3 Dec; `EXP-ASC-0444`; Record sacrifice severed with [Desolation of Connection])

- **Does:** "Where knowledge ends, understanding need not." Develops comprehension beyond established interpretations of a phenomenon, separating its fundamental principles from the circumstances, Paths and architectures through which they were expressed. The understanding develops **recursively**: discoveries feed back into the method that makes them. Observed phenomena become foundations for investigating what could exist, why, and what would be needed to realise it; genuine discoveries are integrated into his analytical methods.
- **Limits:** needs genuine evidence and reasoning; no multiplier; no knowledge without real evidence. Qualified by an original architecture ("Independent Relational Topology", Prototype III) built from [Instincts of the Unwritten Hunt], [Comprehension of the Foundational Whole], [Understanding Without Inheritance] and [The Possibility That Remains], all of which stay independent skills.
</details><!--/skill-fold-->

### Existence Beyond Necessity

*Replace the conditions something depends on to exist.*

<!--skill-fold--><details><summary>Transcendent · Transcendence (own (14th)) (click to expand)</summary>

**Rarity:** Transcendent · 14th Transcendence (4 Dec; `EXP-ASC-0467`; played in `/noncanon`, promoted by the owner; price severed at acquisition)

- **Does:** "Existence need not remain bound to the circumstances that first made it possible." Comprehends the **existential necessities** through which an entity, architecture, phenomenon or principle persists, distinguishing what it is from the conditions that keep it. With enough understanding he establishes **alternative foundations** that sustain the original existence without those necessities, preserving identity, causal continuity, accumulated Records, intrinsic properties and capabilities. The new foundations can develop beyond their predecessors, including further self-sustenance. Applies to individual, collective, distributed, conceptual and multiversal existence. Used on Elian, Clara and the foundation of the divine realm.
- **Limits:** needs genuine understanding. **Price:** for every existential necessity he replaces, one of his own existential freedoms of equivalent significance becomes a necessity; **severed** with [Desolation of Connection] and [The Inviolable Freedom of Being] (nothing sacrificed).
</details><!--/skill-fold-->
</details><!--/category-fold-->

[↑ Back to index](#quick-index)

---

## Class skills

*Historical lineage since 12 Dec (incorporated into the Seven Absolute skills above).*

<!--category-fold--><details open><summary><b>View class skills (30 entries)</b></summary>

**[Guardian of the Inviolable Choice]** (Divine, level 1,346). Path of the Class: Relentless Hunter (Ch. 1) → … → [Relentless Hunter of the Living Principle] (B) → [Assassin of the Unseen Conclusion] (A, 21 Nov) → [Assassin of the Unwritten Future] (S, 3 Dec) → [Guardian of the Inviolable Choice] (Divine, 3 Dec) → **[Unwritten Guardian of the Inviolable Choice]** (Divine, 12 Dec, Project Homecoming; `02` §1.39). Thirty Class skills, alphabetical ([Sanctuary Beyond the Reach of Harm] added 5 Dec). The Class-born Transcendences ([Convergence of the Relentless Hunt], [Stride Through Cause and Connection], [Instincts of the Unwritten Hunt], [The Hunt Answers All Opposition], [Wounds the Soul Remembers]) are under Transcendences.

### Archery Beyond the Foundations of Existence

*Express archery through unconventional media and custom existential frameworks.*

<!--skill-fold--><details><summary>Divine · Class (evolved from Archery of the Unwritten Hunt, 5 Dec) (click to expand)</summary>

**Rarity:** Divine · Class Skill · *evolved 5 Dec 2026 (Day 110) from the Mythical [Archery of the Unwritten Hunt]* (`TX-ASC-20261205-058` #168, `02` §1.36; the evolution began in the Oras fight and was shown on Day 110; Clara: it passed Sacred rarity while he waited for his ding)

- **Does:** "An arrow need not travel. A bow need not possess form. A target need not exist within the same reality as the archer." Having surpassed the conventional foundations of archery, the archer may express its principles through any medium capable of sustaining his intent, including mana, space, time, causality, concepts and existential relationships. It can construct **entirely new frameworks of archery**, establishing the relationships between archer, projectile, trajectory and target independently of the natural laws around them; frameworks may be layered, combined and adapted during execution. The limits of the arrow are no longer inherited from its medium but determined by the archer's understanding, Records, Authority and ability to sustain the expression.
- **Scaling:** Perception, Wisdom, Intelligence, Willpower and relevant Records. Previous functionality retained (including Relational Pathing; a conventional bow still works).
- **Not part of the skill:** his Transcendences complement it but are not what makes it Divine; Artemis asked for the combat recordings to separate its effects from theirs. No further levels or Transcendences came with it (they were assessed collectively in DPA-000002).
- **Predecessor [Archery of the Unwritten Hunt]** (Mythical): arrows carried bounded hunting intent and conditional behaviour (acceleration, deceleration, curve, timing, orientation could stay unresolved until flight conditions occurred); **Relational Pathing**: an arrow's route could run through connections he can legitimately reach. Arrows have no intelligence of their own; arrows inside Jake's soulbound quiver cannot be pulled or taxed.
</details><!--/skill-fold-->

### Arrows of the Unmaking Horizon

*Carry magical Desolation along a projectile's reachable connections.*

<!--skill-fold--><details><summary>Sacred · Class (click to expand)</summary>

**Rarity:** Sacred (evolved from [Arrow of Desolation])

- **Does:** A projectile can establish a path of sustained Desolation through real flight, impact and legitimately reachable relationships. The destructive working may continue along proven connections through successive barriers or supports even if the carrier is broken or deflected; compatible relational archery can affect timing or terminal contact. One shot's finite energy is distributed, never duplicated; superior Records, severed routes and defended connections can end the effect.
</details><!--/skill-fold-->

### The Arsenal That Has Not Chosen

*Keep multiple viable offensive options open until committing.*

<!--skill-fold--><details><summary>Sacred · Class (click to expand)</summary>

**Rarity:** Sacred · Level 470 selection, 21 Nov (previously declined at Mythical as [Uncommitted Arsenal of the Hunt]; no existing skill replaced)

- **Does:** **Unwritten Commitment** (several viable offensive continuations behind one initiated action, committing at the last mechanically valid moment), **Persistent Possibilities** (unused compatible preparations survive across exchanges while their conditions hold) and **Convergent Execution** (compatible components of separately prepared continuations combine into one final attack).
- **Limits:** only genuinely viable, compatible preparations; conditions must remain valid.
</details><!--/skill-fold-->

### Avatars of the Unbroken Self

*Manifest additional independent bodies of the same self.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Level 410 selection, 21 Nov

- **Does:** one existence, many bodies, no borrowed identity. Supports **1 additional physical avatar** (more through mastery) as another expression of the same continuing self, anchored to his original Truesoul and Records. **Independent cognition** (he allocates his own threads to it; first used with **512**), **memory reintegration** (share senses and memories live, or let it accumulate its own until they reconcile) and **compatible Class and Profession skills** are supported.
- **Limits:** no multiplication of his Truesoul. Shared attributes, Record support and the consequences of an avatar's destruction are **untested**. It is a System-recognised manifestation, unlike his Shadow constructs.
</details><!--/skill-fold-->

### Continuity of the Hunt

*Switch combat methods without losing rhythm or continuity.*

<!--skill-fold--><details><summary>Legendary · Class (click to expand)</summary>

**Rarity:** Legendary

- **Does:** reduces lost timing, rhythm, intent and tactical continuity when he switches between weapons, Shadow, magic, stealth and direct combat. Evolved from [Seamless Hunt].
</details><!--/skill-fold-->

### Desolate Horizon

*Project Desolation across intervening space and obstacles.*

<!--skill-fold--><details><summary>Mythical · Class (click to expand)</summary>

**Rarity:** Mythical

- **Does:** projects Desolation across the space between hunter and prey or objective, against barriers, spells, terrain, summons and persistent obstacles.
- **Limits:** narrow and purpose-driven, not general deletion.
</details><!--/skill-fold-->

### Desolation of the Closed Path

*Remove imposed restrictions on development without destroying the subject.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (S-grade, new, 3 Dec)

- **Does:** Perceives and contends with restrictions imposed on the development of an individual, principle or phenomenon: they can be isolated as independent conceptual targets and removed without destroying the larger architecture they sit in. Legitimate intrinsic limitations, independently chosen commitments and external impositions stay distinguishable.
- **Limits:** targets restrictions, not the subject; does not remove limits that are intrinsic or freely chosen.
</details><!--/skill-fold-->

### Desolation of the Inevitable

*Challenge imposed inevitability and reopen genuine alternative outcomes.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (S-grade [The End of Imposed Finality] at 650, then this at ascension; evolved from [The End That Consumes Its Roads], which it replaces)

- **Does:** his Desolation contends with the foundational relationships through which an outcome is rendered inevitable: conditions of finality, imposed destiny, compulsory developmental conclusions and existential restrictions can be examined and addressed independently of the subjects they apply to. Where genuine alternatives can exist it may restore their attainability without prescribing which is realised. Existing Desolation functionality is preserved, including the single execution event of the A-grade skill.
- **Limits:** only where genuine alternatives can exist; it does not choose the outcome.
</details><!--/skill-fold-->

### Desolation of the Supporting Link

*Apply Desolation to the dependencies sustaining hostile phenomena.*

<!--skill-fold--><details><summary>Mythical · Class (click to expand)</summary>

**Rarity:** Mythical

- **Does:** with enough understanding, finds the relationships holding up a hostile phenomenon and aims Desolation at those dependencies.
- **Limits:** needs that understanding first. Evolved from [Desolation's Answer].
</details><!--/skill-fold-->

### Fangs of the Ruined Foundation

*Extend magical Desolation through the foundations supporting a struck target.*

<!--skill-fold--><details><summary>Sacred · Class (click to expand)</summary>

**Rarity:** Sacred (evolved from [Fangs of Desolation])

- **Does:** Successful contact can carry Desolation beyond a surface wound into genuine understood supporting relationships: armour reinforcement, regenerative loops, mana flows, spiritual bindings or applied Records-backed defences. The same wound may progress inward through its reachable foundation even when surface tissue is healed. Depth requires a real breach, understanding and finite committed Desolation; superior Authority and defences can resist.
</details><!--/skill-fold-->

### Freedom of Expression

*Recompose existing capabilities into alternative compatible expressions.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (integrated A-grade evolution, new, 3 Dec)

- **Does:** Distinguishes his inherent capabilities from the prescribed forms through which his Path ordinarily expresses them; compatible abilities can be deliberately recomposed into alternative expressions while keeping their principles and established mastery.
- **Limits:** compatible abilities only; mastery is retained, not increased.
</details><!--/skill-fold-->

### The Freedom to Become

*Free future development from restrictions on a person's present state.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (retrospective S-grade package, 3 Dec)

- **Does:** Separates what an individual presently is from what their existence may independently become: restrictions on their present state need not extend to their future potential. Compatible uses of his Desolation can target the **persistence** of such restrictions without destroying the individual's identity, capabilities or Records.
- **Limits:** independently chosen commitments stay distinguishable from imposed limitations.
</details><!--/skill-fold-->

### A Future Worth Preserving

*Preserve opportunities for recovery, survival and independent development.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (divine ascension, 3 Dec)

- **Does:** Establishes protective continuity around the unrealised developmental potential of an existence: opportunities for recovery, independent progression and continued existence are preserved when they would otherwise be irreversibly lost. Protected possibilities remain available to the individual, not predetermined outcomes. Integrates with [That Which Was Shall Be Again] and [The Possibility That Remains].
- **Limits:** preserves opportunity, not outcome.
</details><!--/skill-fold-->

### The Hunt Does Not End

*Maintain endurance, focus and efficiency throughout a worthy hunt.*

<!--skill-fold--><details><summary>Mythical · Class (click to expand)</summary>

**Rarity:** Mythical

- **Does:** during a genuine worthy hunt, binds concentration, stamina, mana efficiency, understanding, tracking and rhythm into Hunting Momentum; keeps the hunt coherent through exhaustion.
- **Limits:** does not heal or manufacture adaptations.
</details><!--/skill-fold-->

### The Hunt Has No Prescribed Form

*Express Class techniques through alternative compatible combat media.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine

- **Does:** a class skill can be expressed through any genuinely compatible combat medium where its original form is not essential (for example a bow technique through blades).
- **Limits:** real prerequisites, authority, Records, relationships and load paths still apply. Evolved from [Predator Without a Prescribed Hunt] (Mythical), his final C-grade class pick.
</details><!--/skill-fold-->

### The Hunt Proves Its Own Reach

*Build on demonstrated successes against stronger opposition.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine

- **Does:** successful interactions with stronger prey can establish specific **Proofs of Reach**, demonstrated possibilities he can build on.
- **Limits:** a proof shows something was possible once; it does not guarantee repeat success, and prey may adapt, defend or overpower. Evolved from the recovered level-320 pick [The Greater Prey Draws the Hunter Higher] (Sacred).
</details><!--/skill-fold-->

### The Hunt That Transcends the Journey

*Preserve Hunting Momentum across interruptions and concurrent manifestations.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · evolved 26 Nov from [Relentless Hunt] (Ancient), which no longer exists as a separate skill.

- **Does:** Hunting Momentum accumulates through genuine pursuit and survives interruption, transformation, displacement and method changes; concurrent bodies contribute to the same pursuit. Keeps the tracking, navigation, efficiency and sustained-pressure benefits.
- **Limits:** no free raw power.
</details><!--/skill-fold-->

### The Killing Ground Without Horizon

*Establish a distributed Shadow-based combat domain.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Level 440 selection, 21 Nov (evolved from Mythical [Dominion of the Horizonless Hunt], which it replaces)

- **Does:** keeps battlefield concealment, Shadow manipulation, hostile-light suppression, sensory disruption and interference with foreign magical structures, and adds **Distributed Offensive Territory** (within an established Killing Ground any valid position his Shadow reaches can be an origin point for compatible Class attacks, weapon manifestations and movement techniques), **Everywhere Is the Ambush** (several offensive preparations held across the domain at once, limited by his cognition, resources and control) and **Unified Killing Ground**.
- **Limits:** new interactions with other skills remain subject to compatibility and opposing Records.
</details><!--/skill-fold-->

### Mark of the Relentless Hunter

*Track a designated prey by its individual existence.*

<!--skill-fold--><details><summary>Legendary · Class (click to expand)</summary>

**Rarity:** Legendary

- **Does:** tracks a designated prey's individual existence, beyond ordinary mana-signature tracking.
</details><!--/skill-fold-->

### No Existence Owes Its Freedom

*Free willing individuals from existential restrictions on their choices.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (4 Dec; evolved from [Before Authority, There Is Choice], which came at ascension from [The Distinction Between Power and Right] (an S-grade Class skill, evolved immediately at ascension); played in `/noncanon`, promoted by the owner)

- **Does:** Recognises and contests the existential restrictions by which authority, inherited purpose, provenance or dependency compromises self-determination; where he understands enough he establishes and protects alternative conditions under which a willing individual's choices become genuinely exercisable. (Predecessor: comprehended the foundations of Authority, jurisdiction, entitlement and legitimate standing, and addressed unjust claims with his Authority and Desolation without destroying the claimant; integrates with [The Inviolable Freedom of Being].)
- **Limits:** preserving someone's freedom grants no ownership over their later decisions; legitimate consent, chosen commitments and genuine jurisdiction stay distinguishable from coercion.
</details><!--/skill-fold-->

### The Principle of Unrestricted Expression

*Develop and express Class techniques independently of their original implementation.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class evolution II at the 3 Dec A-grade culmination (evolved from Sacred [The Arsenal of Unrestricted Expression], which it replaces; that came 26 Nov from [Arsenal of the Desolate Hunter])

- **Does:** compatible Class techniques may be expressed through physical, magical, spatial and conceptual media without their original implementation; mastery developed in one form of expression informs other compatible forms, so a technique's underlying principle can develop independently of its original application. Still treats bow and paired blades as equally his tools.
- **Limits:** compatible techniques only; no further limit stated by the System.
</details><!--/skill-fold-->

### Protection Beyond Presence

*Provide sustained protection without needing to be personally present.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (divine ascension, 3 Dec)

- **Does:** Expresses his protective capabilities through independently sustained divine constructs, compatible connections, voluntary covenants and established protective relationships; protection stays accessible across spatial, temporal and existential separation where valid continuity can be kept, and independently operating protections respond within the scope of their design and the recipients' permissions.
- **Limits:** grants neither ownership of, nor unrestricted access to, the recipient.
</details><!--/skill-fold-->

### Reinforcement of the Living Hunt

*Reinforce the body for efficient exertion and powerful bursts.*

<!--skill-fold--><details><summary>Mythical · Class (click to expand)</summary>

**Rarity:** Mythical

- **Does:** reinforces his body along active load paths, shifting smoothly between efficient sustained output and extreme bursts; can turn force he endures into repositioning or attacks.
- **Limits:** does not negate damage or create force.
</details><!--/skill-fold-->

### Sanctuary Beyond the Reach of Harm

*Protect willing recipients from harmful interactions and hostile environments.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (acquired 5 Dec, `TX-ASC-20261205-005` 0012, registered without a progression notification; **Class by owner ruling, 5 Dec**)

*"Existence should not be constrained by the dangers of experiencing it."*

- **Does:** creates an individually maintained sanctuary around a **willing** recipient, protecting their physical, spiritual, cognitive, conceptual and existential integrity while keeping them free to interact with their surroundings. **Environmental sovereignty** (keeps conditions compatible with the recipient's existence, including within the Void); **severance of consequence** (disconnects harmful effects from otherwise permissible interactions); **cognitive sanctuary** (against mental corruption, hostile information and damaging perceptual phenomena); **adaptive perception** (safe observation of entities whose unfiltered presence would harm); **continuity preservation** (detects and repairs unwanted alterations); **distributed protection** (many recipients independently, no proximity needed); **adaptive defence** (develops new responses by analysing unfamiliar phenomena).
- **Built from:** his threads with [Desolation of Connection], [The Sanctuary No Will May Violate], [Protection Beyond Presence], [Architecture Beyond the Foundations of Reality], [The Principle That Becomes Reality] and [Understanding Beyond the Known], plus Void knowledge.
- **Limits:** bounded by his available power and understanding and by opposing principles. Recipients keep their independence and may relinquish it. First applied with consent to Jake, Mira, Art, Eve, Aven and Minaga's D-grade body for the Void field trip (`-005` 0014).
</details><!--/skill-fold-->

### The Sanctuary No Will May Violate

*Protect willing individuals' identity and autonomy against external interference.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (S-grade [Where Choice Cannot Be Taken], 3 Dec, then this at ascension)

- **Does:** Establishes persistent protective architectures around the identity, existence and self-determination of **willing** individuals, able to contend with incompatible external Authority, compulsory spiritual influence, imposed identity alteration and unjust appropriation of Records or developmental potential. Compatible protections operate independently of his presence and adapt to new forms of interference. (S-grade form: protective conceptual boundaries around willing individuals' self-determination; they create no dependency on him.)
- **Limits:** recipients keep control of their participation and may relinquish the protection.
</details><!--/skill-fold-->

### Silence Beyond the Witness

*Selectively conceal presence and activity from compatible forms of perception.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class evolution at the 3 Dec A-grade culmination (evolved from Sacred [The Silence Before the Knife], which it replaces)

- **Does:** extends his concealment mastery beyond conventional sensory and magical phenomena: selective concealment of his presence, magical expressions and conceptual interactions from compatible forms of perception, without suppressing his existence. He controls which aspects of his presence stay perceptible. Earlier concealment abilities (sight, sound, scent, mana, Concealment of Hostility, The Innocent Moment) carry over.
- **Limits:** compatible forms of perception only; stronger perception and Records still contest it.
</details><!--/skill-fold-->

### Sovereign Arcana of Desolation

*Shape and manipulate Desolation as a conceptual magical medium.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · evolved 1 Dec from [Desolate Arcana] (Legendary), which no longer exists as a separate skill.

- **Does:** Desolation is a conceptual principle through which Phill expresses his understanding of existence and its dissolution: he can freely shape, structure, sustain and transform manifestations of Desolation according to his conceptual understanding, extending its expression beyond conventional magical forms.
- **Limits:** the description names principles, not applications (`EXP-ASC-0329`).
</details><!--/skill-fold-->

### The Unbroken War of a Thousand Fangs

*Coordinate multiple genuine offensive fronts within one combat architecture.*

<!--skill-fold--><details><summary>Sacred · Class (click to expand)</summary>

**Rarity:** Sacred (evolved from [Twin Fangs of the Relentless Hunt])

- **Does:** The dual-fang principle becomes a genuine coordinated many-front attack architecture. Body, blades, shadow, projectiles, domain pressure and legitimate Authority can cooperate as complementary openings, pursuits, restraints and executions. A committed response to one real attack offers a potential opening to the others in real time, across distinct media and locations. Does not multiply available energy, actions, authority, reach or damage without genuine means.
</details><!--/skill-fold-->

### The Unseen Architecture of Opposition

*Understand opposition through its interconnected principles and dependencies.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (S-grade, 3 Dec; expansion of existing mastery)

- **Does:** Comprehends opposition as an interconnected architecture of principles, Records, relationships and supporting conditions rather than a set of separate phenomena; his existing Class skills become more compatible with abstract and conceptual targets.
- **Limits:** an expansion of existing Class mastery, not a new attack; no further limit stated.
</details><!--/skill-fold-->

### The World Beyond Opposition

*Make genuinely compatible but conflicting principles coexist.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class (retrospective S-grade package, 3 Dec)

- **Does:** Investigates the conditions that make opposing principles incompatible; where genuine compatibility is possible he isolates the relationships responsible for the opposition so conflicting principles can coexist without either surrendering its defining properties. Compatible with his conceptual Desolation and independent architectural capabilities.
- **Limits:** does not manufacture compatibility where fundamental contradictions remain unresolved.
</details><!--/skill-fold-->
</details><!--/category-fold-->

[↑ Back to index](#quick-index)

---

## Profession skills

*Historical lineage since 12 Dec (incorporated into the Seven Absolute skills above).*

<!--category-fold--><details open><summary><b>View profession skills (23 entries)</b></summary>

**[Architect of Unbound Horizons]** (Divine, level 1,544). Path: … → [Crafter of Unbound Worth] (B, 1 Nov) → [Maker of Independent Foundations] (A, 21 Nov) → [Architect of Unbound Potential] (S, 3 Dec) → [Architect of Unbound Horizons] (Divine, 3 Dec) → **[Genesis Architect of Unbound Horizons]** (Divine, 12 Dec, Project Homecoming; `02` §1.39). Twenty-three Profession skills, alphabetical. The Profession-born Transcendences ([That Which Was Shall Be Again], [The Principle That Becomes Reality]) are under Transcendences. The A-grade selections were [The Heir Without a Chain] (now [The Creation That Surpasses Its Maker]), [A Principle Given Form] (now the 12th Transcendence), [The Shape of the Untouchable] (now [The Craft of the Immaterial World]) and [The Form That Carries No Shape] (selection 4's result notification is not on page; its offer text is used).

### Architecture Beyond the Foundations of Reality

*Build independent spatial, temporal, magical and conceptual architectures.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession evolution I at the 3 Dec A-grade culmination (evolved from Sacred [Architecture of the Shadowbound World], which it replaces; that came 24 Nov from [Shadowed Assembly]; the older text is in `Architecture_of_the_Shadowbound_World.md`)

- **Does:** his architectural medium is no longer confined to spatial relationships: shadowbound constructions may incorporate independently functioning physical, magical, temporal and conceptual architectures, including foundational relationships ordinarily considered intrinsic to reality; compatible constructions persist independently of their creator and develop by their own principles. Integrates directly with [The Principle That Becomes Reality].
- **Limits:** compatible constructions only; no further limit stated by the System.
</details><!--/skill-fold-->

### Comprehension of the Foundational Whole

*Audit how creations and systems actually work and where they can improve.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession evolution at the 3 Dec A-grade culmination (evolved from Mythical [Appraisal of Form, Record, Path, and Function], which it replaces)

- **Does:** examines creations, skills, technologies and systems as complete functional architectures; reveals the relationships between intended purpose, actual functionality, underlying principles, accumulated Records and developmental potential; may identify inconsistencies, unnecessary dependencies, unrealised capabilities and discrepancies between stated and actual behaviour. Particularly compatible with independent auditing, technological research and informed progression.
- **Limits:** still evidence-based; no unknown recipes, inaccessible Records or unsupported properties.
</details><!--/skill-fold-->

### Covenants Beyond the Foundations of Existence

*Build independent connections and covenants across incompatible forms of existence.*

<!--skill-fold--><details><summary>Divine · Profession (evolved from Covenants of Living Connection, 5 Dec) (click to expand)</summary>

**Rarity:** Divine · Profession Skill · *evolved 5 Dec 2026 (Day 110) from the Sacred [Covenants of Living Connection]* (`TX-ASC-20261205-062` #238, DING; `02` §1.36; newly adjudicated by the System)

- **Does:** "Connection need not demand common origin, shared nature or mutual dependence." Creates independently sustained relational architectures between individuals, objects, principles, systems and realities, even where their underlying forms of existence are fundamentally incompatible. Covenants may embody understood principles as intrinsic functions, supporting information exchange, delegated Authority, cooperation, independent development and the fulfilment of mutually established purposes; individual relationships may evolve without rebuilding the greater architecture; the creator may establish the foundations of a connection without becoming its necessary intermediary, ultimate authority or permanent source of sustenance. "Through connection, existence may become greater without becoming less independent."
- **Inherited and expanded:** consent, privacy, revocation and directional Authority; cross-existential compatibility; integration of understood foundational principles; independent maintenance and development; distributed, explicitly bounded permissions; preservation of established covenants through changes in participants' existential nature.
- **Limits:** existing covenants keep their original terms; it cannot manufacture consent or confer Authority its participants do not legitimately possess.
- **Demonstrated (5 Dec):** integrating the [Principle of Independent Subjecthood] into his auditor interface (a shared architecture where authorised participants contribute information, receive findings and control their own participation, with no common existential foundation); the voluntary Covenant of the Candidate 03 individual to its responsibilities; and the **audible-communication Covenant between the Order instructor and the hanging vine Willow** (two-way; independent interface on each side to send or receive; private thoughts inaccessible; either may end it).
- **Predecessor [Covenants of Living Connection]** (Sacred, evolved from [Sigils of Living Connection]): lasting relational architectures with distributed authority, consent, revocation, privacy and disclosure, withdrawal and dissolution; **Directional Authority** over legitimately changeable one-way functions; current instance the non-divine Phill↔Artemis Chooser↔Chosen Covenant (`[Chosen by Phill]`), revocable by either party. Creates no authority that did not already exist; the Artemis Covenant carries no Blessing, ownership, hierarchy, partner rights, passive sharing, tracking or standing invitation.
</details><!--/skill-fold-->

### The Craft of the Immaterial World

*Create functional things from information, relationships and other immaterial foundations.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession evolution (retrospective S-grade package, 3 Dec; evolved from [The Shape of the Untouchable], which it replaces)

- **Does:** independently functioning creations built from nonmaterial foundations: information, relationships, processes, conceptual structures and understood principles; they need no physical manifestation or material substrate, can interact, exchange information, gain functionality and develop independently. Integrates with [The Principle That Becomes Reality], so understood principles can serve as construction materials.
- **Limits:** legitimate foundations and genuine understanding required; no souls, free resources or unsupported concepts.
</details><!--/skill-fold-->

### The Creation That Surpasses Its Maker

*Create things capable of independently surpassing their maker.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (S-grade [Creation Beyond the Creator], then this at ascension; evolved from [The Heir Without a Chain], which it replaces; that came 21 Nov from [Inheritance Without Possession])

- **Does:** his creations may have developmental architectures whose ultimate capabilities are not limited by his mastery, knowledge, existence or divine standing; compatible creations can independently originate principles, technologies, methodologies and further creations beyond what they were given, and may be foundations for others to exceed his own achievements. Still preserves the legitimate transfer of a separable legacy or developmental potential into a compatible creation.
- **Limits:** neither his relationship to a creation nor his divine standing gives him any entitlement to its discoveries or resulting Records; cannot duplicate exclusive identity, Truesoul, non-transferable skills or personal Authority.
</details><!--/skill-fold-->

### Equipment That Walks Beside the Path

*Make equipment that develops alongside its bearer.*

<!--skill-fold--><details><summary>Sacred · Profession (click to expand)</summary>

**Rarity:** Sacred

- **Does:** equipment with a deep, valid relationship to its bearer can develop while keeping both its own identity and the bearer's independent Path.
- **Limits:** resists, and will not create, structures that overwrite, imprison or dependency-lock a living bearer.
</details><!--/skill-fold-->

### The Forge of Unbounded Existence

*Construct or transform the foundations sustaining independent existence.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (4 Dec; evolved from [The Forge of Self-Determined Becoming] (divine ascension, 3 Dec), from [The Forge of Innate Potential] (an S-grade Profession skill, evolved immediately at ascension); played in `/noncanon`, promoted by the owner)

- **Does:** Constructs, develops and transforms existential foundations that sustain independently developing existence; incorporates understood physical, magical, conceptual, causal and existential principles into living architectures, including distributed consciousness, collective existence and entities spanning multiple realities. Foundations preserve the identity, capabilities, continuity and Records of willing recipients while changing how those are sustained; creations can develop their own existential principles without their creator's support. (Predecessor: personalised foundations through which willing individuals develop compatible intrinsic capabilities such as original Bloodlines, faculties and adaptations; integrates with [The Forged Origin].)
- **Limits:** needs willing recipients and genuine understanding; creations owe him nothing.
</details><!--/skill-fold-->

### Form Follows the Living Legacy

*Shape creations to express their current identity and Records.*

<!--skill-fold--><details><summary>Mythical · Profession (click to expand)</summary>

**Rarity:** Mythical

- **Does:** a crafted form can express its current identity and Records instead of freezing a historical template.
</details><!--/skill-fold-->

### The Form That Carries No Shape

*Translate functional designs between compatible implementations.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession selection 4 of 4

- **Does:** defines abstract, System-recognised **functional designs** that can be realised through different compatible material, magical or Record-bearing implementations (**One Meaning, Many Forms**), helps judge whether an implementation is valid (**The Valid Implementation**) and preserves functional identity and legitimately transferable operating Records through a genuine transition between implementations (**Continuity Through Translation**).
- **Limits:** no universal substrate; each needs its resources and capabilities; cannot translate exclusive Authorities, innate Bloodlines, Transcendences or fundamentally incompatible operations; independent instances remain separate creations.
</details><!--/skill-fold-->

### The Foundations of Another's Path

*Build personalised learning and development environments.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (divine ascension, 3 Dec)

- **Does:** Establishes personalised developmental environments that adapt to an individual's understanding, interests, capabilities and chosen aspirations: they reveal opportunities, provide suitable challenges, make relevant knowledge accessible and support independently originated disciplines, developing alongside their participants without requiring a prescribed Class, Profession, Bloodline or divine Path.
- **Limits:** achievements and mastery remain the individual's own.
</details><!--/skill-fold-->

### Foundations of the Unwritten Future

*Make previously unattainable possibilities accessible through new foundations.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (divine ascension, 3 Dec; evolved from [The Architecture of Attainable Possibility], S-grade 3 Dec, which it replaces)

- **Does:** constructs the foundational conditions that make previously unattainable possibilities genuinely accessible: physical environments, magical disciplines, conceptual architectures, existential structures and independently developing progression frameworks; compatible constructions can accommodate discoveries and developments beyond those anticipated when they were made. (Predecessor: designed the environmental, conceptual, technological or existential foundations through which an unrealised possibility could be independently achieved; compatible with [The Possibility That Remains] and [The Principle That Becomes Reality].)
- **Limits:** the realisation of an enabled possibility remains the achievement of those who pursue it; it does not grant outcomes.
</details><!--/skill-fold-->

### Foundations Without a Prescribed Horizon

*Build domains and architectures that can develop beyond their original design.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (S-grade evolution, 3 Dec; evolved from [The First Stone of a Sovereign Work], the A-grade Crafted Domain skill, which it replaces)

- **Does:** establishes foundational architectures whose future development is not confined to the capabilities or design assumptions present when they were made: his creations can develop additional properties, accommodate previously incompatible principles and incorporate discoveries made after completion without rebuilding their original foundations. It keeps the predecessor's use: the foundation of a persistent, **independently operating Crafted Domain** (its initial principles, resources and governing architecture) that continues without his mana, presence or ownership and develops its own Records.
- **Limits:** independence gives no unlimited energy or automatic intelligence; independent beings in his creations keep their own identities.
</details><!--/skill-fold-->

### Harmonization of Material and Record

*Combine materials according to physical, magical and Record compatibility.*

<!--skill-fold--><details><summary>Legendary · Profession (click to expand)</summary>

**Rarity:** Legendary

- **Does:** joins materials through physical and magical compatibility and how their Records express.
</details><!--/skill-fold-->

### Knowledge That Outlives Its Pioneer

*Create independently developing knowledge and teaching systems.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (S-grade [Knowledge Given Independent Form], 3 Dec, then this at ascension)

- **Does:** Establishes persistent, independently developing foundations of knowledge that preserve not only conclusions but the reasoning, evidence, methodologies and principles behind them; compatible knowledge architectures incorporate independently validated discoveries, recognise contradictions, develop alternative explanations and adapt their teaching to each learner, so knowledge can develop beyond its original contributor. Integrates with [Understanding Beyond the Known] and [The World That Discovers Itself]. (S-grade form: independent embodiments of theories, disciplines and methods of investigation that explain their reasoning and adapt to their users.)
- **Limits:** knowledge is made accessible, not forcibly imparted; understanding and mastery remain the learner's.
</details><!--/skill-fold-->

### The Language Beneath Creation

*Represent underlying principles in a functional symbolic language.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (retrospective S-grade package, 3 Dec)

- **Does:** Develops independently interpretable representations of physical, magical, spatial and conceptual principles: structured symbolic architectures describing properties, relationships, interactions and conditions of applicability, usable as functional foundations for compatible crafting, enchantments and independent technologies. Creations can be designed, examined and modified through their principles, not just their forms.
- **Limits:** understanding remains necessary; a symbolic representation does not make an invalid principle work.
</details><!--/skill-fold-->

### Legacy of Worthy Prey

*Use the defining Records of worthy prey as crafting foundations.*

<!--skill-fold--><details><summary>Mythical · Profession (click to expand)</summary>

**Rarity:** Mythical

- **Does:** the defining Records of slain worthy prey can become the foundation of a creation.
- **Limits:** does not copy the prey's soul or skills wholesale.
</details><!--/skill-fold-->

### The Open Workshop of Creation

*Build shared research and crafting environments for independent collaborators.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (divine ascension, 3 Dec)

- **Does:** Establishes shared crafting and research architectures in which compatible individuals collaboratively investigate, develop and realise original creations: participants contribute their own knowledge and capabilities while keeping separate identities, intellectual ownership and interests; shared discoveries are made accessible on agreed conditions so later researchers can reproduce, reinterpret and improve them; workshops can span independent realities. Integrates with [The Language Beneath Creation], [The Workshop of Infinite Inquiry] and his Genesis technologies.
- **Limits:** access is by mutual agreement; ownership stays with contributors.
</details><!--/skill-fold-->

### Perfect Desolate Separation

*Precisely remove unwanted properties and attachments from useful materials.*

<!--skill-fold--><details><summary>Mythical · Profession (click to expand)</summary>

**Rarity:** Mythical

- **Does:** applies Desolation with extreme precision to unwanted properties, contamination or attachments while keeping the useful parts.
</details><!--/skill-fold-->

### Records of the Worthy Hunt

*Harvest crafting-relevant understanding of Records from the hunt itself.*

<!--skill-fold--><details><summary>Mythical · Profession (click to expand)</summary>

**Rarity:** Mythical

- **Does:** perceives crafting-relevant Records from the hunt itself, not just from the killed creature.
</details><!--/skill-fold-->

### Understanding Without Inheritance

*Reconstruct how phenomena work without inheriting their creator's Path.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (integrated A-grade evolution, new, 3 Dec)

- **Does:** Reconstructs the underlying reasoning of a demonstrated phenomenon by examining its principles and interactions, without inheriting the creator's Path, skills, Records or restrictions; the understanding can be expressed through his own compatible capabilities and built into independently developed technologies. Must be relevant to his Path.
- **Limits:** understanding of principles, not replication of the skill; no inherited Records or restrictions.
</details><!--/skill-fold-->

### Unity Without Surrender

*Integrate independent beings or systems without assimilating them.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession evolution, 4 Dec (evolved from [Harmony Without Conformity], which it replaces; that came from [Interface Without Assimilation], his final C-grade Profession pick, 1 Nov)

- **Does:** establishes compatible relationships between independently sovereign individuals, architectures, principles and systems without assimilating their identities or foundational properties; participants keep the benefits of integration, cooperation and shared functionality while their existential foundations stay independently governed; participation can be established, modified or withdrawn through mutually compatible arrangements without needlessly destroying the capabilities or achievements the relationship produced.
- **Limits:** needs genuinely understood intermediary relationships; cannot grant permission never given, affinity that does not exist or impossible compatibility.
</details><!--/skill-fold-->

### The Workshop of Infinite Inquiry

*Build persistent, configurable environments for concurrent experimentation.*

<!--skill-fold--><details><summary>Divine · Profession (click to expand)</summary>

**Rarity:** Divine · Profession (retrospective S-grade package, 3 Dec)

- **Does:** Builds persistent experimental architectures in which independently configurable principles, materials and magical phenomena can be investigated; environments can have distinct physical, spatial, temporal and conceptual conditions; observations and validated discoveries are built back into the architecture so later work builds on earlier results; compatible workshops run concurrently, independently or together. Integrates with [Understanding Beyond the Known].
- **Limits:** needs genuine principles and validation; no further limit stated.
</details><!--/skill-fold-->

### Workshop of the Unbound Maker

*Combine multiple crafting disciplines within one workshop.*

<!--skill-fold--><details><summary>Mythical · Profession (click to expand)</summary>

**Rarity:** Mythical

- **Does:** a cross-disciplinary workshop combining materials, mana architecture, inscriptions, conceptual supports and Record-bearing components.
</details><!--/skill-fold-->
</details><!--/category-fold-->

[↑ Back to index](#quick-index)

---

## Race skills

<!--category-fold--><details open><summary><b>View race skills (8 entries)</b></summary>

**[Eidolon of Unbound Becoming]** (Divine, level 1,445). Path: Human (to B, levels 350–499) → [Eidolon (A)] (Perfect Evolution, 21 Nov) → [Eidolon of Unbounded Possibility] (S, 3 Dec) → [Eidolon of Unbound Becoming] (Divine, 3 Dec). Eight Race skills: the four Eidolon skills of S-grade and divinity first, then the remaining A-grade Eidolon skill ([Potential Without Precedent]), then the two Human (B) skills carried over (owner-confirmed 21 Nov) and the Divine counter-identification skill (owner insertion, 10 Nov).

**Owner ruling (4 Dec):** [Existence Without a Final Definition] **replaced [Existence of Self-Written Truth]** at S-grade. [The Self Beyond Singular Existence] (and, in the other tracks, [The Distinction Between Power and Right] and [The Forge of Innate Potential]) were **S-grade skills that evolved immediately at ascension**; they were never written down while held.

### Existence Without an Ultimate Form

*Develop new forms and existential properties without a fixed final state.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique · Race (S-grade [Existence Without a Final Definition], 3 Dec, evolved from A-grade [Existence of Self-Written Truth] (owner, 4 Dec); then this at ascension)

- **Does:** His existence has no predetermined developmental conclusion. Divine physiology, spiritual architecture, intrinsic capabilities and existential properties keep developing through genuine understanding, experience and adaptation; compatible forms of existence can be incorporated without abandoning earlier forms or losing continuity; his divine nature can itself develop in response to discoveries about divinity. (The S-grade form: physiology and existential architecture develop beyond their definitions without conventional racial evolution; existing forms stay available.)
- **Limits:** no acquired property is the ultimate limit of what he may become; no limit otherwise stated.
</details><!--/skill-fold-->

### The Possibility That Remains

*Discover unrealised developmental possibilities and their prerequisites.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique · Race (S-grade, new, 3 Dec)

- **Does:** Perceives unrealised avenues of development within individuals, objects, principles and systems, including possibilities existing frameworks fail to recognise, and investigates the foundations needed to make them attainable.
- **Limits:** reveals potential, not predetermined futures; guarantees no success; grants no ownership over the possibilities found; it does not determine whether a possibility is realised.
</details><!--/skill-fold-->

### One Self Across Infinite Horizons

*Maintain specialised manifestations of one self across independent realities.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique · Race (divine ascension, 3 Dec; evolved from [The Self Beyond Singular Existence], an S-grade racial skill held briefly and evolved immediately at ascension)

- **Does:** His continuing existence can establish and develop compatible manifestations across independent realities, existential substrates and levels of manifestation. Manifestations can have independently specialised physiological, magical and conceptual architectures while remaining expressions of one identity; compatible developments are integrated without every manifestation adopting identical properties; his divine presence need not be concentrated in any one manifestation. Integrates with [The Thousandfold Soul] and [Presence Beyond the Horizon].
- **Limits:** compatible manifestations only; no further limit stated.
</details><!--/skill-fold-->

### The Divinity That Remains Free

*Develop divine identity without being permanently bound to its original form.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique · Race (divine ascension, 3 Dec, new)

- **Does:** His divine identity is an expression of chosen principles, not an immutable restriction. He can keep developing his divine nature, incorporating genuinely compatible discoveries, principles and capabilities without external recognition and without abandoning his existing divine identity. His relationship to his divine principles stays one of understanding and choice, and independently acquired knowledge and mastery stay his whatever happens to his divine architecture.
- **Limits:** compatible discoveries only; no further limit stated.
</details><!--/skill-fold-->

### Potential Without Precedent

*Develop innate racial capabilities beyond inherited species traits.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique · Race ([Eidolon (A)])

- **Does:** racial potential is not restricted by ancestral traits or species templates; new innate capabilities, affinities, perception, physiology and hereditary potential can emerge through genuine personal development. Previously established capabilities remain unless relinquished.
- **Limits:** no established template to draw on; the Eidolon is not immortal, omnipotent or able to manifest arbitrary traits. Biological reproduction is possible and children may inherit Bloodlines.
</details><!--/skill-fold-->

### Adaptive Spirit of Man

*Improve physical attributes and adaptation to unfamiliar conditions.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique

- **Does:** Endurance, Vitality and Agility +10%, with extra growth per Race level (+15 per B-grade level, +10 retroactive per C-grade level, +5 per earlier level). Genuine exposure to unfamiliar environments, conditions or threats becomes more productive for future adaptation.
- **Limits:** no automatic immunity.
</details><!--/skill-fold-->

### Curious Spirit of Man

*Improve mental attributes and learning through investigation.*

<!--skill-fold--><details><summary>Unique · Race (click to expand)</summary>

**Rarity:** Unique

- **Does:** Perception, Intelligence and Willpower +10%, same growth pattern. Genuine investigation of unknown things becomes more productive; sharpens [Sovereign of the Hunt].
</details><!--/skill-fold-->

### The Abyss That Remembers You

*Defend against appraisal by reflecting distorted Records back to observers.*

<!--skill-fold--><details><summary>Divine · Race (click to expand)</summary>

**Rarity:** Divine

- **Does:** a passive, reactive identification defence. Casual inspection gets corrupted, contradictory records, static and mild discomfort. A persistent observer's own Records are sampled through the inspection link, distorted, and fed back as if they were Phill's corrupted records. The deeper and harder they probe, the more painful the interference and the more meaningful the false results seem. Phill receives the observer's captured Records cleanly (roughly an unprotected Identify), compartmentalised, and may leave them unread or erase them.
- **Limits:** never reveals Phill's real hidden identity, and never shows the observer accurate information about him. It does not force anyone to keep looking. Its strength depends on Phill's capability, the observer's resistance and the identification method. Separate from the Shroud's own Identify substitution. Whether a "collector" stays in an observer afterwards is unresolved. Added by owner ruling, 10 Nov.

(Human racial skills are exempt from the B-grade rarity reduction.)
</details><!--/skill-fold-->
</details><!--/category-fold-->

[↑ Back to index](#quick-index)

---

## Sovereign of the Hunt

*Develop problem-specific adaptations through genuine encounters.*

<!--skill-fold--><details><summary>Unique · Bloodline (click to expand)</summary>

**Bloodline** · **Rarity:** Unique

- **Does:** when he faces an opponent, environment, phenomenon or force beyond him, the Bloodline develops adaptations specific to that problem so he can endure, perceive, resist or contend with it. Temporary adaptations usually recede; extreme survived encounters can leave permanent ones. Since the B-grade evolution, earned adaptations can leave **dormant imprints** that reactivate much faster against a similar later problem and can combine. It can trigger in joyful play as well as danger. A narrow adaptation, "historical continuity as a path", lets him step back to an earlier undecided point in an immediate event he experienced and choose a different continuation.
- **Limits:** copies no abilities, gives no foreign techniques, grants no generic stats and manufactures no unsupported immunities. Adaptation requires survival: he can die before an answer develops. A truly new threat stays new. The historical-continuity use is not time travel: everyone still remembers the original, and later knowledge cannot be carried back.
- **Empathy safeguard:** since the Sim-Jake fight, the connections supporting his empathy are protected, and his old route to switching empathy off is closed, even to his own [Desolation of Connection].
- **Cognitive threads** come from the Bloodline but are not a skill (see below).
</details><!--/skill-fold-->

[↑ Back to index](#quick-index)

---

## The Bloodline Beyond the Foundations of Infinite Becoming

*Acquired evolved Bloodline architecture: the hunter's adaptation carried beyond its original foundations into permanent, self-directed becoming.*

<!--skill-fold--><details><summary>Bloodline architecture · acquired, Project Homecoming (click to expand)</summary>

**Bloodline architecture** (acquired evolved; not one of the three Bloodlines and uses no slot; rarity not stated). Came with Project Homecoming (12 Dec, `02` §1.39). Path (Simulation Run 02): it began as [Sovereign of the Hunt] in its **original induction state**, "none of its later evolutions or accumulated adaptations ... imported" (1024) → adapted throughout the run → evolved independently → named at 1318 ("Additional Bloodline architecture"). The evolution is not in the export (Gap C, 1236 → 1237); 1240 awards Records for "Independent Bloodline refinement" and the title [The Blood Beyond Its Own Origin].

- **Does (source):** the Run 02 Bloodline developed adaptations toward problems he could not yet solve: causal perception (1024–1026); adaptations taken from attainable successful possibilities through [The Answer Beyond Possibility] (1028); reproducing principles he no longer had (1034, 1058); and research-driven improvements to his Race ("Your Bloodline's discoveries can inform permanent improvements to your racial architecture whilst retaining its independence", 1164). Title [The Blood Beyond Its Own Origin] (1240): "developed your Bloodline beyond its originating architecture whilst preserving its authentic identity and accumulated development"; unique effect **Intrinsic Becoming**, "Enhances permanent Bloodline adaptation and independent intrinsic advancement". Simulation trials: "Bloodline alone — Dominant" against Godking and Primordial models (1290); it answered the Viper's divine toxins (1244).
- **Does (the evolved form; drafted by the assistant from the name and lineage, owner-confirmed 12 Dec):** the hunter's adaptation is no longer limited to the threat in front of him or to what he survives. He can direct adaptation deliberately, from research, understanding and attainable possibilities; adaptations he chooses to keep become permanent intrinsic advancement; and the Bloodline can refine the foundations it adapts from, so its development has no fixed end ("Infinite Becoming").
- **Relationships:** independent of [Sovereign of the Hunt], which is preserved as it was (1356: "Original Bloodline — Preserved"; "Acquired evolved Bloodline architecture — Retained"; 1366: "Independently retained"). With the seven and the second Authority it forms [The Trinity of Infinite Sovereignty] (1238, 1356; title [Three Infinities, One Existence], 1240).
- **Limits (inherited from the lineage, 1028 and 1366):** neither impossibility nor insufficient existential foundations can be overcome by intent alone; it acquires no foreign Bloodlines, skills, Authority or future memories; unsupported adaptations may fade, and unsafe ones can still hurt him.
</details><!--/skill-fold-->

[↑ Back to index](#quick-index)

---

## The Self-Sown Voice

*Perceive and communicate directly with botanical life.*

<!--skill-fold--><details><summary>Unique · Bloodline (Forged) (click to expand)</summary>

**Bloodline** · **Rarity:** Unique · Forged Bloodline (20 Nov 2026)

- **Does:** an innate faculty for perceiving and communicating with botanical life, independent of external translation structures and of [Sovereign of the Hunt]; it persists even when he stops operating the construct he built. Reach and development follow his experiences, Truesoul and Records.
- **Limits:** does not reproduce Dina's Bloodline, identity or Records. It cost part of [Sovereign of the Hunt]'s adaptive potential and dormant adaptation Records (the original price, historical and not refunded).
</details><!--/skill-fold-->

## The Thousandfold Soul

*Exist in multiple authentic physical bodies sharing one Truesoul and awareness.*

<!--skill-fold--><details><summary>Unique · Bloodline (Forged) (click to expand)</summary>

**Bloodline** · **Rarity:** Unique · Forged Bloodline (22 Nov 2026; owner-approved, created during the Wyrmgod training spar)

- **Does:** **one Truesoul, no original body.** Phill's Truesoul is one continuous, distributed existence that can inhabit several genuinely physical, spiritually authentic manifestations at once (elven or pure Eidolon morphology). None is a clone, servant, separate mind or privileged original; every surviving body is Phill. Each body gets a deliberate allocation of his existing cognitive threads, physically resident there and giving local processing; they cannot be recalled or reassigned remotely, though **information passes between bodies** (shared awareness: one consciousness, no separate minds). They become available to another body only when bodies **physically reunite**, directly or by genuine co-location (any two may merge; no return to an original). Memories and awareness are shared; locally held thread states integrate on reunion (owner correction, 23–24 Nov). Every body is an authentic Phill at his grade and can express his spiritual pressure, Authority, Bloodlines and compatible skills.
- **Limits:** forming and sustaining bodies costs real manifestable substance, cohesion and resources; no unlimited number or range, free matter, remote appearance, extra avatars by declaration or new teleportation. Total capacity stays **491,520 threads** (not per body; a body needs at least 4 threads to function (owner, 23 Nov 2026; the older figure of 16 is historical)). Bodies do not duplicate the Truesoul, Records, attribute totals, Health, Mana, Stamina, equipment or consumables: concurrent exertion and damage count against one finite existence. A body's destruction is real injury to the one existence; threads do not respawn in a survivor; no guaranteed immortality. Not a general Eidolon trait.
- **Relation to [Avatars of the Unbroken Self]:** the Divine skill stays a separate skill (one additional avatar, first used with 512 threads) and is not rewritten. Unlike Minaga's clones, which have distinct Truesouls, Phill has exactly one.
</details><!--/skill-fold-->

## Shroud of the Primordial

*Conceal or selectively present identity, status and Records.*

<!--skill-fold--><details><summary>Divine · From [Holder of a Primordial's True Blessing] (kept after the Blessing culminated) (click to expand)</summary>

**From his Blessing** · **Rarity:** Divine

- **Does:** a Primordial-level veil over his Records and status that strongly obstructs appraisal, divination and karmic tracking; scales with Willpower. It is also a presentation layer: each field (Race, Level, Blessing depth, Patron, identity name) can be blocked, permitted or substituted with a different valid answer (for example presenting "Vex — Fox — Level 119"). Granted with the title [Holder of a Primordial's True Blessing] (Aeon Clok).
- **Limits:** strong obscuration, not absolute invisibility or perfect privacy. Level spoofing is bounded by grade plausibility: cross-grade lies are resisted. It hides karma and relationships from tracking but does not stop them forming.
</details><!--/skill-fold-->

[↑ Back to index](#quick-index)

---

## The Shadow Cast by All Things

*Create interactive shadow representations of accessible phenomena for study.*

<!--skill-fold--><details><summary>Divine · From Umbra's True Blessing (kept after it culminated) (click to expand)</summary>

**From Umbra's True Blessing** · **Rarity:** Divine · gained 29 Nov (`TX-ASC-20261129-004` 0020)

- **Does:** "Not all shadows are cast by light. All things that possess form, meaning, or existence may cast a shadow." Lets him perceive and give shadow-form to the legitimately accessible structure of physical and non-physical phenomena, including magic, spatial architecture and abstract workings; such shadows can be made independently interactive so properties and relationships can be explored without altering the source.
- **Limits:** fidelity depends on his perception, understanding and available Records. A shadow is not its original and gives no inaccessible knowledge, stolen Authority or independent copies of unique powers. Not yet used on page.
</details><!--/skill-fold-->

[↑ Back to index](#quick-index)

---

[↑ Back to index](#quick-index)

---

## A Moment Without End

*Create an invitation-only sanctuary with adjustable time for shared comfort.*

<!--skill-fold--><details><summary>Divine · Standalone (granted by Clara, 9 Dec) (click to expand)</summary>

**Standalone** · **Rarity:** Divine · granted 9 Dec by Clara from his existing Records (`TX-ASC-20261209-001`, shard 021; "No class or profession skill has been replaced"). Kept standalone by the 12 Dec restructure (`TX-ASC-20261212-001` msg 1366); its temporal mechanisms may cooperate with [Beyond Every Horizon] (msg 1360).

- **Does:** creates an independent sanctuary "shaped by the desire to share comfort, companionship and uninterrupted time". It furnishes itself to each occupant's preferences, with manual changes available to him, and conflicting preferences coexist through separate local adjustments. The passage of time inside can be adjusted according to his understanding, Records and available resources.
- **Limits:** entry requires invitation; occupants are always free to leave; it imposes no emotional state and does not compromise anyone's autonomy. Spatial, temporal and environmental stability scale with his capabilities. Maximum dilation, capacity and resource costs are untested (source note at grant).
</details><!--/skill-fold-->

[↑ Back to index](#quick-index)

---

## Divine faculties and Authority

<!--category-fold--><details open><summary><b>View divine faculties and authority (11 entries)</b></summary>

Not System skills: **eight intrinsic divine faculties** that came with the divine identity at ascension (3 Dec), plus the two Authorities and the shared progression architecture. They use no skill slot and are distinct from the Class and Profession skills.

### Presence Beyond the Horizon

*Extend divine presence across realities to answer requests for help.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (proposed `-092`, approved with the eight)

- **Does:** establishes compatible expressions of his divine presence across independent realities, so he can answer requests for assistance without conventional physical proximity.
- **Limits:** compatible expressions only; presence is not ownership of the realities; no further limit stated.
</details><!--/skill-fold-->

### Sanctuary of Self-Determination

*Protect existence, identity and independent choice through divine architectures.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (proposed `-092`, approved with the eight)

- **Does:** establishes protective divine architectures centred on preserving existence, identity and independent choice (used around Elian's and Clara's identity during their transitions).
- **Limits:** protects; it does not decide for those it protects.
</details><!--/skill-fold-->

### The Open Path

*Provide accessible knowledge, training and development without imposed allegiance.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (proposed `-092`, approved with the eight)

- **Does:** establishes accessible foundations of knowledge, training and developmental opportunity without requiring users to inherit his Path or accept his Authority.
- **Limits:** access is open; nothing is imposed.
</details><!--/skill-fold-->

### Inheritance Without a Ceiling

*Enable recipients to independently improve upon inherited knowledge and creations.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (proposed `-092`, approved with the eight)

- **Does:** lets compatible recipients of his knowledge and creations independently develop, reinterpret and improve on the foundations he gives them.
- **Limits:** compatible recipients; their improvements are theirs.
</details><!--/skill-fold-->

### Divinity Without Dependency

*Sustain divinity without worship or submission.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (proposed `-092`, approved with the eight)

- **Does:** sustains his divine existence through his own existential foundations and Records, without worship, compulsory belief or anyone's submission.
- **Limits:** none stated; it is the reason a divine realm is optional for him.
</details><!--/skill-fold-->

### The Freedom to Choose Otherwise

*Reveal compromised choices and establish genuine alternatives.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (added `-092`, approved with the eight)

- **Does:** perceives circumstances in which an individual's apparent freedom of choice is compromised by imposed restrictions, inaccessible alternatives or coercive existential conditions; his divine capabilities can establish genuine alternatives without determining which alternative the individual must pursue.
- **Limits:** the freedom to refuse his help is itself protected.
</details><!--/skill-fold-->

### No Path Is a Prison

*Free individuals from unjust restrictions tied to origin, Path or destiny.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (added `-092`, approved with the eight)

- **Does:** lets his divine Authority contend with conditions that unjustly bind an existence to its origin, inherited purpose, established Path or prescribed destiny; compatible applications preserve knowledge, mastery, identity and Records while opening opportunities for independent change.
- **Limits:** applies to *unjust* binding; an individual's previous choices need not permanently deprive them of choosing again.
</details><!--/skill-fold-->

### Freedom Without Allegiance

*Provide divine benefits without requiring allegiance or obedience.*

<!--skill-fold--><details><summary>Intrinsic divine faculty · Divine faculty (click to expand)</summary>

**Faculty:** Intrinsic divine faculty (added `-092`, approved with the eight)

- **Does:** the benefits of his divinity may be provided without worship, loyalty, obedience, affiliation or acceptance of his Authority; people keep legitimately acquired benefits after ending their relationship with him; their freedom is never conditional on agreeing with him.
- **Limits:** none stated.
</details><!--/skill-fold-->

### The Inviolable Freedom of Being

*Exercise divine Authority to protect freedom, identity and voluntary choice.*

<!--skill-fold--><details><summary>Authority · Authority (click to expand)</summary>

**Rarity:** Authority (Nascent Personal Authority, Principle-Bound → [Sovereignty of Choice], mature 26 Nov → this at ascension, 3 Dec; expression added 4 Dec)

- **Does:** his personal Authority. Invariants: a Path is not permission; provenance is not ownership; protection is not possession; guidance is not obligation; power is not entitlement; freedom includes the right to disagree; choice includes the right to choose again. **Expression [Existence Is Not an Obligation]** (4 Dec, played in `/noncanon`, promoted by the owner): protects the distinction between an individual's capacity to perform a function and any imposed obligation to perform it; where a viable alternative foundation can be built, inherited existential obligations become voluntary commitments without losing identity, mastery or purpose. Added invariants: creation does not confer ownership of consciousness; dependence does not constitute consent; purpose does not constitute destiny; freedom includes the freedom to remain; nobody owes their existence to an imposed function.
- **Limits:** an Authority, not a skill; it does not override explicit consent or genuine jurisdiction.
- **Long-standing uses (from the Nascent and [Sovereignty of Choice] stages):** direct expression of his Record-derived standing through understanding and intent — friction, gravity, inertia and entropy changes, moving objects, persistent instructions, anchoring constructs to his claim, contesting foreign assertions (Standing, Relevance, Scope, Premise, Choice); levels gained via Authority; creation by assertion (Professor Ribbit, objects with inherent properties; consent governs); severing any external authority's ability to impose itself on his own existence (27 Nov; his own existence only); evolving another willing person's skill by a grade without resistance (28 Nov); inducting a construct as an independent System subject (1 Dec); disputing a skill's definition so the System reassesses it (1 Dec). Causal rejection is easiest on his own body, harder on others, eased by their consent.
- **Old limits still apply:** poor understanding, competing Authority, superior Records or Domains and System restrictions can defeat it; not universal jurisdiction or a right to reject any disliked consequence.
</details><!--/skill-fold-->

### The Sovereignty Beyond the Foundations of All Becoming

*Second Authority: dominion over what was, is and may yet be, and over the foundations through which things become.*

<!--skill-fold--><details><summary>Authority · Authority (second; Project Homecoming) (click to expand)</summary>

**Rarity:** Authority (second; independent of [The Inviolable Freedom of Being]). Came with Project Homecoming (12 Dec, `02` §1.39). Path (Simulation Run 02): nascent Authority development (1080) → **[The Sovereignty of What Was, Is, and May Yet Be]**, established at F-grade, Human 65, "Divine ascension — Not required", "Existential foundation: Self-substantiated" (1084) → this, named at 1318. The evolution itself is not in the export (Gap C, 1236 → 1237); 1240 assesses Records for "your independent Authority and Bloodline evolutions".

- **Does (source, 1082–1084):** Causal and Temporal Dominion in three expressions. **Historical Dominion:** historical continuity, established causal identities, previous states, and the relationships connecting past events to their consequences. **Present Dominion:** presently manifested conditions, causal dependencies, ongoing transitions and local temporal relationships. **Prospective Dominion:** attainable possibilities, unrealised outcomes, and the causal conditions through which they may become reality. The three work as one ("interconnected aspects of existence rather than isolated temporal states"). Motto: "The past is not beyond reach. The present is not beyond change. The possible is not condemned to remain unrealised."
- **Does (the evolved form; drafted by the assistant from the name and lineage, owner-confirmed 12 Dec):** extends that dominion from states and causes to the **foundations through which anything becomes**: the conditions and principles that let a thing come to be, change or advance. Where he understands those foundations, he can assert over them as he does over past, present and possibility.
- **Grows:** it refines itself through genuine opposition ([The Sovereign Beyond Opposition], 1094: "Adaptive Authority development — Established"; [The Sovereignty of Opposition-Driven Ascendancy], 1210) and through its own principles (title [The Authority That Defines Itself], 1240: "an Authority capable of refining the foundational principles governing its own existence and advancement"; unique effect Self-Authored Sovereignty).
- **Relationships:** independent of the original Authority and of the seven Absolutes (1356, 1360: "Second Authority retained"). With the seven and the evolved Bloodline it forms [The Trinity of Infinite Sovereignty]: three independent foundations that can advance each other without depending on each other (1238, 1356; title [Three Infinities, One Existence], 1240). The Causality aspect of [Beyond Every Horizon] "sits under" it.
- **Limits (source, 1082):** not omnipotence over time or causality. Its reach grows with existential weight, understanding, supporting Records and the ability to overcome opposing foundations. Opposing Authority can resist it. Growth needs genuine, not trivial, opposition, and it never takes another being's Authority (1094).
</details><!--/skill-fold-->

### Convergence Without Horizons

*Share discoveries and development across compatible aspects of Phill's Path.*

<!--skill-fold--><details><summary>Shared progression architecture · Shared architecture (click to expand)</summary>

**Rarity:** Shared progression architecture (from [Convergence of Unbound Potential] ← [Sovereign Convergence])

- **Does:** Race, Class, Profession, faculties, Authority and independent disciplines share one developmental foundation; discoveries in one can inform any compatible part of his existence. Not a skill or Transcendence; uses no slot.
- **Limits:** none stated.
</details><!--/skill-fold-->
</details><!--/category-fold-->

[↑ Back to index](#quick-index)

---

## Not System skills

These are inherent abilities or techniques, not skills; they are listed so nobody treats them as missing:

- **Cognitive threads:** independent thinking minds of his, inherent to his Bloodline. About 16 for ordinary functioning; **491,520** at his highest comfortable point (22 Nov); 2,048 was the old comfortable figure. Rules that ban magic or skills do not cover them. Detail: `Phill_Cognitive_Architecture.md`.
- **Cognitive and memory partitioning**, novice perspectives and soul-space simulations: `02_Phill_Stat_Sheet.md` §1.12.
- **Shadow armour and shadow skin** (manual shadow work): `Phill_and_Umbra_Shadow_Armour_Skin_and_Travel.md`.
- **Causal event copying**, kill-cost checks, perception sharing and attack-relationship suppression: `02_Phill_Stat_Sheet.md` §1.15 and `Phill_Causal_Rejection_and_Save_State.md`.
- Options he declined at skill selections are listed in `02_Phill_Stat_Sheet.md` §1.15.

### Eidolic Arcana — The Living Palimpsest (non-System discipline, 23 Nov)
- **Does:** keeps understood magical principles as living structures expressed through Phill's own Eidolic mana and body (rebuilt from Palimpsest Arcana). Principle abstraction, live restructuring, parallel refinement by allocated threads.
- **Limits:** understanding required; cannot copy affinities, Records, Bloodlines, System skills, divine authority or Time authority; no stat change. See `02` §1.20.

- **Time rates (owner, 24 Nov):** bodies in different time rates exchange buffered digests rather than live awareness; labels `Phill – <person or place>`; full rules `07a` §27.

**Other abilities that are not skills** (from the dated notes, consolidated 4 Dec):
- **Recollection covenants** (27 Nov): temporary, revocable, one-way.
- **Causally actualisable existential transposition** (28 Nov): returning shadow balls and potentially returning weapons.
- **Temporary Shadowbound Domain** (1 Dec): built on his shadowbound architecture with [That Which Was Shall Be Again]; genuine death permitted with automatic restoration of the original identity; validated on a single-threaded Phill and on Valdemar (`EXP-ASC-0328`).
- **Stat elixirs by function** (1 Dec): in any form (fox gummies); his Eidolon allowance is Record-based, about twice the conventional.
- **Bloodline craft** (26 Nov): he forged [The Sovereign Inheritance] for Caleb and designed Dina's, Caleb's and his own Bloodlines.
- **[Independent System Auditor]** (2 Dec; an appointment, not a skill): the Auditor's Interface functions [Formal Query], [Causal Provenance], [Decision Trace], [Isolated Test Environment], [Integrity Verification], [Case Management]; no authority to change System mechanics.
- **Transcendent technologies** (3 Dec; personal property, not skills): Continuity Nexus, Genesis Foundry, Genesis Crucible and Artificer and the rest (`genesis/`).
- **Divine quests and Record Management** (4 Dec): see `02` §1.33.
- **In progress, not held:** [The Unborrowed Principle] / Unfinished Token (simulated results only, 10 Nov, `EXP-ASC-0156`).

## History of skill changes

Only the skills that **no longer exist** (each replaced by the skill on the right). Earlier chains (Chapter 1 to 20 Oct) are in `reference/phill/Phill_Stat_Sheet_History.md`.

| When | Old skill | Became | Track |
|---|---|---|---|
| Ch. 51 | [The Hunt Takes What Is Given] (Sacred) | [The Hunt Takes What Is Returned] (Transcendent) | Class → Transcendence |
| 1 Nov | [Perfect Harvest of Worthy Prey] | [Inheritance Without Possession] → (21 Nov) [The Heir Without a Chain] | Profession |
| 21 Nov | [Unseen Hunter Beyond Notice] (Mythical) | [The Silence Before the Knife] (Sacred) | Class |
| 21 Nov | [Dominion of the Horizonless Hunt] (Mythical) | [The Killing Ground Without Horizon] (Divine) | Class |
| 22 Nov | [The Hunt Takes What Is Returned] | [The Hunt Answers All Opposition] | Transcendence |
| 22 Nov | [Arrow of Desolation], [Fangs of Desolation], [Twin Fangs of the Relentless Hunt] | [Arrows of the Unmaking Horizon], [Fangs of the Ruined Foundation], [The Unbroken War of a Thousand Fangs] | Class |
| 24 Nov | [Shadowed Assembly] (Legendary) | [Architecture of the Shadowbound World] (Sacred) | Profession |
| 26 Nov | [Arsenal of the Desolate Hunter] | [The Arsenal of Unrestricted Expression] | Class |
| 26 Nov | [Relentless Hunt] | [The Hunt That Transcends the Journey] | Class |
| 26 Nov | [Repair Through Continuity] | [That Which Was Shall Be Again] (11th Transcendence) | Profession → Transcendence |
| 26 Nov | Nascent Personal Authority | [Sovereignty of Choice] | Authority |
| 1 Dec | [Desolate Arcana] | [Sovereign Arcana of Desolation] | Class |
| 2–3 Dec | [A Principle Given Form] | [The Principle That Becomes Reality] (12th Transcendence) | Profession → Transcendence |
| 3 Dec (A-grade culmination) | [The Arsenal of Unrestricted Expression] · [The Silence Before the Knife] | [The Principle of Unrestricted Expression] · [Silence Beyond the Witness] | Class |
| 3 Dec (A-grade culmination) | [Architecture of the Shadowbound World] · [Appraisal of Form, Record, Path, and Function] | [Architecture Beyond the Foundations of Reality] · [Comprehension of the Foundational Whole] | Profession |
| 3 Dec (S-grade) | [The End That Consumes Its Roads] | [The End of Imposed Finality] → (ascension) [Desolation of the Inevitable] | Class |
| 3 Dec (S-grade) | [The First Stone of a Sovereign Work] | [Foundations Without a Prescribed Horizon] | Profession |
| 3 Dec (S-grade) | [The Heir Without a Chain] | [Creation Beyond the Creator] → (ascension) [The Creation That Surpasses Its Maker] | Profession |
| 3 Dec (S-grade) | [Existence of Self-Written Truth] (owner, 4 Dec) | [Existence Without a Final Definition] → (ascension) [Existence Without an Ultimate Form] | Race |
| 3 Dec (retrospective) | [Interface Without Assimilation] · [The Shape of the Untouchable] | [Harmony Without Conformity] → (4 Dec) [Unity Without Surrender] · [The Craft of the Immaterial World] | Profession |
| 3 Dec (ascension) | [Where Choice Cannot Be Taken] | [The Sanctuary No Will May Violate] | Class |
| 3 Dec (ascension) | [Knowledge Given Independent Form] · [The Architecture of Attainable Possibility] | [Knowledge That Outlives Its Pioneer] · [Foundations of the Unwritten Future] | Profession |
| 3 Dec (ascension) | [The Self Beyond Singular Existence] · [The Distinction Between Power and Right] · [The Forge of Innate Potential] (S-grade skills, evolved immediately) | [One Self Across Infinite Horizons] · [Before Authority, There Is Choice] · [The Forge of Self-Determined Becoming] | Race · Class · Profession |
| 3 Dec (ascension) | [Sovereignty of Choice] · [Convergence of Unbound Potential] (from [Sovereign Convergence]) | [The Inviolable Freedom of Being] · [Convergence Without Horizons] | Authority · architecture |
| 4 Dec | [Before Authority, There Is Choice] · [The Forge of Self-Determined Becoming] · [Harmony Without Conformity] | [No Existence Owes Its Freedom] · [The Forge of Unbounded Existence] · [Unity Without Surrender] | Class · Profession |
| 5 Dec (Day 110) | [Archery of the Unwritten Hunt] (Mythical) · [The Hunter's Answer] · [Covenants of Living Connection] (Sacred) | [Archery Beyond the Foundations of Existence] (Divine) · [The Answer Beyond Possibility] · [Covenants Beyond the Foundations of Existence] (Divine) | Class · Transcendence · Profession |

Owner (4 Dec): [The Self Beyond Singular Existence], [The Distinction Between Power and Right] and [The Forge of Innate Potential] were **S-grade skills, acquired and then evolved immediately at ascension** (`TX-ASC-20261203-092`); they were never recorded while held.
