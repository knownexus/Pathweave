# Chapter 50 — DNS-Poisoned Archery

**Source segment:** nc_011 (opening through the pre-evolution equipment/combat experiments, before the Transcendent skill evolution)
**In-world time/place:** Nevermore, a café/training patio with the party gathered — continuing directly from the close of the captured Chapter 44 archive
**Characters present:** Phill, Jake, Mira, Blue, Billy, Villy, Aeon Clok, Young Artemis
**One-line summary:** Phill and Jake spend an afternoon turning Phill's relational-manipulation Bloodline into a toolkit for redirecting skill validation, equipment requirements, and even armor's own defensive reactions — culminating in Phill learning to reverse an opponent's counterforce back into their own attack.
**Canon status: canon unless overridden by Phill.**

*State compression: medium. Comedic beats and repeated jokes are condensed; the core technical discoveries and their dialogue are preserved closely.*

---

## The Arrow That Wasn't

The previous test had been brute force — cutting the relationship between an object and its identity deeply enough that an arrow stopped qualifying as an arrow. Attacking the answer. Phill's grin came back as a better idea settled into place: he didn't need to attack the answer. He could attack the question's *route*.

He pointed at the arrow in Jake's hand. "Try the arrow-specific skill again."

Jake squinted. "What are you doing?"

"Something less destructive."

Aeon: "That is not necessarily reassuring."

Rather than touching the arrow's identity, Phill reached for the *relationship* Jake's skill used to check what it was dealing with — a functional query, roughly *candidate object → qualifying functional identity*. Instead of damaging the qualification, he left the arrow perfectly healthy and simply redirected the lookup. The query left the arrow and landed on the bow instead — relationally close, same wielder, same attack system, minimal conceptual leap.

Jake activated the skill. Nothing happened.

"…It failed," Jake said, staring between arrow and bow.

Aeon leaned in immediately, delighted for reasons Jake didn't yet share. "Again." When Jake asked why Aeon sounded happier than Phill, Aeon said simply: "Because I understand why it failed." Phill pointed at himself. "So do I."

He spelled it out: "The skill asked whether this qualified as an arrow. I made it check *that*" — pointing at the bow. Jake stared. "…So it effectively got back—" Phill grinned. "No. That's a bow."

Blue folded over laughing. Villy called it vile. Billy, methodically, confirmed the mechanics: the arrow had remained an arrow throughout, the skill had remained functional, only the qualification relationship had been misrouted. Jake summed it up in one line that stuck for the rest of the day:

"You DNS-poisoned my archery."

Even Aeon actually laughed at that. Artemis asked the obvious follow-up — could the skill tell the result was nonsensical? Phill eased the rerouting without removing it and watched closely with [Identify Beyond Names]. The skill reached for a valid arrow-like carrier, got a bow, and *rejected* the mismatch. Good — that meant he wasn't fooling the skill into believing something false. He was making its validation process inspect the wrong subject entirely. The answer stayed truthful. It was simply irrelevant.

"That somehow feels more offensive," Jake said.

Villy: "Reality is correct. Your paperwork is wrong."

Phill tried a variation — redirecting the arrow-specific check not to the bow, but to a second arrow still sitting in Jake's quiver. This time the skill accepted the query and the *held* arrow gained the augmentation anyway. Because the untouched arrow in the quiver had validly qualified, it had authorized the effect on the one in Jake's hand. Eligibility verification and effect recipient, Phill realized, were related but not identical — at least not under this skill's architecture. Aeon added the necessary qualifier: some skills might bind validation and application so tightly that redirecting one redirected the other, or simply caused collapse. But Jake's skill had a gap.

Phill started laughing before he'd even said anything. "Think about equipment requirements," he told Jake. *Requires a bow. Requires an arrow. Requires line of sight. Requires marked prey. Requires your weapon. Requires hostile target.* Each wasn't merely a fact — it was potentially a relationship used for validation. If he could identify the exact lookup and had enough authority to redirect it, he might not need to destroy the requirement at all. He could just make it inspect the wrong thing.

Mira caught the shape of it immediately. "Which means sometimes the best way around a lock isn't breaking the lock. It's convincing the lock to look at the wrong door."

Aeon supplied the important distinction: Phill wasn't supplying false information. The bow remained a bow, the arrow remained an arrow, the skill remained honest. What he was altering was the relationship between the question and its referent. Phill's mind immediately started generalizing — a tracking skill's *where is my marked target*, a healing skill's *which wound belongs to this person*, a barrier's *is this entity authorized to pass*, a summon's *which entity is my summon*, a curse's *who is my victim*, a buff's *who is my ally* — all of it, potentially, rerouteable.

Jake: "I can see the war crimes forming." "They're not war crimes if they're research." "That is famously untrue."

Artemis pushed further — could Phill make an arrow-specific skill validate against the bow, but redirect a *bow-specific* effect the opposite way? That would test whether the relationship had directional symmetry. Aeon confirmed the value of the test immediately, and over the next several rounds, Phill and Jake mapped out three separate edges in the network: the validation lookup, the effect's recipient, and whether an effect could be split into component relationships at all.

The results kept getting stranger. A bow-bound reinforcement, redirected to check an arrow instead, simply failed — the arrow wasn't a bow, and that was a truthful answer to the wrong referent. Reversed the other way — letting the skill correctly validate the bow, then redirecting the *effect itself* toward the arrow — the reinforcement arrived at the arrow and tried to function anyway, clinging awkwardly for about a second before collapsing, because its internal logic kept expecting bow-like structure: limbs, tension, stored draw force. Recipient routing and functional compatibility, Phill realized, were separate problems entirely. An effect could be delivered to an invalid recipient without becoming valid for that recipient.

Artemis asked whether Phill could redirect only *part* of an effect — since a bow reinforcement wasn't necessarily one indivisible thing, but a bundle of subfunctions: structural toughness, draw efficiency, stability, energy storage, mana flow. Some might have a sensible analogue on an arrow. Others wouldn't. Phill isolated just the structural-toughness relationship and rerouted only that — the arrow stiffened faintly under Jake's fingers while the rest of the bow-effect stayed put on the bow. Blue: "You're component-routing skills now." Jake, increasingly offended by reality: "So if a skill is internally modular enough—" "You don't have to move the whole skill." Aeon: "Only the relevant function."

The recursive version came next — routing a bow-check to an arrow and an arrow-check to a bow simultaneously, watching both fail instantly and cleanly; then routing each check to a *valid spare* of the correct type while leaving the effect targeted at the original objects, watching both pass even though neither object had actually satisfied its own validation. Jake: "…That feels illegal." "Conceptually?" "Spiritually."

Finally, deliberately crossing the effects — bow-skill validating against a spare bow, arrow-skill validating against a spare arrow, then swapping which object received which effect — Phill discovered that not all of an effect's internal components cared equally about their nominal category. The arrow's projectile-motion component failed against a non-projectile bow. Its hunting-intent component didn't care what carried it, and simply lingered.

"Some parts of the arrow skill don't actually care that it's an arrow," Phill said. Aeon: "They merely arrived there through an arrow-specific framework." A skill called an archery skill, requiring an arrow, acting normally through an arrow, might still have individual internal functions that depended on entirely different relationships — projectile motion, intent, target designation, mana carrier, physical impact, weapon ownership. Phill didn't need to attack the whole skill. He could peel it apart by dependency.

His Bloodline pulsed. Jake sighed. "You're going to start asking which parts of skills are only incidentally attached to their named category." "Yep." Mira: "Meaning 'bow skill' may really be six smaller relationships wearing a bow-shaped coat." "That's exactly it."

Artemis pushed one final variant — could the bow satisfy the arrow requirement *without becoming an arrow*, by rerouting the requirement not to a decoy object but to the specific functional property the skill actually needed? If a skill only needed *a physical projectile capable of carrying intent*, maybe *is this an arrow?* was just shorthand for that deeper question. Jake immediately backed away. "No, no. We're not turning my bow into ammunition." Phill reached — not for identity, but for the requirement structure itself — and the real experiment began.

## The Punch and the Breeze

A while later, after more training, a new idea hit: armor. Not necessarily a magical effect, though that should also apply — but conceptually, armor exists to prevent damage, which meant it could ask *is this an attack?* If the subject got quietly changed to *the air*, the armor might reply *no, just the breeze* — rendering it functionally nonexistent for the purpose of protection.

"Hey Jake, let me punch you."

Jake looked at him, then his fist, then back. "…You have asked me to let you shoot me, punch you, kick you, and now let you punch me." "This friendship has gone somewhere." Mira: "It was never somewhere normal." Jake squared up anyway — light punch, no severing "Jake → continued existence." "Wasn't planning to." "The fact you had an answer ready is not comforting."

Phill studied the problem properly first. Physical armor was interesting because it didn't need a spell to function — metal simply existed, and his knuckles would still stop against it regardless of what any decoy relationship believed. The shallow version — *make the armor think my fist is air* — was insufficient, because metal had no opinion. But high-grade equipment carried more than metal: Records, enchantments, adaptive reinforcement, bearer recognition, reactive defensive effects — a conceptual layer saying something like *hostile force approaches bearer → armor interposes/protects/reinforces/distributes/resists*. That layer had referents. And referents could be abused.

Aeon caught up instantly: even complete success wouldn't make the armor intangible — the physical material would remain. But it might make the armor fail to treat the punch as something it should actively protect against.

The first punch landed as a baseline: material took impact, enchantments stirred, force spread, Jake barely moved. On the second, Phill watched more closely. Just before contact, several subtler relationships sharpened: *incoming force → threat to wearer*, *threat → defensive reinforcement*, *impact location → load distribution*, *wearer → protected subject*. He found the interesting one — not *is this an attack?*, which was too semantic, but *is this event something the armor's protective function should respond to?* — and at the moment of contact, he fed the check the air moving beside his arm instead of the incoming fist.

His fist still hit metal. THUNK. But Jake moved — more than baseline. "…Oh." Blue: "It worked?" "Partly," Jake said, rubbing his chest. "The plate was still plate." Aeon: "But the active protective layer assessed the wrong phenomenon." Exactly. The metal blocked; the enchantment didn't meaningfully help.

A cleaner refinement followed — instead of inventing a decoy referent like "air," Phill simply redirected the check toward something true but irrelevant: ambient mana pressure, cloth shifting. This time the armor's reinforcement barely activated at all, and Jake slid half a step.

Even then, one layer remained untouched: the armor's *identity* as armor still supported passive protection — Records mattered, and a legendary chestplate might be absurdly hard simply from centuries spent being *the thing that protects this person*. So Phill targeted not identity but *direction*: not severing armor from wearer, not stripping ownership, just temporarily redirecting the function *armor protects Jake* toward the armor itself — letting its defensive reinforcement protect its own integrity instead of Jake's body.

The third punch landed. The armor flared strongly — and stayed almost entirely inside the plate. Jake actually took a full step backward, staring at his own unharmed chestplate. "…You made my armor protect itself." "Yes." Billy: "That is mechanically coherent." Jake: "It is emotionally offensive." Aeon: "And much cleaner than semantic misclassification."

Artemis offered a sharper distinction: could Phill make the armor still recognize Jake as its wearer, but not as the subject it should protect from *this specific interaction*? Leaving the wearer relationship and ownership untouched, Phill rerouted only the temporary functional relation — *this incoming event → protect Jake from it* — toward the harmless air current, then restored everything immediately after. Jake took another small step back, genuinely impressed despite himself. "That one is nasty." "But precise." Aeon: "That is the important part."

Phill's mind was already listing the family of skills this generalized to — shields, barriers, parries, knockback effects, kinetic dampeners — anything whose protective mechanism was *incoming effect → generate opposition* potentially hid a second question: *where does that opposition go?* Jake saw the look on his face and pre-emptively refused a helmet.

## Weaponizing His Own Armor

A further idea arrived while Jake was still complaining: every action has an equal and opposite reaction. If that reaction could be redirected, force might effectively be doubled — not created from nothing, just refused its normal path of opposition.

Phill punched Jake's chestplate again, this time letting the armor do exactly what it was built to do — resist, and push back. Normally the opposed forces resolved messily through deformation, recoil, structure, arm, stance, ground. Phill caught one specific relationship: *armour resisting Phill → opposing force returned toward Phill*, and flipped it. The plate still resisted the fist exactly as it should — but the force it would have sent back into Phill's arm instead joined the original impact.

THOOM. Jake shot backward, feet briefly leaving the ground. "…What the fuck?" A second, lighter strike proved it wasn't a fluke — the reaction, redirected, made the plate the point where both sides of the interaction agreed on a single recipient: Jake.

Aeon's gaze sharpened. "…You reversed the reaction." He explained it to Jake plainly: Phill hadn't created that force — Jake's own armor generated it in response to being struck — Phill had only changed where it went. Jake stared at his chestplate. "…You made my armor help punch me." Billy: "Also mechanically cleaner than creating an additional force from nothing." Nothing free. Nothing conjured. The reaction had already existed; Phill had simply stopped it from being opposition.

The full version came with the active defense switched back on. This time the enchantment didn't merely resist — it deliberately generated and redirected counterforce to cancel the incoming impact. Phill let the entire sequence play out until the very last relationship — *defensive counterforce → oppose incoming attack* — and rotated its functional direction. Not away. Not cancelled. Into Jake, alongside the punch.

BOOM. Jake launched several metres backward, caught midair by Artemis before he could hit anything, dangling against her for a moment in dead silence before shouting, "MY ARMOUR JUST HIT ME." Mira, covering her face: "You weaponized his defence." Billy: "More precisely, he redirected the defensive response such that it reinforced the incoming force." Jake: "BILLY, I KNOW."

Aeon, no longer amused but deeply interested, wanted another round at lower force. Jake refused flatly, twice.

The implication stayed with everyone in the room: the stronger reactive armor tried to negate a hit, the more force it might commit to opposition — and if that opposition could be directionally rerouted, the armor's own investment in defense became an amplifier for the thing it existed to stop. Mira put the tactical consequence into words: stronger reactive armor might actually punish its wearer more, if the response could be successfully inverted. Aeon qualified it — only if the redirecting party could access and meaningfully touch that response in the first place; a passive material reaction was conceptually simple but distributed messily, while a strong active magical counterforce might be cleaner but far better protected by Records, enchantment, and authority.

Jake deactivated his armor's active response on principle. "You just discovered that my armour can punch me harder than you can." "Technically—" "Do not technically me." The final generalization landed with Phill's grin: shields block, barriers repel, parries redirect, knockback pushes, kinetic dampeners produce opposition — anything whose mechanism was *incoming effect → generate opposition* had a second, hidden question buried in it.

"Counterforce routing," Phill named it. Jake closed his eyes. Blue: "Oh, that is going to become a problem." Aeon, with the faintest smile: "For other people."

## The Sparring Arena

It was at this point that the day's research crossed cleanly into request territory. "Hey Jake... Want to go to a sparring arena?"

Jake stared at the new skill readout that was, at this moment, still gestating — then at his bow, then at Phill's expression. "…You know what? Yeah." He needed to know what happened when somebody actually tried to fight back properly, rather than standing there firing polite test arrows while Phill dissected one relationship at a time.

On the walk over, Jake laid out the terms: real movement, real skills, real adaptation, genuine attempts to win — no lethal intent, nothing that would make the whole party yell at them, no severing anything essential "just because technically you can." Phill's "Fine" carried a suspicious amount of room in it, and Jake noticed.

The whole party came along to watch — Mira, Blue, Billy, Villy, Aeon — with Villy demanding front-row seating and Aeon simply confirming, "Naturally." Nevermore's sparring arenas exist for exactly this kind of research: people too powerful, too curious, or too stupid to experiment safely near restaurants. In Phill's case, all three.

Jake pulled the Hat of the Silly Silly Snake off his head, considered it, and put it back on. "Psychological warfare." From outside, Villy: "It's working."

They stepped onto opposite sides of the sealed arena. The joking didn't disappear from Jake once the barrier closed — it just stopped being the dominant thing. Posture settled. Bow became an extension of his hands. Phill's Bloodline woke — BADUM — and Jake felt it. "There you are."

Phill didn't draw yet. Jake, eyebrow raised: "Confident?" "No." A smile. "Curious." "Worse."

The arena chimed. BEGIN.

## Changes this chapter

- Phill and Jake spend an afternoon of deliberate research turning Phill's relational manipulation into a formal combat toolkit: redirecting skill-validation lookups (arrow ↔ bow ↔ spare arrow), separating validation from effect-recipient, component-routing modular skill functions, and — most significantly — inverting armor's own defensive counterforce back into the attacker's strike ("counterforce routing").
- No stat or inventory changes this chapter. This is pure technique-discovery groundwork feeding directly into the skill evolution and full spar of Chapter 51.
- Thread opened: a formal one-on-one arena spar between Phill and Jake, agreed with explicit ground rules (no lethal intent, no reckless Protean Arrow use, nothing essential severed) — begins at the very end of this chapter and resolves across Chapters 51–52.
- Full party (Mira, Blue, Billy, Villy, Aeon, Young Artemis) present as spectators throughout, setting up their running commentary across the following chapters.

Full text: Chapter_50_DNS-Poisoned_Archery.md — see sections: The Arrow That Wasn't; The Punch and the Breeze; Weaponizing His Own Armor; The Sparring Arena.
