# Pathweave Fight Index

**Purpose:** one entry per on-page fight, so a replay, play-by-play or fight review (`control/00i`) can open the exact source directly, and Phill can find a fight and its ID by hand. This file is a retrieval reference, not canon authority. It is shared across canons.

**What counts:** on-page combat or a combat-like contest against an opponent — duels, spars, training bouts, battles, monster and boss fights, ambushes, arena matches, combat trials, and consenting combat tests of an attack, skill or domain (kind `test`). Recaps, replayed footage, races, pranks with no combat and training with no opponent are not listed; experiments, tests, demonstrations, simulations and proposals without an opponent are in [`EXPERIMENT_INDEX.md`](EXPERIMENT_INDEX.md).

## How to search

- To browse: [`FIGHT_LIST.md`](FIGHT_LIST.md) has one line per fight (ID, name, kind, who, where). CI rebuilds it from this file; never edit it by hand.
- By ID: search for `FIGHT-ASC-0012`; `/replay FIGHT-ASC-0012` replays it (`control/00c`).
- By name, opponent, place or tag: search the headings, `Who:` lines or `Tags:` (e.g. `#jake`, `#arena-7-c`).
- `Start:` and `End:` give the file, the `##` heading (chapters) or the `TX-*` package, shard and message number (transcripts), and the exact opening words of the first and last line. Open only that span.
- Where a fight is told in both a compressed chapter and a raw transcript, both are listed; replay from the transcript.

## ID rules

- Format `FIGHT-<CANON>-NNNN`. `ASC` covers ASCENDANT and the pre-fork shared history; `ROOT` is only for ROOT-only fights after the fork.
- Numbered in story order at creation: chapters 1–98, then ASCENDANT transcript packages in `packages.yaml` order.
- An ID is never renumbered or reused. A new fight takes the next free number, even when it sits earlier in story order.
- A dropped fight keeps its heading, with `Status: retired` and the reason.
- New fights are added during transcript indexing (`control/00h`). The transcripts and captures themselves are never edited for this file.

## Kinds

`duel` · `spar` · `battle` · `monster` · `trial` · `test` · `ambush` · `other`

---

## FIGHT-ASC-0001 — Phill & Mira vs. the Blightroot Devourer
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-002_messages-0097-0192.md msg 0155 — "*Phill: i grin, then vanish into the shadows, stepping out on a tree"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-002_messages-0097-0192.md msg 0176 — "Mira: Now it’s dead."
Chapter: chapters/Chapter_01_the-blightroot-devourer.md § The Fight — "Phill opened with a full combination: **[Desolate Horizon]** to strip away any ground-based defenses"
     to: chapters/Chapter_01_the-blightroot-devourer.md § It's Not Dead Yet — "The pulse in Mira's mark spasmed twice, then stopped."
Kind: monster · Who: Phill, Mira
Location: Section 22D, a D-grade training forest region (clearing and tunnel underground)
Outcome: Phill and Mira cripple the Devourer's core, then Phill kills its fleeing survival-core with a charged [Arrow of Desolation] down a Desolate Horizon tunnel.
Tags: #blightroot-devourer #mira #stride-through-the-desolate-veil #desolation #monster-hunt
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Preceded by Phill probing the nodes with arrows (msgs 0127-0154); Mira declares "You can fight it now" at end of 0154. Stride Between Shadows evolves mid-fight (0166).) Chapter: compressed chapter.

## FIGHT-ASC-0002 — Phill vs. Mira, sparring round one
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0384-0479.md msg 0431 — "*Phill: i decide not to use any damaging abilities, just movement, observation"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0384-0479.md msg 0432 — "Narration: 02:17 — Loss condition met."
Chapter: chapters/Chapter_03_three-sparring-rounds.md § Round One: The Pattern That Was Real — "Mira opened cautious, refusing to commit to movement until Phill's arrows actually left the bow"
     to: chapters/Chapter_03_three-sparring-rounds.md § Round One: The Pattern That Was Real — "From there he refused every bait she offered, occupying the positions she needed"
Kind: spar · Who: Phill, Mira
Location: Phill and Mira's training yard
Outcome: Phill inverts the retreat pattern Mira taught herself to trust, then ends the round with his blade against her ribs.
Tags: #mira #sparring #prediction #journal-panes
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Live parallel journals; comparison follows in 0436.) Chapter: compressed chapter.

## FIGHT-ASC-0003 — Phill vs. Mira, sparring round two
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0384-0479.md msg 0443 — "*Phill: continuing to improve, i add all the new data to my fighting model."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0384-0479.md msg 0462 — "04:35 — Loss condition."
Chapter: chapters/Chapter_03_three-sparring-rounds.md § Round Two: Reducing the Options — "The second round began with Phill visibly tracking not what Mira would do"
     to: chapters/Chapter_03_three-sparring-rounds.md § Round Two: Reducing the Options — "She dropped to one knee as a final, deliberately inefficient option"
Kind: spar · Who: Phill, Mira
Location: Phill and Mira's training yard
Outcome: Phill closes on Mira's engineered firing position with pure timing; she drops to one knee and rises into his sword under her jaw.
Tags: #mira #sparring #prediction #deception
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Includes the fake-stumble and feigned-hurt exchanges.) Chapter: compressed chapter.

## FIGHT-ASC-0004 — Phill vs. Mira, sparring round three
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0384-0479.md msg 0474 — "No elaborate setup. No attempt to poison the opening."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0480-0575.md msg 0482 — "02:47.22 — Sword at throat."
Chapter: chapters/Chapter_03_three-sparring-rounds.md § Round Three: The Ending Chosen First — "This time, when Phill's visible pane began mirroring her private journal entries"
     to: chapters/Chapter_03_three-sparring-rounds.md § Round Three: The Ending Chosen First — "02:47.22 — Sword at throat. No damaging strike."
Kind: spar · Who: Phill, Mira
Location: Phill and Mira's training yard
Outcome: Mira lands the day's first clean hit (upper arm), but Phill baits her into a planted shot and ends it with his sword at her throat at 02:47.22.
Tags: #mira #sparring #get-fucked-phill #stride-through-the-desolate-veil
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Round is opened by "Hunt." at end of 0472; Phill lets her arrow hit him (0477).) Chapter: compressed chapter.

## FIGHT-ASC-0005 — Mira vs. Blue Mira, soul-space hunt
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0480-0575.md msg 0514 — "The world drops out from under me before I can tell you"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0480-0575.md msg 0534 — "The soul-space construct goes still beneath me."
Chapter: chapters/Chapter_04_blue-mira.md § The First Hunt — "Mira landed, deliberately declined to immediately go hunting for Blue Mira's location"
     to: chapters/Chapter_04_blue-mira.md § The Duel — ""Kill," Mira agreed, and drove it home."
Kind: duel · Who: Mira, Blue Mira · Watching: Phill
Location: Phill's soul-space forest (canopy, then a ravine crossing)
Outcome: Mira wins: both badly wounded, she ends tangled with Blue Mira on the ground and drives her knife home under the breastplate.
Tags: #blue-mira #mira #soul-space #perception-of-the-relentless-hunt
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Interleaved with Phill's skill work above the forest (0519-0528, Perception evolution, possibility severance). Speaker label "Blue: Kill." at 0534 is a normalization artifact.) Chapter: compressed chapter.

## FIGHT-ASC-0006 — Phill vs. Mira & Blue Mira, 2v1 hunt
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0480-0575.md msg 0541 — "*Phill: i decide not to use my transendence, but I will definitely be using all"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0480-0575.md msg 0566 — "The black coffin becomes translucent as the soul-space starts treating the damage as terminal."
Chapter: chapters/Chapter_04_blue-mira.md § The 2v1 — "Phill declined to use his Transcendence this round, relying only on his skills"
     to: chapters/Chapter_04_blue-mira.md § The 2v1 — "She held both blades for a moment, testing whether the doorway had any exploitable depth"
Kind: spar · Who: Phill, Mira, Blue Mira
Location: Phill's soul-space forest
Outcome: Phill wins the 2v1: he cuts Blue Mira in half with a narrow Desolate Horizon shot, then seals Mira in a twelve-layer shadow coffin with both swords at her, and she concedes.
Tags: #blue-mira #mira #2v1 #shadow-coffin #soul-space
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. No Transcendence used.) Chapter: compressed chapter.

## FIGHT-ASC-0007 — Mira vs. Phill combat clone, inverted cube
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0703 — "*Phill: i create a clone of myself to spar with Mira and"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0704 — "Then I hook its neck with my bowstring from behind and use"
Chapter: chapters/Chapter_05_the-reward.md § Reality, Restricted Only By Choice — "The actual test came next: Phill inverted all of Mira's senses and actions inside the cube"
     to: chapters/Chapter_05_the-reward.md § Reality, Restricted Only By Choice — "She sparred a combat clone of Phill inside the inverted space"
Kind: spar · Who: Mira, Phill's combat clone · Watching: Phill
Location: Phill's soul-space, inside the inverted training cube
Outcome: Once her intent-to-consequence mapping became automatic, Mira defeated and pinned the clone, which then dissolved.
Tags: #mira #training-cube #inversion #combat-clone
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Chapter 05 compresses this to one sentence. The obstacle course continues without combat after the clone dissolves.) Chapter: compressed chapter; one-sentence bout, owner call.

## FIGHT-ASC-0008 — Mira vs. training construct, causality/probability cube
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0734 — "Then I spawn a straightforward training construct."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0738 — "Then the construct punches her because she got distracted."
Chapter: chapters/Chapter_06_the-training-cube.md § Phill Reveals the Panel — "The causality test used a plain training construct with a wooden practice sword and one changed rule"
     to: chapters/Chapter_06_the-training-cube.md § Phill Reveals the Panel — "Mira adapted again — not by dodging better (perfect execution didn't reduce accidents)"
Kind: trial · Who: Mira, training construct · Watching: Phill, Blue
Location: Phill's soul-space, the training cube (causality and probability settings)
Outcome: No winner is declared: Mira adapts to the causality rule and then to Phill's probability weighting by reducing the improbable disasters available.
Tags: #mira #training-cube #causality #probability #blue
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. DISCREPANCY: chapter 06 (FIGHT-ASC-0008) has MIRA facing the construct with Blue/Phill operating; in the transcript it is Blue inside the cube with Mira on the panel. Transcript is the replay source.) Chapter: compressed chapter.

## FIGHT-ASC-0009 — Blue Mira vs. padded construct, spatial-relationship setting
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0740 — "Then create a padded training construct thirty meters from Blue."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0671-0766.md msg 0740 — "Once she physically establishes contact, I try changing the spatial relationship."
Kind: trial · Who: Blue Mira, padded training construct · Watching: Mira (operating panel), Phill
Location: Training cube in Phill's soul space
Outcome: Blue learns to defend across multiple spatial mappings and finally closes and grips the construct, removing distance as a variable.
Tags: #training-cube #blue-mira #spatial #construct
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Not told as its own fight in chapter 06 (only the causality/probability drill is).

## FIGHT-ASC-0010 — Mira's new armour, live-fire test
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-009_messages-0767-0862.md msg 0787 — "*Phill: I ask, loosing an arrow at her midriff*"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-009_messages-0767-0862.md msg 0798 — "Mira: And this test is over. I’m not deliberately burning a last"
Chapter: chapters/Chapter_07_a-godqueen-at-the-table.md § Testing the Ward — "Phill and Mira ran a live-fire test."
     to: chapters/Chapter_07_a-godqueen-at-the-table.md § Testing the Ward — "Mira was uninjured, with only a small damage mark on the armour where it had struck."
Kind: test · Who: Phill, Mira
Location: Phill's workshop armour-testing range
Outcome: The ward deflects mundane arrows; a Desolation-infused shadow arrow beats it, and the hidden causality sigil leaves Mira uninjured with only a damage mark on the armour.
Tags: #mira #armour #live-fire #causality-sigil #profanity-ward
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0011 — Phill vs. Artemis (C-grade incarnation), forest spar
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-009_messages-0767-0862.md msg 0854 — "She rolls one shoulder, tests the string once, and looks at you."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-009_messages-0767-0862.md msg 0862 — "Your sword stops against Artemis's throat."
Chapter: chapters/Chapter_07_a-godqueen-at-the-table.md § The Spar — "The spar (narrated with speaker tags per Phill's explicit request mid-fight) took place"
     to: chapters/Chapter_07_a-godqueen-at-the-table.md § The Spar — "His blade reached her throat first. She yielded."
Kind: spar · Who: Phill, Artemis (C-grade incarnation) · Watching: Mira, Artemis (true form)
Location: A divinely-summoned forest hunting ground
Outcome: Phill wins narrowly: sword at her throat while her knife was at his femoral artery, and his blade needed no further travel; Artemis yields.
Tags: #artemis #badump #forest-spar #information-denial
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Speaker tags added mid-fight at Phill's request (0857).) Chapter: compressed chapter.

## FIGHT-ASC-0012 — Phill vs. Jake, C-grade duel
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-010_messages-0863-0957.md msg 0880 — "Jake: “But you don’t get to choose which lesson I teach.”"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-010_messages-0863-0957.md msg 0894 — "Jake: He looks at the fang resting against his throat, then at"
Chapter: chapters/Chapter_07_a-godqueen-at-the-table.md § Sizing Each Other Up — "Jake opened the fight using missed/near-miss arrows as environment-shaping"
     to: chapters/Chapter_08_phill-vs-jake.md § The Combined Hunt — "The fight ended with Phill's fang at Jake's throat and Jake's knife pressed too low and too late"
Kind: duel · Who: Phill, Jake · Watching: Mira, Artemis
Location: A randomized forest arena (C-grade parity)
Outcome: Phill wins: his displaced fang emerges at Jake's throat while Jake's knife is too low and too late; Jake concedes, "That's yours."
Tags: #jake #c-grade-duel #ecdysis #bow-breaks #steering
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Fight starts as Jake vanishes after this line.) Chapter: compressed chapter; spans Ch 07 → Ch 08 (Ch 07 covers only the opening exchange).

## FIGHT-ASC-0013 — Phill vs. Villy, the punch-up fight
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-011_messages-0958-1052.md msg 1016 — "*Phill: I ready my channels to redirect [Touch of the malefic viper] immediately"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-012_messages-1053-1146.md msg 1075 — "Jake: “HE SAID THE THING AND CONCEDED.”"
Chapter: chapters/Chapter_10a_the-villy-fight.md § The Punch-Up Begins — "A coin flip (Artemis officiating over Jake's protest to be allowed to) gave Phill the first strike."
     to: chapters/Chapter_10b_the-villy-fight.md § The Reversal — "He crossed the distance, closed a hand around Villy's throat, and put a shadow-blade to his jaw"
Kind: duel · Who: Phill, Villy (C-grade incarnation) · Watching: Mira, Jake, Artemis (arbiter)
Location: A randomized flooded forest battlefield
Outcome: Phill wins by reversing an accepted defeat: Villy says "I think... I've won," Phill's hidden trigger fires, and he puts a shadow-blade to Villy's throat; Villy's incarnation later splits off as Billy.
Tags: #villy #punch-up #nibble-bones #causality-severance #silly-silly-snake #billy
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Coin flip and terms in 1015. Villy's fangs taken and eyes made human mid-fight.) Chapter: compressed chapter; spans Ch 10a → Ch 10b. On-page retcon: an early exchange showing Villy landing several punches in a row was corrected to a single punch (Ch 10a, 'The Retconned Exchange'), keeping the one-punch-per-turn rule; the outcome follows the corrected version.

## FIGHT-ASC-0014 — Party vs. demonic cultists, Floor 32
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1157 — "On the thirty-second floor, Minaga has populated the labyrinth with demonic cultists and rituals."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1157 — "Jake kills them while they’re arguing with their altar."
Chapter: chapters/Chapter_12_Minagas_Labyrinth.md § Jake's Loophole, and Thirty-One Through Thirty-Nine — "nine ritual sites tied to demonic cultists. Phill's approach"
     to: chapters/Chapter_12_Minagas_Labyrinth.md § Jake's Loophole, and Thirty-One Through Thirty-Nine — "left cultists chanting at altars no longer metaphysically listening, which Jake mopped up"
Kind: battle · Who: Phill, Mira, Jake, Billy
Location: Nevermore, Minaga's Labyrinth, Floor 32
Outcome: Phill sabotages one ritual's targeting relationship so the altars stop listening, and Jake mops up the cultists.
Tags: #minagas-labyrinth #cultists #ritual-sabotage #party
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage-compressed in source too.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Floor 32 bullet).

## FIGHT-ASC-0015 — Party vs. Demon Lord Gubrothas, Floor 35
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1157 — "No normal difficulty selection this time—just the enormous castle and Demon Lord Gubrothas"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1157 — "You model Gubrothas, force responses, abandon models when he invalidates them"
Chapter: chapters/Chapter_12_Minagas_Labyrinth.md § Jake's Loophole, and Thirty-One Through Thirty-Nine — "the true fight the labyrinth had been building toward — Demon Lord Gubrothas's castle"
     to: chapters/Chapter_12_Minagas_Labyrinth.md § Jake's Loophole, and Thirty-One Through Thirty-Nine — "When Gubrothas fell, Minaga's grudging verdict was"
Kind: monster · Who: Phill, Mira, Jake, Billy, Demon Lord Gubrothas · Watching: Minaga (labyrinth host)
Location: Nevermore, Minaga's Labyrinth, Floor 35 (Gubrothas's castle)
Outcome: The party defeats Gubrothas after letting him finish his monologue; Minaga grudgingly calls it "actually good."
Tags: #minagas-labyrinth #gubrothas #demon-lord #party
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Summary-level narration; source contains stray web-citation residue ("readernovel.net").) Chapter: compressed chapter; the fight is a single montage line in the chapter (Floor 35 bullet).

## FIGHT-ASC-0016 — Party vs. Minaga, Floor 40 split arena
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1159 — "Narration: I loose my first arrow before either of them can continue."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1175 — "When the light clears, Minaga is on his back."
Chapter: chapters/Chapter_12_Minagas_Labyrinth.md § The Split-Arena Fight — "Floor 40 opened into a cathedral-scale chamber."
     to: chapters/Chapter_12_Minagas_Labyrinth.md § Reconciliation, and a Transcendent Evolution — "Four converging attacks ended it: Phill's blade at his throat"
Kind: monster · Who: Phill, Mira, Jake, Billy, Minaga (Level 275 boss and his split clones)
Location: Nevermore, Minaga's Labyrinth, Floor 40 cathedral-scale chamber and split arenas
Outcome: The party wins: Phill opts out of isolation and exists in three arenas at once, evolves [Convergence of the Relentless Hunt], and four converging attacks end the final Minaga, who concedes.
Tags: #minaga #split-arena #convergence-of-the-relentless-hunt #party #boss
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Skill-sheet export OOC turns 1176-1181 interrupt after the fight.) Chapter: compressed chapter.

## FIGHT-ASC-0017 — Morenaga vs. Section 20 combat room
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1221 — "The maze forces him through an actual combat room."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1221 — "The room lasts substantially less time than the designers presumably hoped."
Kind: trial · Who: Morenaga · Watching: Phill, Mira, Jake, Billy, Manynaga
Location: Minaga's Endless Labyrinth, Section 20 (watched on screen)
Outcome: Morenaga clears the unavoidable combat room quickly.
Tags: #morenaga #endless-labyrinth #combat-room #one-beat
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Borderline: very compressed on-page bout. Not told as its own fight in chapter 13.

## FIGHT-ASC-0018 — Morenaga vs. Section 203 gatekeeper
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1223 — "203 nearly kills him in a gatekeeper room where his usual infrastructure read is useless"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1223 — "He spends three minutes learning exactly which kinds of taunts make the gatekeeper overcommit."
Chapter: chapters/Chapter_13_Morenagas_Record.md § The Climb — "203 nearly killed him in a gatekeeper room"
     to: chapters/Chapter_13_Morenagas_Record.md § The Climb — "he won by talking, deliberately learning which taunts made the gatekeeper overcommit"
Kind: trial · Who: Morenaga, Section 203 gatekeeper · Watching: Phill, Mira, Billy, Jake, Manynaga, Villy, the Wyrmgod
Location: Minaga's Endless Labyrinth, Section 203
Recorded by: watched live from the time-isolated spectator bubble and the control room
Outcome: Morenaga nearly dies but wins by talking, learning which taunts make the gatekeeper overcommit.
Tags: #morenaga #endless-labyrinth #gatekeeper #taunts
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; one sentence within the Section 201–214 climb summary.

## FIGHT-ASC-0019 — Morenaga vs. Section 214 second gatekeeper
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1223 — "A compound maze with two gatekeepers and a time-pressure mechanic that punishes hesitation."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1223 — "Then realizes the second is guarding the wrong thing."
Chapter: chapters/Chapter_13_Morenagas_Record.md § The Climb — "required Morenaga to abandon a fight against its second gatekeeper entirely"
     to: chapters/Chapter_13_Morenagas_Record.md § The Climb — "and instead sprint for the real progression trigger elsewhere"
Kind: trial · Who: Morenaga, Section 214 second gatekeeper · Watching: Phill, Mira, Billy, Jake, Manynaga, Villy, the Wyrmgod
Location: Minaga's Endless Labyrinth, Section 214
Recorded by: watched live from the time-isolated spectator bubble and the control room
Outcome: Morenaga abandons the fight once he sees the gatekeeper guards the wrong thing, sprints for the real trigger, and clears 214 to tie Jake's record.
Tags: #morenaga #endless-labyrinth #gatekeeper #jakes-record
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Both gatekeepers treated as one entry (one section, continuous).) Chapter: compressed chapter; one sentence within the climb summary.

## FIGHT-ASC-0020 — Morenaga vs. the Silver Knight, Section 215
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1225 — "The Silver Knight hits Morenaga once."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1227 — "The Knight hits it from the other side."
Chapter: chapters/Chapter_13_Morenagas_Record.md § The Silver Knight and Section 215 — "Morenaga's first exchanges confirmed it brutally"
     to: chapters/Chapter_13_Morenagas_Record.md § The Silver Knight and Section 215 — "On a final baited charge, he let the Knight's own momentum carry it fully out of position"
Kind: trial · Who: Morenaga, the Silver Knight · Watching: Phill, Mira, Billy, Jake, Manynaga, Villy, the Wyrmgod
Location: Minaga's Endless Labyrinth, Section 215
Recorded by: watched live from the time-isolated spectator bubble and the control room
Outcome: Outclassed in straight combat, Morenaga lures the Knight out of its patrol domain until the sealed door opens and slips through, leaving the Knight hammering at it.
Tags: #morenaga #silver-knight #spatial-lock #retcon
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. RETCON: the earlier draft in 1223 (from "Section 215 is different." onward, Morenaga out-learning the Knight) was retconned by Phill at 1224 and is NOT canon; a second correction (1228-1231) says bypassing the Knight does not clear 215.) Chapter: compressed chapter. On-page retcon (Ch 13): an initial draft had Morenaga out-fighting the Knight; that is marked not canon. Canon: he is no match for it and bypasses it by exploiting its spatial-lock role.

## FIGHT-ASC-0021 — Morenaga vs. Section 215 mandatory combat room
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1233 — "He reaches a mandatory combat room."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1233 — "Then finishes it only after the environment has done most of the work."
Kind: trial · Who: Morenaga · Watching: Phill, Mira, Jake, Billy, Manynaga
Location: Endless Labyrinth, Section 215 (watched on screen)
Outcome: Morenaga makes the room beat the enemy (trap zones, mana conduit) and finishes it.
Tags: #morenaga #section-215 #environment #endless-labyrinth
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Not told as its own fight in chapter 13.

## FIGHT-ASC-0022 — Morenaga vs. Section 215 final guardian
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1233 — "Jake: “Now he actually has to fight.”"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-1147-1241.md msg 1233 — "Then Morenaga falls through the far doorway."
Chapter: chapters/Chapter_13_Morenagas_Record.md § The Silver Knight and Section 215 — "Morenaga reached a final chamber with a genuinely dangerous non-Knight-tier guardian"
     to: chapters/Chapter_13_Morenagas_Record.md § The Silver Knight and Section 215 — "fought it with no tricks and no spare mana, and crossed the exit threshold"
Kind: trial · Who: Morenaga, Section 215 final guardian · Watching: Phill, Mira, Billy, Jake, Manynaga, Villy, the Wyrmgod
Location: Minaga's Endless Labyrinth, Section 215 final chamber
Recorded by: watched live from the time-isolated spectator bubble and the control room
Outcome: Morenaga fights the guardian with no tricks and no spare mana and crosses the exit threshold with forty-six seconds remaining.
Tags: #morenaga #endless-labyrinth #section-215 #retcon
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. On-page retcon, locked canon: the Silver Knight was never Section 215's mandatory boss, so Morenaga still had to clear the rest of 215 before its timer ran out.

## FIGHT-ASC-0023 — Phill vs. Section 202 blocking enemy
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1253 — "202 forces a real fight."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1253 — "You kill only one enemy—the one whose position makes bypass impossible."
Kind: trial · Who: Phill · Watching: Mira, Jake, Billy, Morenaga, Manynaga
Location: Endless Labyrinth, Section 202
Outcome: Phill kills the single enemy that blocks the bypass.
Tags: #endless-labyrinth #phill-run #one-beat #minimum-force
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Borderline: two-line on-page bout inside a run montage. Not told as its own fight in chapters.

## FIGHT-ASC-0024 — Phill vs. aquatic predator, Section 220
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1263 — "Soon you're running across a chain of temporary mana platforms like stepping stones."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1263 — "You fly across half the flooded chamber."
Chapter: chapters/Chapter_14_Derek_the_Chair.md § A Chair, a Slide, and a Boat Made of Insult — "Section 220's flooded chamber gave the constructs a genuinely combative edge"
     to: chapters/Chapter_14_Derek_the_Chair.md § A Chair, a Slide, and a Boat Made of Insult — "its own head becoming a springboard for a Predator's-Surge launch across half the chamber"
Kind: monster · Who: Phill, aquatic predator · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, collective Minaga
Location: Minaga's Endless Labyrinth, Section 220 flooded chamber
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill dodges the predator by dismissing platforms, then uses its head as a springboard for a Predator's-Surge launch across the chamber; no kill is described.
Tags: #endless-labyrinth #mana-constructs #predators-surge #boat-made-of-insult
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Evasion rather than combat; kept to match the chapter entry.) Chapter: compressed chapter; a short paragraph in a traversal montage.

## FIGHT-ASC-0025 — Phill vs. two-enemy room
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1275 — "Inside, Section 249 produces another encounter."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1275 — "You hit hard enough to break its stance—"
Chapter: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "tested live against an unavoidable two-enemy room"
     to: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "resolved by breaking one enemy's stance rather than killing either"
Kind: trial · Who: Phill, two enemies · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, collective Minaga
Location: Minaga's Endless Labyrinth, an unavoidable two-enemy room (after Section 249)
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill resolves the room by breaking one enemy's stance and kills neither.
Tags: #endless-labyrinth #combat-edition #minimum-effort
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Combat Edition, Chapter 3 bullet).

## FIGHT-ASC-0026 — Phill vs. three switch-enemies, Section 250
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "The corridor opens into a broad hexagonal chamber. Six exits. Three enemies."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "You look back at the three enemies."
Chapter: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "tested against Section 250's shape-shifting hexagonal chamber"
     to: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "disabling one via a hidden mana plate under its heel"
Kind: trial · Who: Phill, three switch-enemies · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, collective Minaga
Location: Minaga's Endless Labyrinth, Section 250 shape-shifting hexagonal chamber
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill reconfigures the room by moving the three enemies, disabling one via a hidden mana plate, and leaves all three alive.
Tags: #endless-labyrinth #combat-edition #terrain
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Combat Edition, Chapter 5 bullet).

## FIGHT-ASC-0027 — Phill vs. armored exit-locker, Section 251
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "Instead, it gives you one enemy."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "The enemy searches where a fleeing target should be."
Chapter: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "developed against Section 251's single unavoidable heavily-armored enemy"
     to: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "laying a false trail, then simply *stopping* until the dungeon's engagement-state logic gave up"
Kind: trial · Who: Phill, heavily armored exit-locker · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, collective Minaga
Location: Minaga's Endless Labyrinth, Section 251
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill breaks pursuit with [Unseen Hunter], lays a false trail and stops until the dungeon's engagement state gives up, unlocking the exits.
Tags: #endless-labyrinth #combat-edition #disengagement
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Combat Edition, Chapter 6 bullet).

## FIGHT-ASC-0028 — Phill vs. bridge duelist, Section 253
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "The section gives you a narrow stone bridge over a void."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1277 — "Just into the bridge rail hard enough to break stance and create the opening."
Chapter: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "A genuine fight, when Section 253 finally offered one with no bypass"
     to: chapters/Chapter_14_Derek_the_Chair.md § Section 249 and the Combat Edition — "then baiting a deep overcommitment and displacing past rather than through the enemy"
Kind: duel · Who: Phill, bridge duelist · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, collective Minaga
Location: Minaga's Endless Labyrinth, Section 253 narrow bridge
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill builds a behavioral model, baits a deep overcommitment and displaces past the enemy, then leaves with "Good fight."
Tags: #endless-labyrinth #combat-edition #learn-enough-to-stop
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; the fight is a single montage line in the chapter.

## FIGHT-ASC-0029 — Phill vs. the peak B-grade, Section 275
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1287 — "The arrow leaves your bow cleanly."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1341 — "The sealed door behind it unlocks with a deep mechanical sound."
Chapter: chapters/Chapter_14_Derek_the_Chair.md § Section 275 — "Twenty minutes of stillness later, he sent a shadow probe toward the exit"
     to: chapters/Chapter_17_Section_275_Part_Three.md § The Severance — "The arena's pressure vanished. The sealed door unlocked."
Kind: trial · Who: Phill, the unidentified peak B-grade · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 275 bare arena
Recorded by: watched live from the spectator bubble and the control room
Outcome: After about thirty hours, Phill severs the relationship between the B-grade's power and its body; its charge collapses and it concedes, unlocking the door.
Tags: #section-275 #peak-b-grade #severance #desolation #endless-labyrinth
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Many OOC/continuation turns (1294 knowledge-boundary instruction, 1334/1336 exports) inside the span. Phill enters at 1280.) Chapter: compressed chapter; spans Ch 14 → Ch 17, through Ch 15 (Section 275 Part One) and Ch 16 (Part Two).

## FIGHT-ASC-0030 — Phill vs. D-grade hunter, Sections 284–289
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "Which means you do not overcomplicate it."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "You spend longer recovering the arrow than killing the opponent."
Chapter: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "a genuinely easy D-grade hunter fight finished in three minutes"
     to: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "Do not use a thirty-hour solution for a three-minute problem"
Kind: trial · Who: Phill, D-grade hunter · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Sections 284–289
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill finishes the easy D-grade fight in three minutes.
Tags: #endless-labyrinth #montage #minimum-sufficient-violence
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage-compressed.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Sections 284–289 bullet).

## FIGHT-ASC-0031 — Phill vs. coordinated monster pack, Section 290
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "They communicate through scent, vibration, and line-of-sight signals."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "Then kill only what remains necessary."
Chapter: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "a coordinated monster pack; rather than kill them individually"
     to: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "to fracture their coordination before finishing what remained"
Kind: monster · Who: Phill, coordinated monster pack · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 290
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill attacks the pack's communication to break its coordination, then finishes what remains.
Tags: #endless-labyrinth #montage #coordination
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage-compressed.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Section 290 bullet).

## FIGHT-ASC-0032 — Phill vs. C-grade opponent, Section 295
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "Uses a polearm and layered defensive magic."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-1242-1357.md msg 1351 — "Find the defensive spell refresh seam."
Chapter: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "a genuinely dangerous C-grade fight he ended in eleven minutes"
     to: chapters/Chapter_17_Section_275_Part_Three.md § Sections 277–298: The Long Middle — "because there was nothing worth thirty hours in it"
Kind: trial · Who: Phill, C-grade opponent · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 295
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill ends the dangerous C-grade fight in eleven minutes.
Tags: #endless-labyrinth #montage #minimum-sufficient-violence
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Fight closes four lines after the end quote ("Finished." / "Eleven minutes.").) Chapter: compressed chapter; the fight is a single montage line in the chapter (Section 295 bullet).

## FIGHT-ASC-0033 — Phill vs. door-guarding beast, Section 300
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1367 — "A huge beast guards a narrow doorway."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1367 — "Book lesson preserved rather than worshipped:"
Kind: monster · Who: Phill, beast · Watching: Mira, Jake, Billy, Morenaga, Manynaga
Location: Endless Labyrinth, Section 300 milestone
Outcome: Finding no hidden function, Phill simply kills it quickly and the door opens.
Tags: #endless-labyrinth #section-300 #do-you-need-to-fight #one-beat
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Short on-page bout; chapter 18b covers Section 300 without telling this fight.

## FIGHT-ASC-0034 — Phill vs. C-grade guardian, Section 304
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1369 — "And something feels strange within the first thirty seconds."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1369 — "Before leaving, you look back at the defeated guardian."
Chapter: chapters/Chapter_18b_The_Black_Sphere.md § Sections 301–320: Integration, Not Escalation — "a fair C-grade guardian fight, forty-one minutes"
     to: chapters/Chapter_18b_The_Black_Sphere.md § Sections 301–320: Integration, Not Escalation — "the evolved Reversal now simply part of how he read commitment"
Kind: trial · Who: Phill, C-grade guardian · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, Artemis, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 304
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill wins the fair C-grade guardian fight cleanly in forty-one minutes.
Tags: #endless-labyrinth #integration #hunters-reversal
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Section 304 bullet).

## FIGHT-ASC-0035 — Phill vs. replayed combat echoes, Section 310
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1371 — "A small mana plane appears in the path of the replayed spear."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1371 — "Do not distrust truth simply because falsehood exists."
Chapter: chapters/Chapter_18b_The_Black_Sphere.md § Sections 301–320: Integration, Not Escalation — "a blood-soaked amphitheatre of embedded weapons and an already-open door"
     to: chapters/Chapter_18b_The_Black_Sphere.md § Sections 301–320: Integration, Not Escalation — "let a final, genuine echo of a past successful exit demonstrate the true route"
Kind: other · Who: Phill, replayed combat echoes · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, Artemis, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 310 blood-soaked amphitheatre
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill stops answering the echoes, uses minimal dodges, and follows a genuine echo of a past exit through the true route.
Tags: #endless-labyrinth #combat-echoes #minimum-sufficient-information
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Crossing happens ~7 lines after the end quote ("You cross the threshold.").) Chapter: compressed chapter; the fight is a single montage line in the chapter (Section 310 bullet); kind is other because Phill wins by not engaging the replayed echoes.

## FIGHT-ASC-0036 — Phill vs. three coordinated C-grades, Section 315
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1373 — "You identify the arrangement without pretending the categories tell you everything."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1373 — "Then the fight becomes three smaller problems instead of one coordinated one."
Chapter: chapters/Chapter_18b_The_Black_Sphere.md § Choosing the Ending — "three C-grade opponents whose roles mutually supported each other"
     to: chapters/Chapter_18b_The_Black_Sphere.md § Choosing the Ending — "turning one coordinated fight into three small ones"
Kind: battle · Who: Phill, three coordinated C-grades (shield, caster, striker) · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, Artemis, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 315
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill breaks their formation with arrows and Shadow, turning one coordinated fight into three small ones.
Tags: #endless-labyrinth #formation-breaking #montage
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Section 320 "Fight twice." is a mention only - excluded.) Chapter: compressed chapter; the fight is a single montage line in the chapter (Section 315 bullet).

## FIGHT-ASC-0037 — Phill vs. behavioral-model construct, Section 321
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1375 — "It's already comparing your current action to predicted behavior."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1379 — "Behavioral-model construct defeated by objective completion."
Chapter: chapters/Chapter_19a_Section_321.md § Attacking the Dataset — "The construct opened by testing shadow-anchors and post-release velocity changes"
     to: chapters/Chapter_19a_Section_321.md § Overlaying Models — "Accepting one non-lethal arrow wound to the arm (Mira-model: not lethal"
Kind: trial · Who: Phill, behavioral-model construct · Watching: Mira, Jake, Billy, Morenaga, Manynaga, Villy, Artemis, the Wyrmgod, Control-Room Minaga
Location: Minaga's Endless Labyrinth, Section 321
Recorded by: watched live from the spectator bubble and the control room
Outcome: Phill runs his Jake, Mira and Artemis models, steps past the construct through Shadow, takes one non-lethal arrow to the arm and reaches the exit door.
Tags: #section-321 #running-jake #convergence-of-the-relentless-hunt #endless-labyrinth
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0038 — Phill vs. the kidnapper, Test of Character
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1393 — "—and you emerge thirty meters ahead of the fleeing man."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1393 — "Your forehead hits his face."
Chapter: chapters/Chapter_19b_Test_of_Character.md § The Rescue — "The man skidded to a stop: human, mid D-grade"
     to: chapters/Chapter_19b_Test_of_Character.md § The Kick — "Phill pulled the child behind him, drove his forehead into the man's face once"
Kind: other · Who: Phill, D-grade kidnapper · Watching: Artemis, Villy, the Wyrmgod, Control-Room Minaga
Location: The Test of Character, a rain-soaked forest road
Recorded by: observed from beyond the Test by Artemis, Villy, the Wyrmgod and Control-Room Minaga
Outcome: Phill shadow-steps in, breaks the kidnapper's wrist before the cut lands, takes the boy, and drops the man with a headbutt without killing him.
Tags: #test-of-character #nobody-dies #blue #rescue
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter; kind is other (a rescue inside the Test of Character).

## FIGHT-ASC-0039 — Phill vs. spear-and-shield New Blood — first Colosseum match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1445 — "Your first opponent stands opposite you."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1445 — "One short sword against the gap beneath his chin."
Chapter: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § First matches — "His first opponent was a nervous but reasonably trained spear-and-shield fighter."
     to: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § First matches — "and won by turning the spear aside, dropping low under a shield strike"
Kind: duel · Who: Phill, unnamed spear-and-shield New Blood · Watching: Blue (internal), arena crowd and announcer
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill closes blades-first and forces a clean submission; New Blood 1/5, 2 Colosseum Points.
Tags: #colosseum #new-blood #mortal-baseline #phill
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. Start and end are sentences inside one paragraph.

## FIGHT-ASC-0040 — Jake vs. a spearman — first match as "Doomshot"
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "Jake looks across the sand at his opponent."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "Then at the three arrows describing, in retrospect, a very clear conversation."
Chapter: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "Against a spearman, he used three arrows as a structured conversation"
     to: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "ending it with a fourth aimed at the man's face and a demand to surrender"
Kind: duel · Who: Jake Thayne, unnamed spearman · Watching: arena crowd and announcer
Location: Nevermore, Colosseum of Mortals arena (Jake's parallel solo run)
Outcome: Jake forces the spearman to surrender at arrow-point; the announcer names him "Doomshot".
Tags: #jake #colosseum #doomshot #new-blood
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Jake's parallel run, directed by Phill's prompt.) Chapter: compressed chapter. Jake's four bouts in this section share one paragraph block; each is a separate entry.

## FIGHT-ASC-0041 — Jake vs. a swordswoman — no-kick match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "His second opponent is a swordswoman."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "The arrow hits her sword arm."
Chapter: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "Against a swordswoman, Jake deliberately avoided kicking range even when convenient"
     to: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "before finishing her with two more arrows"
Kind: duel · Who: Jake Thayne, unnamed swordswoman · Watching: arena crowd and announcer
Location: Nevermore, Colosseum of Mortals arena (Jake's parallel solo run)
Outcome: Jake parries with the bow riser, forces a limping retreat at point-blank range and finishes her with two arrows.
Tags: #jake #colosseum #doomshot #no-kicks
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0042 — Jake vs. a mage — interruption without a hit
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "Last time Jake simply walked forward, dodged, and eventually terrorized the caster"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "Then fires during the mage's relief at finally completing the spell."
Chapter: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "Against a mage, he abandoned his old approach of simply closing distance"
     to: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "proving interruption didn't require a hit"
Kind: duel · Who: Jake Thayne, unnamed mage · Watching: arena crowd and announcer
Location: Nevermore, Colosseum of Mortals arena (Jake's parallel solo run)
Outcome: Jake disrupts the mage's spellcasting through anticipation, misses and rhythm changes; the win is implied rather than stated.
Tags: #jake #colosseum #doomshot #spell-interruption
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. The chapter does not state the bout's end explicitly; the climb continues to his Promotion Match.

## FIGHT-ASC-0043 — Jake vs. armored shield-fighter — New Blood Promotion Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "By the Promotion Match, Jake has made another decision."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1447 — "Three dozen kilos of armor, momentum, and indignation do the rest."
Chapter: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "By his Promotion Match against a heavily armored shield-fighter who mocked the idea"
     to: chapters/Chapter_21_Project_Nibble_Bones_Begins.md § Jake, this time without Doomfoot — "Jake finished with an arrow point resting under the fallen man's helmet"
Kind: duel · Who: Jake Thayne, unnamed heavily armored shield-fighter · Watching: arena crowd and announcer, Villy (watching from outside the dungeon)
Location: Nevermore, Colosseum of Mortals arena (Jake's parallel solo run)
Outcome: Jake steers the charge onto planted arrows, trips him and holds an arrow under his helmet; promotion won ("DOOMSHOT HAS DONE IT AGAIN!").
Tags: #jake #colosseum #doomshot #promotion-match
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0044 — Phill vs. orc shield-bearer, third New Blood match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "During your third match, an orc catches one of your arrows on"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "The orc remains considerably less enthusiastic about science."
Kind: trial · Who: Phill, orc · Watching: Blue (in soul)
Location: Colosseum of Mortals
Outcome: Phill tests "Power" vs "Penetrate" intent on the orc's shield and eventually wins.
Tags: #colosseum #intent-arrows #orc #montage
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage beat; the chapters have no separate entry for it.

## FIGHT-ASC-0045 — Phill vs. beastkin swordsman — broken transition
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "A beastkin swordsman cuts your side because you try to transition to melee too elegantly."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "You kill the fancy sequence."
Chapter: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "A beastkin swordsman punched through an elegant three-step transition Phill had built"
     to: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "reminding him of Minaga's oldest lesson: a good model of a fight"
Kind: duel · Who: Phill, unnamed beastkin swordsman · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: The swordsman breaks Phill's planned three-step transition; the bout's result is not stated.
Tags: #colosseum #phill #beastkin #model-vs-fight
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. One-sentence bout (judgement call, like FIGHT-ASC-0007). The orc 'repeat test subject' and the stealth near-stabbing in the same section are too vague to index.

## FIGHT-ASC-0046 — Phill vs. spearwoman, Journeyman-Veteran bout
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "A spearwoman nearly gets you."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "You don't need Transcendence to exploit gravity."
Kind: trial · Who: Phill, spearwoman · Watching: Blue (in soul)
Location: Colosseum of Mortals
Outcome: Phill repeats an entry pattern until she steps on a planted "remain relevant" arrow; sword at throat, victory.
Tags: #colosseum #infrastructure #arrow-in-sand #montage
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. No matching chapter entry (FIGHT-ASC-0047 is an axe fighter).

## FIGHT-ASC-0047 — Phill vs. Expert-tier axe fighter — broken forearm
Start: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "An Expert-tier axe fighter broke his left forearm outright"
End:   chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "He won, then spent several days actually recovering"
Kind: duel · Who: Phill, unnamed Expert-tier axe fighter · Watching: Blue (internal), control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill's forearm is broken; his Bloodline reorganises him into a one-handed fight and he wins.
Tags: #colosseum #phill #bloodline #injury
Source: compressed chapter. A transcript copy may exist at TX-ROOT-20261010-001 msg 1449; its boundaries have not been checked.

## FIGHT-ASC-0048 — Phill vs. longsword duelist — Expert Fighter Promotion Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "Your Promotion Match opponent walks out wearing layered medium armor and carrying a longsword."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1449 — "He releases his weapon."
Chapter: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "By his Expert Fighter Promotion Match"
     to: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The daily grind of New Blood through Expert Fighter — "He won by dropping his own sword mid-exchange to catch the duelist's wrist"
Kind: duel · Who: Phill, unnamed longsword duelist · Watching: Blue (internal), control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill's "I am hunting you" breakthrough; he drops his sword, throws the duelist and is promoted to Gladiator.
Tags: #colosseum #phill #promotion-match #i-am-hunting-you
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0049 — Phill vs. projectile-deflecting duelist — Show Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1465 — "Your opponent carries a slender sword and a small reinforced buckler."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1465 — "Duelist: “I fucking hate archers.”"
Chapter: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The reckless test and "Phantom Blade" — "Applying observer-specific timing tricks to a live Show Match"
     to: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The reckless test and "Phantom Blade" — "He won, but discovered the technique collapsed under melee cognitive load"
Kind: duel · Who: Phill, unnamed projectile-deflection specialist · Watching: Blue (internal), control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill wins with a tiny visual delay plus positional lie, but the trick nearly costs him a parry in melee.
Tags: #colosseum #phill #show-match #perception-delay
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0050 — Jake vs. the Iron Vine
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1469 — "His current opponent is an Expert Fighter known as the Iron Vine."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1469 — "Jake draws another arrow while practically shoulder-to-shoulder with her."
Kind: trial · Who: Jake, Iron Vine · Watching: crowd
Location: Colosseum of Mortals (Jake's run)
Outcome: Jake keeps it archery at grappling range and holds an arrow under her ribs; she surrenders.
Tags: #jake #colosseum #iron-vine #archery
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. No matching chapter entry.

## FIGHT-ASC-0051 — Jake vs. dark elf, Gladiator Promotion Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1469 — "Across from him stands a dark elf."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-1358-1473.md msg 1469 — "Bow drawn from what any respectable archer would describe as an insult to the profession."
Kind: trial · Who: Jake, dark elf knife fighter · Watching: crowd
Location: Colosseum of Mortals (Jake's run)
Outcome: Flat on the sand, Jake stops a weak arrow at her throat; she laughs and surrenders. Promotion achieved.
Tags: #jake #colosseum #promotion #dark-elf
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. No matching chapter entry.

## FIGHT-ASC-0052 — Phill vs. redundancy fighter, official Gladiator match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1481 — "Across from you stands a lean human man somewhere in his thirties by appearance."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1481 — "Your sword touches his throat."
Kind: trial · Who: Phill, spear-and-sword Gladiator · Watching: crowd, Blue (in soul), Minaga, Wyrmgod
Location: Colosseum of Mortals
Outcome: A late reinforcement burst lengthens the final step; sword at his throat and he surrenders.
Tags: #colosseum #redundancy #reinforcement #phantom-blade
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. The preceding "Phantom Blade" multi-opponent match (1470-1473) is off-page/aftermath plus Minaga's replay - excluded. No clear matching chapter entry.

## FIGHT-ASC-0053 — Phill's half-second phantom — Champion-tier promotion push
Start: chapters/Chapter_22a_Rebuilding_From_Nothing.md § The reckless test and "Phantom Blade" — "Encouraged rather than deterred, Phill escalated recklessly in his Champion-tier promotion push"
End:   chapters/Chapter_22a_Rebuilding_From_Nothing.md § The reckless test and "Phantom Blade" — "but he woke up on his back afterward with a nosebleed"
Kind: trial · Who: Phill, three unnamed opponents · Watching: Blue (internal), arena crowd and announcer, control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Three opponents fight a half-second-stale Phill and the trick works, but he collapses with a nosebleed; dubbed "the Phantom Blade".
Tags: #colosseum #phill #phantom-blade #perception-delay
Source: compressed chapter. 'Three opponents' may be three bouts in one push; kept as one entry because the chapter gives no per-bout detail. Rank ladder in the chapter is slightly inconsistent ('Champion-tier promotion push' while still below Champion). A transcript copy may exist at TX-ROOT-20261010-001 msgs ~1469-1471; its boundaries have not been checked.

## FIGHT-ASC-0054 — Phill vs. the Examiner — Champion Promotion Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1493 — "The arrow leaves her bow before the thought has fully finished."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1493 — "But your blade is already touching skin."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § The Examiner, and a genuinely cohesive style — "Phill's Promotion Match to Champion was arranged, per Colosseum design"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § The Examiner, and a genuinely cohesive style — "The final exchange lasted three seconds and ended with his blade at her throat"
Kind: duel · Who: Phill, the Examiner · Watching: Blue (internal), arena crowd and announcer, control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill wins with his blade at her throat; promoted to Champion and renamed "the Phantom Hunter".
Tags: #colosseum #phill #examiner #promotion-match #integrated-style
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Examiner introduced at end of 1491.) Chapter: compressed chapter.

## FIGHT-ASC-0055 — Phill vs. spear-and-grapple Champion — the laughing fit
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1497 — "The realization came halfway through a Champion match against a man using"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1497 — "Your blade stopped beneath his chin."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § Classification, subconscious fluency, and the laughing fit — "The full payoff arrived mid-fight against a Champion-tier spear-and-grapple specialist"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § Classification, subconscious fluency, and the laughing fit — "He won the fight (the opponent, sportingly, conceded"
Kind: duel · Who: Phill, unnamed Champion-tier spear-and-grapple specialist · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill realises his concepts now fire without conscious activation, laughs mid-fight, and the opponent concedes.
Tags: #colosseum #phill #integration #champion-tier
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Speaker labels "Mira:" in this message are normalization artifacts (Blue/opponent lines).) Chapter: compressed chapter.

## FIGHT-ASC-0056 — Phill vs. momentum-based armored fighter
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "Your first serious post-promotion match was against a heavily armored woman"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "You won a minute later."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Against a momentum-based armored fighter: *"Do not ask what the strongest part"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Plus a corollary about not attacking every candidate dependency at once out of excitement."
Kind: duel · Who: Phill, unnamed momentum-based armored fighter · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill learns to attack the part of a structure the rest assumes will work; result not stated.
Tags: #colosseum #phill #champion-tier #beginners-guide
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage-compressed.) Chapter: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome not stated (judgement call: indexed because the opponent and the fight's key beat are on the page).

## FIGHT-ASC-0057 — Phill vs. precision spear fighter
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "A spear fighter with ridiculous precision gave you an obvious dependency within thirty seconds."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "You barely avoided having the spear put through your stomach because"
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Against a precision spear fighter who abandoned his signature grip"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "If prey can abandon the thing you are attacking, account for abandonment."
Kind: duel · Who: Phill, unnamed precision spear fighter · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: The spearman drops his signature grip the moment Phill targets it; result not stated.
Tags: #colosseum #phill #champion-tier #beginners-guide
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Montage-compressed; result of the bout not given.) Chapter: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome not stated (judgement call: indexed because the opponent and the fight's key beat are on the page).

## FIGHT-ASC-0058 — Phill vs. sound-manipulating Champion
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "One particularly unpleasant Champion helped with it."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "You won with a sword at his throat."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Against a sound-manipulating Champion (who redirected real sound rather than fabricating"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Always ask what information the effect needs in order to exist."
Kind: duel · Who: Phill, unnamed sound-manipulating Champion · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill identifies that she redirects real sound rather than faking it; result not stated.
Tags: #colosseum #phill #champion-tier #beginners-guide
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome not stated (judgement call: indexed because the opponent and the fight's key beat are on the page).

## FIGHT-ASC-0059 — Phill vs. Champion who changed her defensive reliance
Start: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "After an opponent who'd changed her defensive reliance mid-fight"
End:   chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "which he then implemented directly in his own cognitive architecture"
Kind: duel · Who: Phill, unnamed Champion · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: Her mid-fight change leaves Phill's automated processes solving the old problem; result not stated.
Tags: #colosseum #phill #champion-tier #beginners-guide
Source: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome not stated (judgement call: indexed because the opponent and the fight's key beat are on the page). A transcript copy may exist at TX-ROOT-20261010-001 msg 1503; its boundaries have not been checked.

## FIGHT-ASC-0060 — Phill vs. large-shield user
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "What was unusual was how little she cared about being tricked."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "You nearly laughed yourself into getting hit."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "Against a shield-user immune to every perceptual trick"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "you have not transcended sufficiently large pieces of metal"
Kind: duel · Who: Phill, unnamed shield-user · Watching: Blue (internal), arena attendant "T"
Location: Nevermore, Colosseum of Mortals arena
Outcome: The shield covers every threatened zone and beats his perceptual tricks; result not stated ("Large shields remain undefeated").
Tags: #colosseum #phill #champion-tier #beginners-guide
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Result not stated. The "outdated assumption" and knife-user bouts nearby are bare mentions - excluded.) Chapter: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome not stated (judgement call: indexed because the opponent and the fight's key beat are on the page).

## FIGHT-ASC-0061 — Phill vs. paired-blade Champion — first clean loss
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "A Champion using paired blades figured out your information-management rhythm"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1503 — "You ended the fight on your back with a blade against your throat."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "After his first clean loss — to a paired-blade Champion who deliberately fed him"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § A Beginner's Guide to Concepts — "The opponent, walking past afterward and noticing him already writing about her"
Kind: duel · Who: Phill, unnamed paired-blade Champion · Watching: Blue (internal)
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill loses: she feeds him decoy dependencies, then attacks through a different pattern.
Tags: #colosseum #phill #champion-tier #first-loss
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. One bullet in a list of Champion-tier matches told as book lessons; brief bout, outcome stated (a loss) (judgement call: indexed because the opponent and the fight's key beat are on the page).

## FIGHT-ASC-0062 — Phill vs. Record Echo of his pre-Colosseum self — Promotion Match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1505 — "The echo drew first."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1505 — "The System ended the fight before either of you could move again."
Chapter: chapters/Chapter_22b_Rebuilding_From_Nothing.md § The Record Echo, and beating an earlier version of himself — "His Promotion opponent turned out to be exactly that hypothesis made literal"
     to: chapters/Chapter_22b_Rebuilding_From_Nothing.md § The Record Echo, and beating an earlier version of himself — "His blade reached the echo's throat first."
Kind: duel · Who: Phill, Record Echo of Phill (System-packaged, no Bloodline/Truesoul/Transcendence) · Watching: Blue (internal), control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill attacks the echo's dependencies (including his own old elbow flaw), reaches its throat first and is promoted.
Tags: #colosseum #phill #record-echo #promotion-match #self-mirror
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0063 — Phill vs. Colosseum Artemis-image — Gauntlet challenge 1/7
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1523 — "Across the arena, Artemis nocked an arrow."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1533 — "Then her hand slapped the ground once."
Chapter: chapters/Chapter_23_The_Gauntlet_Begins.md § Challenge 1/7: Artemis — "The fight opened as pure archery, and it was immediately, humblingly clear"
     to: chapters/Chapter_23_The_Gauntlet_Begins.md § Challenge 1/7: Artemis — "took the resulting clinch to a throw, and secured a losing position"
Kind: duel · Who: Phill, Artemis-image (Colosseum Champion) · Watching: Blue (internal), control room: Goddess Artemis (real), Minaga, Villy, the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: After archery, swords and hand-to-hand, Phill throws and pins her; she taps out (Gauntlet 1/7).
Tags: #colosseum #gauntlet #artemis-image #phill
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Interleaved control-room scenes (1527, 1531, 1535); OOC continuity correction at 1536-1537.) Chapter: compressed chapter. Retcon on the page: an out-of-character correction fixes that this image had never met Phill before the fight and knows nothing of their history; the outcome reflects that canon.

## FIGHT-ASC-0064 — Artemis-image vs. Phill — "Hit me" woods hunt
Start: chapters/Chapter_23_The_Gauntlet_Begins.md § An invitation, and a trade — "after being shot in the foot from a hiding spot he'd already failed to locate"
End:   chapters/Chapter_23_The_Gauntlet_Begins.md § An invitation, and a trade — "Once he emerged from cover and admitted defeat"
Kind: spar · Who: Phill, Artemis-image
Location: Nevermore, Artemis-image's Champion abode (forest range)
Outcome: Artemis-image shoots Phill in the foot from hiding; he emerges and admits defeat (lesson: "Absence").
Tags: #artemis-image #training #stealth #hunt
Source: compressed chapter. The start quote is mid-sentence: the sentence opens 'Sent into the woods and told simply "Hit me," Phill discovered —'. A transcript copy may exist at TX-ROOT-20261010-001 msg ~1543; its boundaries have not been checked.

## FIGHT-ASC-0065 — Artemis-image vs. Phill — melee transition spar
Start: chapters/Chapter_24a_The_Artemis-Image.md § A month of training, and Phill's blind spot — "The same principle extended into melee sparring, where Artemis relentlessly attacked his"
End:   chapters/Chapter_24a_The_Artemis-Image.md § A month of training, and Phill's blind spot — "cost him a leg sweep when he'd preserved so many upper-body options"
Kind: spar · Who: Phill, Artemis-image
Location: Nevermore, Artemis-image's Champion abode
Outcome: Artemis-image punishes his over-preserved options with a leg sweep.
Tags: #artemis-image #training #melee #late-decision
Source: compressed chapter. Recurring sparring compressed into one beat (judgement call: one entry for the described exercise). Retcons on the page ('Knowledge boundaries'): the image never met Phill before Ch 23; the dinner 'I love her' exchange and a 'we live together' reveal are retconned out. A transcript copy may exist at TX-ROOT-20261010-001 msgs ~1545-1567; its boundaries have not been checked.

## FIGHT-ASC-0066 — Phill vs. Artemis-image — no-rules forest hunt rematch
Start: chapters/Chapter_24a_The_Artemis-Image.md § A month of training, and Phill's blind spot — "Partway through the month, Artemis proposed a genuine no-rules hunt"
End:   chapters/Chapter_24a_The_Artemis-Image.md § A month of training, and Phill's blind spot — "came down to Phill winning with a deliberately ordinary, unmodified arrow"
Kind: duel · Who: Phill, Artemis-image
Location: Nevermore, forest around Artemis-image's abode
Outcome: "First clean lethal line", twelve arrows each: Phill wins with an ordinary, unmodified arrow after nearly an hour.
Tags: #artemis-image #rematch #archery-duel #phill
Source: compressed chapter. No arena, no audience on the page (the chapter header says the control room observes throughout). Retcons on the page ('Knowledge boundaries'): the image never met Phill before Ch 23; the dinner 'I love her' exchange and a 'we live together' reveal are retconned out. A transcript copy may exist at TX-ROOT-20261010-001 msgs ~1545-1567; its boundaries have not been checked.

## FIGHT-ASC-0067 — Phill vs. the Lightning Monarch — Gauntlet challenge 2/7
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1569 — "The Lightning Monarch was already moving."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1474-1572.md msg 1569 — "The Lightning Monarch lay still for a moment."
Chapter: chapters/Chapter_24a_The_Artemis-Image.md § The Lightning Monarch (Gauntlet 2/7) — "The fight was comparatively straightforward. The Monarch's electrical affinity let him"
     to: chapters/Chapter_24a_The_Artemis-Image.md § The Lightning Monarch (Gauntlet 2/7) — "a mistimed close-range engagement, where Phill deliberately degraded the stability"
Kind: duel · Who: Phill, the Lightning Monarch · Watching: control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena (metal-latticed arena)
Outcome: Phill reads the lightning's preparation and Desolates the Monarch's weapon-borne connection to win; his left arm is left twitching.
Tags: #colosseum #gauntlet #lightning-monarch #desolation
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0068 — Phill vs. Artemis-image — four-hour night hunt (draw)
Start: chapters/Chapter_24a_The_Artemis-Image.md § The kiss — "The break came after a nearly four-hour night hunt that ended, unusually, in a draw"
End:   chapters/Chapter_24a_The_Artemis-Image.md § The kiss — "both laughing at the absurdity of having spent so long refusing to stop"
Kind: duel · Who: Phill, Artemis-image · Watching: Blue (internal)
Location: Nevermore, forest around Artemis-image's abode (night)
Outcome: Draw: neither lands a decisive shot; both return with empty quivers (the kiss follows).
Tags: #artemis-image #night-hunt #draw #the-kiss
Source: compressed chapter. Retcons on the page ('Knowledge boundaries'): the image never met Phill before Ch 23; the dinner 'I love her' exchange and a 'we live together' reveal are retconned out. A transcript copy may exist at TX-ROOT-20261010-001 msgs ~1575-1585; its boundaries have not been checked.

## FIGHT-ASC-0069 — Phill vs. the Archmage — Gauntlet challenge 3/7
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1609 — "The Archmage removed three crystalline spheres from his belt."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1611 — "The Archmage looked at the arrow touching his chest, then at you."
Chapter: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "presented Phill's first opponent who wasn't one coherent problem"
     to: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "Victory came via constant interruption rather than elegant analysis"
Kind: duel · Who: Phill, the Archmage · Watching: control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill denies the Archmage time to build his battlefield and wins by constant interruption.
Tags: #colosseum #gauntlet #archmage #interruption
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. Gauntlet count is inconsistent on the page: seven Champions are listed (incl. Necromancer and Lord of the Hunt) but only six are fought on page; Umbra is '6/7 or 7/7 depending on count'.

## FIGHT-ASC-0070 — Phill vs. the Phoenix Queen — Gauntlet challenge 4/7
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1613 — "The Phoenix Queen forced you to respect attrition and recovery."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1613 — "The Phoenix Queen forced you to respect attrition and recovery."
Chapter: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "The Phoenix Queen and the Warmaster (Gauntlet 4/7 and 5/7)"
     to: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "The Phoenix Queen taught Phill not to treat a successful hit as invalidated"
Kind: duel · Who: Phill, the Phoenix Queen · Watching: control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill defeats her in a compressed montage, learning not to discount hits she can recover from.
Tags: #colosseum #gauntlet #phoenix-queen #montage
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Borderline: summary narration (Phill's prompt 1612 asked to compress). Single-line span.) Chapter: compressed chapter. Montage: told in one sentence; shares a line with FIGHT-ASC-0071. Gauntlet count is inconsistent on the page: seven Champions are listed (incl. Necromancer and Lord of the Hunt) but only six are fought on page; Umbra is '6/7 or 7/7 depending on count'.

## FIGHT-ASC-0071 — Phill vs. the Warmaster — Gauntlet challenge 5/7
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1613 — "The Warmaster was almost the opposite."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1613 — "You won anyway."
Chapter: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "the Warmaster, whose strength was an unusually well-integrated mundane mastery"
     to: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "was simply outshot repeatedly until he stopped finding it funny"
Kind: duel · Who: Phill, the Warmaster · Watching: control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill outshoots the Warmaster repeatedly and wins.
Tags: #colosseum #gauntlet #warmaster #montage
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Borderline: summary narration.) Chapter: compressed chapter. Montage. Gauntlet count is inconsistent on the page: seven Champions are listed (incl. Necromancer and Lord of the Hunt) but only six are fought on page; Umbra is '6/7 or 7/7 depending on count'.

## FIGHT-ASC-0072 — Phill vs. Umbra, Mistress of Shadows — final Gauntlet challenge
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1615 — "Umbra emerged from the shadow behind one of the pillars"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1617 — "For one brief second, she looked up at the arrow aimed directly at her chest."
Chapter: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "was the most dangerous fight of the stretch. Her Abyssal Shadow ability"
     to: chapters/Chapter_24b_The_Artemis-Image.md § Three quieter Gauntlet fights, and a genuinely dangerous one — "The fight ended with Umbra momentarily fully corporeal for a finishing strike"
Kind: duel · Who: Phill, Umbra (Mistress of Shadows) · Watching: control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod
Location: Nevermore, Colosseum of Mortals arena
Outcome: Phill tracks her attack preconditions, Desolates her shadow-emergence points and catches her corporeal; Grand Champion match unlocked.
Tags: #colosseum #gauntlet #umbra #abyssal-shadow
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Fight begins at the countdown ("She disappeared.", 1615).) Chapter: compressed chapter. Gauntlet count is inconsistent on the page: seven Champions are listed (incl. Necromancer and Lord of the Hunt) but only six are fought on page; Umbra is '6/7 or 7/7 depending on count'.

## FIGHT-ASC-0073 — Phill vs. Valdemar — Grand Champion match
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1631 — "Valdemar did not adopt an elaborate guard."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1573-1671.md msg 1635 — "Valdemar looked at the arrow protruding from his skull."
Chapter: chapters/Chapter_25_Grand_Champion.md § The Grand Champion: Valdemar — "Valdemar fought with total, honest commitment"
     to: chapters/Chapter_25_Grand_Champion.md § The Grand Champion: Valdemar — "Valdemar's hand closed around Phill's throat in a last, nearly-successful death grip"
Kind: duel · Who: Phill, Valdemar (Colosseum Grand Champion image, 'The Warrior') · Watching: Blue (internal), control room: Minaga, Villy, Goddess Artemis (real), the Wyrmgod, the real Valdemar
Location: Nevermore, Colosseum of Mortals arena
Recorded by: Colosseum arena recording (multiple angles, close feed), replayed in Ch 27 'The Replay'; Minaga/Valdemar highlight reel
Outcome: Phill wins first try with 10/10 lives: steps into the axe, redirects force, then an unmodified arrow through the eye; EXCEPTIONAL evaluation.
Tags: #colosseum #valdemar #grand-champion #force-redirection #ten-lives
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Later replayed with Blue commentary at 1703 (replay excluded).) Chapter: compressed chapter. The Ch 27 replay ('The Replay') differs slightly: there the throat grip comes before the arrow (sword dropped for the bow) and the wound is the collarbone. Ch 26b retcon: Mira is not told about this fight at the reunion.

## FIGHT-ASC-0074 — Goddess Artemis vs. Jake — iERO ground-fighting spar (three rounds)
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1751 — "Artemis closed distance with the same vicious economy she brought to hunting"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1751 — "Her free hand hit the mat once."
Chapter: chapters/Chapter_27_Aftermath_and_ERO.md § The iERO Field Test — "she and Jake sparred three rounds — two wins for Artemis, one for Jake"
     to: chapters/Chapter_27_Aftermath_and_ERO.md § The iERO Field Test — "Artemis kept the wristband afterward without returning it."
Kind: spar · Who: Goddess Artemis (real), Jake Thayne · Watching: Phill (allowed one summary metric)
Location: Nevermore training area (after lunch)
Outcome: Three ground-fighting rounds: two wins for Artemis, one for Jake.
Tags: #jake #goddess-artemis #iero #grappling
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. Three rounds told in one sentence; kept as one entry. The Colosseum Valdemar replay in this chapter is excluded (replay of FIGHT-ASC-0073).

## FIGHT-ASC-0075 — Phill vs. Mira, iERO grappling (three rounds)
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1753 — "So of course she attacked first."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1753 — "You settled across her hips and controlled one arm."
Kind: spar · Who: Phill, Mira · Watching: Jake, Goddess Artemis, Artemis, Morenaga, Billy, Blue
Location: Nevermore rest area training mat
Recorded by: iERO telemetry bands
Outcome: Phill wins all three rounds by tap; Mira briefly pins him cleanly in round three.
Tags: #iero #grappling #mira #horizontal-mode
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Not told as its own fight in chapters 21–36.

## FIGHT-ASC-0076 — Phill vs. Artemis (independent), iERO grappling round
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1755 — "Your forearm braced across her shoulder as she turned under it."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1755 — "You finally caught her in a position where her right shoulder was controlled"
Kind: spar · Who: Phill, Artemis (independent, formerly Colosseum image) · Watching: Mira, Jake, Goddess Artemis, Blue
Location: Nevermore rest area training mat
Recorded by: iERO telemetry band (Artemis's local archive)
Outcome: Phill controls her shoulder and hips and she taps; told mostly from Artemis's POV.
Tags: #iero #grappling #artemis #telemetry
Source: Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Not told as its own fight in chapters 21–36.

## FIGHT-ASC-0077 — Story-Phill, story-Mira and Artemis vs. a B-grade predator (Test of Character)
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1761 — "Then, nearly a year into the story, the B-grade predator appeared."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1761 — "They killed the predator."
Chapter: chapters/Chapter_28a_Becoming_Vex.md § Second Story: Years With Phill and Mira — "Nearly a year in, a B-grade predator outmatched all three of them"
     to: chapters/Chapter_28a_Becoming_Vex.md § Second Story: Years With Phill and Mira — "It struck Mira through the torso before anyone could stop it."
Kind: monster · Who: Artemis (independent, inhabiting her story), story-Phill, story-Mira, unnamed B-grade predator
Location: Nevermore, Test of Character — second story (simulated life)
Outcome: The predator outmatches them despite a clean fight and kills story-Mira.
Tags: #test-of-character #artemis #mira-death #simulation
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC. Dungeon-constructed story (not real Phill/Mira); summary-level narration.) Chapter: compressed chapter. Fight inside a Challenge-Dungeon story life, two sentences long (judgement call). No one in the party witnessed it.

## FIGHT-ASC-0078 — Party vs. twilight-forest predators
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1777 — "The first predator attacked before anyone could respond."
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1777 — "Phill crossed the intervening distance and killed it once its geometry stopped lying"
Chapter: chapters/Chapter_28b_Becoming_Vex.md § Three Ordinary Floors — "a twilight forest of translucent trees and camouflaged predators"
     to: chapters/Chapter_28b_Becoming_Vex.md § Three Ordinary Floors — "as a scheduling problem rather than a threat"
Kind: monster · Who: Phill, Mira, Jake Thayne, Artemis (independent), Blue, Billy, Morenaga, camouflaged predators
Location: Nevermore ordinary floor — twilight forest
Outcome: Floor cleared by treating the crystal-seed crossing as a scheduling problem.
Tags: #nevermore-floor #party #predators #floor-clear
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter. One sentence; party roster taken from the chapter's cast list. The third floor (construct ruin) is excluded: solved by petition, not combat.

## FIGHT-ASC-0079 — Party vs. siege — holding the eastern gate
Start: TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1777 — "There were too many attackers for clean elimination, a mixture of C-grade soldiers"
End:   TX-ROOT-20261010-001 canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1672-1789.md msg 1777 — "The gate remained functional all night."
Chapter: chapters/Chapter_28b_Becoming_Vex.md § Three Ordinary Floors — "A siege floor followed, with an objective worded carefully"
     to: chapters/Chapter_28b_Becoming_Vex.md § Three Ordinary Floors — "FLOOR COMPLETE. Eastern gate functionality preserved."
Kind: battle · Who: Phill, Mira, Jake Thayne, Artemis (independent), Blue, Billy, Morenaga, besieging forces
Location: Nevermore ordinary floor — besieged town, eastern gate
Outcome: The party turns the gate into a kill corridor, cycling it open and shut; gate functionality preserved, floor complete.
Tags: #nevermore-floor #party #siege #loophole
Source: Replay from the transcript (Pre-fork shared history (Mira canon source, retold in chapters) -> ASC.) Chapter: compressed chapter.

## FIGHT-ASC-0080 — Vex vs. Jake — workshop stealth hunt
Start: chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § The Stealth War — "Jake went first, deliberately, as the greatest detection threat"
End:   chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § The Stealth War — "nearly succeeded twice before a third arrow caught him"
Kind: spar · Who: Phill (as Vex, fox form), Jake Thayne · Watching: Artemis (independent), Mira, Blue, Billy, Morenaga
Location: Nevermore, House of the Architect workshop
Outcome: Vex lands blunted arrows on Jake; Jake nearly catches him twice before a third arrow hits.
Tags: #vex #jake #fox-archery #stealth
Source: compressed chapter. The stealth war is condensed ('high compression on the repeated prank-war beats').

## FIGHT-ASC-0081 — Vex vs. Artemis — stealth war (head-step, afterimage, lasso, brush)
Start: chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § The Stealth War — "deliberately targeted while distracted laughing at Jake"
End:   chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § The Stealth War — "That was good. Still catching you."
Kind: spar · Who: Phill (as Vex, fox form), Artemis (independent), Mira (shielding Vex in the two-on-one stretch) · Watching: Jake Thayne, Blue, Billy, Morenaga
Location: Nevermore, House of the Architect workshop
Outcome: Running prank war: Vex keeps escaping; it ends with Vex grooming Artemis with the brush and her vowing "Still catching you."
Tags: #vex #artemis #fox #prank-war
Source: compressed chapter. One escalating bout kept as one entry; includes the Mira-shields-Vex two-on-one standoff (judgement call: could be split).

## FIGHT-ASC-0082 — Fox Artemis vs. Vex — wrestling match
Start: chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § A Fox Friend — "she promptly turned the training session into a race"
End:   chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § A Fox Friend — "ending in a mutual pin-and-lick exchange neither party won cleanly"
Kind: spar · Who: Artemis (independent, fox form), Phill (as Vex)
Location: Nevermore, House of the Architect workshop
Outcome: No clean winner: a mutual pin-and-lick exchange.
Tags: #vex #artemis #fox #wrestling
Source: compressed chapter. The race in the same sentence is excluded (races are out of scope); the entry covers the wrestling match that follows.

## FIGHT-ASC-0083 — Vex vs. fox Artemis — training bout broken off (instinct cascade)
Start: chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § Getting Her Footing Back — "The genuine crisis arrived without warning during a subsequent training bout"
End:   chapters/Chapter_29a_The_Coalition_of_Independent_Foxes.md § Getting Her Footing Back — "he hopped off her immediately and began bouncing around the workshop"
Kind: spar · Who: Phill (as Vex), Artemis (independent, fox form) · Watching: Mira, Blue, Jake Thayne, Billy, Morenaga
Location: Nevermore, House of the Architect workshop
Outcome: Phill pins her and the pin triggers an instinct cascade; he breaks off at once. No winner is called.
Tags: #vex #artemis #fox #consent #wrestling
Source: compressed chapter. Sensitive scene: a heat/instinct episode handled with consent. The trick-shot challenge that follows is a contest, not combat, and is excluded.

## FIGHT-ASC-0084 — Coalition foxes vs. Jake — Fox War
Start: chapters/Chapter_29b_The_Coalition_of_Independent_Foxes.md § Fox War — "Jake, having endured a full afternoon as the Coalition's default target"
End:   chapters/Chapter_29b_The_Coalition_of_Independent_Foxes.md § Fox War — "Jake withdrew the complaint on the spot."
Kind: spar · Who: Phill (as Vex), Artemis (fox), Mira (fox), Blue (fox), Jake Thayne, Morenaga (joins mid-skirmish) · Watching: Billy
Location: Nevermore, House of the Architect workshop (the fox fort)
Outcome: Four foxes pelt Jake (mostly forehead shots); after Phill aims lower, Jake withdraws his complaint.
Tags: #coalition-of-independent-foxes #jake #vex #fox-archery
Source: compressed chapter. The single 'warning shot' to Jake's forehead earlier in the chapter is excluded (one shot, no bout).

## FIGHT-ASC-0085 — Coalition snack-theft brawl
Start: chapters/Chapter_30b_Hubris.md § Departure — "the entire Coalition abandoned dignity for one last snack-theft brawl"
End:   chapters/Chapter_30b_Hubris.md § Departure — "until Billy calmly slithered through the resulting pile and made off with the prize"
Kind: other · Who: Phill (as Vex), Artemis, Mira, Blue, Morenaga, Billy (snake), Jake (butterfly), Valdemar (fox), Villy (fox), the Wyrmgod (fox)
Location: Nevermore, House of the Architect workshop ('Home')
Outcome: Phill steals dried meat and is chased and cornered by three Primordials; Billy slips through the pile and wins the snack.
Tags: #coalition-of-independent-foxes #brawl #billy #vex
Source: compressed chapter. Borderline (chase/scuffle, called a 'brawl'); included like the chapter chase entries FIGHT-ASC-0098/FIGHT-ASC-0100. Owner call. The 'one more full-fort chase' in the naming poll is excluded (no detail).

## FIGHT-ASC-0086 — Party vs. the March of Stone — Kharast statues and the First Memorial
Start: chapters/Chapter_31_Kharast_and_the_March_of_Stone.md § Into Kharast — "Confirmation arrived mid-fight, when the First Memorial pulsed a system-wide directive"
End:   chapters/Chapter_31_Kharast_and_the_March_of_Stone.md § The Correction, and the Manual — "The Memorial finally conceded, piece by piece: it would advise, not command"
Kind: battle · Who: Phill, Mira, Young Artemis, Jake ('Flutter', butterfly), Billy, Morenaga, the marching statues, the First Memorial · Watching: Kharast defenders, screening room: Minaga, Goddess Artemis, Valdemar, Villy, the Wyrmgod
Location: Nevermore floor 'The March of Stone' — Kharast mountain city and summit
Outcome: Kharast survives; the party breaks command anchors and Phill rewrites the First Memorial to advise, not command, without destroying it.
Tags: #kharast #march-of-stone #first-memorial #party #choice
Source: compressed chapter. The battle's opening is not narrated; the chapter cuts in 'mid-fight'. Ends in negotiation rather than a kill.

## FIGHT-ASC-0087 — Party vs. hostile butterfly wave — wetland floor
Start: chapters/Chapter_32_Butterflies.md § What Eve Discovered — "It was during the ensuing wetland floor, mid-fight against a wave of hostile butterfly combatants"
End:   chapters/Chapter_32_Butterflies.md § What Eve Discovered — "Publicly, over combat, she remained flawless"
Kind: monster · Who: Phill, Mira, Young Artemis, Jake ('Flutter'), Billy, Morenaga, hostile butterfly combatants · Watching: Eve/Nevermore (private channel)
Location: Nevermore wetland floor (Lepidopteran Combat Familiarization modifier)
Outcome: Fight is background to Eve's private reaction; no outcome stated (the wetland bosses follow in Ch 33).
Tags: #wetland #butterflies #eve #party
Source: compressed chapter. Mentioned only as the setting for the Eve beat (judgement call: on-page but undescribed). The four-way butterfly archery competition in this chapter is excluded (contest against targets, not an opponent).

## FIGHT-ASC-0088 — Jake (Flutter) vs. the Sovereign of a Thousand Flights
Start: chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "Jake took the Sovereign first, solo, at his own insistence."
End:   chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "Jake won by pollen-shot misdirection, thirty-seven actions after Phill"
Kind: monster · Who: Jake Thayne ('Flutter', butterfly), the Sovereign of a Thousand Flights · Watching: Phill, Mira, Young Artemis, Billy, Morenaga, Blue and Eve (soul-space), screening room: Minaga, Valdemar, Villy, the Wyrmgod
Location: Nevermore wetland floor
Outcome: Jake feeds the boss unstable 'adversarial data' and wins by pollen-shot misdirection, as Phill predicted ("JAKE WINS").
Tags: #jake #bosserfly #adaptation #prediction
Source: compressed chapter. Told twice in the chapter: summarised in 'Three Fights, Three Lessons' and watched again from the soul-space in 'The Avatar'/'Watching Him Think' ('When the Sovereign died exactly on schedule'). Order conflict: the first section says 'first', the later sections place it after the avatar is made.

## FIGHT-ASC-0089 — Mira vs. the Veiled Monarch
Start: chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "Mira took the Veiled Monarch, treating the fight as an epistemics lecture"
End:   chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "She didn't predict where it would appear; she predicted where it"
Kind: monster · Who: Mira, the Veiled Monarch · Watching: Phill (narrating), party, Blue and Eve (soul-space)
Location: Nevermore wetland floor
Outcome: Mira uses weak shots to make the real Monarch disturb pollen, mist and water, and targets where it must become vulnerable; she wins (stated only in 'Changes').
Tags: #mira #bosserfly #illusion #epistemics
Source: compressed chapter. The kill is not narrated; the result comes from the chapter's 'Changes' list.

## FIGHT-ASC-0090 — Phill vs. the Bastion Skipper
Start: chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "Phill took the Bastion Skipper alone, narrating the entire fight to Blue"
End:   chapters/Chapter_33_Eve.md § Three Fights, Three Lessons — "When the Bastion finally abandoned broad suppression and hardened internally instead"
Kind: monster · Who: Phill, the Bastion Skipper · Watching: party (seated, listening), Blue and Eve (soul-space)
Location: Nevermore wetland floor
Outcome: Phill answers 'adaptive starvation' with 'adaptive inversion', then draws his swords to 'hit the bastard'; he wins (stated in 'Changes').
Tags: #phill #bosserfly #adaptive-starvation #hit-the-bastard
Source: compressed chapter. The kill is not narrated; the result comes from 'Changes'.

## FIGHT-ASC-0091 — Party vs. the Final Imago — wetland floor boss
Start: chapters/Chapter_34a_The_Final_Imago.md § What the Party Is — "The Final Imago had no fixed combat identity and no fixed target hierarchy."
End:   chapters/Chapter_34a_The_Final_Imago.md § What the Party Is — "A coordinated final volley — Morenaga's lattice, Billy's blast making the shift expensive"
Kind: monster · Who: Phill, Mira, Young Artemis, Jake ('Flutter'), Billy, Morenaga, Blue, the Final Imago · Watching: Eve (soul-space), screening room: Minaga, Valdemar, Villy, the Wyrmgod
Location: Nevermore wetland floor — boss basin
Outcome: The Imago can't find 'the party' as one thing; its model drops to 17% and a final volley shatters it.
Tags: #final-imago #floor-boss #party #cooperation
Source: compressed chapter. Ch 33 ends as the party turns to face the Imago; the fight itself is in Ch 34a.

## FIGHT-ASC-0092 — Young Artemis vs. the Mirror Without Reflection
Start: chapters/Chapter_34a_The_Final_Imago.md § The Mirror Without Reflection — "Young Artemis went first, at her own insistence"
End:   chapters/Chapter_34a_The_Final_Imago.md § The Mirror Without Reflection — "She conceded rather than lose real resources to a fight she couldn't yet solve"
Kind: trial · Who: Young Artemis, the Mirror Without Reflection · Watching: party, Eve (soul-space)
Location: Nevermore arena floor (suspended walkways)
Outcome: The Mirror counters her intent before she commits; she concedes.
Tags: #mirror-without-reflection #young-artemis #intent-reading #concession
Source: compressed chapter.

## FIGHT-ASC-0093 — Jake (Flutter) vs. the Mirror Without Reflection
Start: chapters/Chapter_34a_The_Final_Imago.md § The Mirror Without Reflection — "Jake went next — instinct against thought-reading"
End:   chapters/Chapter_34a_The_Final_Imago.md § The Mirror Without Reflection — "Jake conceded when the stat gap made further testing not worth the cost"
Kind: trial · Who: Jake Thayne ('Flutter', butterfly), the Mirror Without Reflection · Watching: party, Eve (soul-space)
Location: Nevermore arena floor (suspended walkways)
Outcome: Jake finds two cracks (near-thoughtless Hubris shots; it can't copy his Bloodline) but concedes.
Tags: #mirror-without-reflection #jake #hubris #bloodline
Source: compressed chapter.

## FIGHT-ASC-0094 — Phill vs. the Mirror Without Reflection
Start: chapters/Chapter_34a_The_Final_Imago.md § Phill's Answer — "Phill went last, and told no one his plan"
End:   chapters/Chapter_34a_The_Final_Imago.md § Phill's Answer — "Phill closed the bind, took its weapon arm, and drove Desolation home beneath its sternum."
Kind: trial · Who: Phill, the Mirror Without Reflection · Watching: party, Eve (soul-space), screening room: Valdemar, Minaga, the Wyrmgod
Location: Nevermore arena floor (suspended walkways)
Outcome: Phill floods it with genuine intent branches, then commits to one honest attack it has learned to distrust, and kills it.
Tags: #mirror-without-reflection #phill #hit-the-bastard #intent-reading
Source: compressed chapter.

## FIGHT-ASC-0095 — Young Artemis vs. the False Hydra — first sighting
Start: chapters/Chapter_35b_The_Pilgrims_Road.md § North Watch — "The first true confirmation arrived violently."
End:   chapters/Chapter_35b_The_Pilgrims_Road.md § North Watch — "I shot something. I don't know what. But I shot something."
Kind: monster · Who: Young Artemis, the False Hydra (one head) · Watching: Phill, Mira, Billy, Morenaga, Jake ('Flutter')
Location: Nevermore floor 'The Pilgrim's Road' — North Watch
Outcome: She shoots the head on instinct; its song erases the memory, leaving only an arrow and blood on the rooftop.
Tags: #false-hydra #north-watch #young-artemis #memory
Source: compressed chapter. A one-shot clash, kept as a separate bout from the main fight (judgement call).

## FIGHT-ASC-0096 — Phill (deafened) vs. the False Hydra — isolation test
Start: chapters/Chapter_35b_The_Pilgrims_Road.md § North Watch — "They found the pattern's edges by direct experiment."
End:   chapters/Chapter_35b_The_Pilgrims_Road.md § North Watch — "He struck it twice, drew blood twice, and forgot the entire exchange"
Kind: monster · Who: Phill, the False Hydra · Watching: Mira (verifier)
Location: Nevermore floor 'The Pilgrim's Road' — North Watch
Outcome: Deafened, Phill sees the monster, strikes it twice and draws blood, then forgets once sound returns; Mira confirms it from his protocol sheet.
Tags: #false-hydra #north-watch #phill #auditory-isolation
Source: compressed chapter. A deliberate experiment against a hostile monster (could be kind 'test').

## FIGHT-ASC-0097 — Party vs. the Nevermore-enhanced False Hydra of North Watch
Start: chapters/Chapter_35b_The_Pilgrims_Road.md § Deaf, and Nine-Headed — "Deafened, the party finally saw the whole thing at once"
End:   chapters/Chapter_36_The_False_Hydra.md § Extreme Prejudice — "The last fragment cracked. He put his boot through it."
Kind: monster · Who: Phill, Mira, Young Artemis, Billy, Morenaga, Jake ('Flutter'), Blue (soul-space), Eve (soul-space), Vex (Phill's soul-space fox), the Archive Rabbit, the False Hydra · Watching: North Watch townsfolk (Mara and others)
Location: Nevermore floor 'The Pilgrim's Road' — North Watch (town square, tunnels, cavern under the bell tower)
Outcome: The Hydra is slain after Phase II's forged memories (incl. a fake Phill–Eve relationship) are debunked; System bonus evaluation: "Extreme prejudice".
Tags: #false-hydra #north-watch #memory #eve #extreme-prejudice
Source: compressed chapter. One continuous encounter that spans Ch 35b (Phase I, ending as the song stops) and Ch 36 (Phase II through the kill). No transcript source was found for Ch 29–36.

## FIGHT-ASC-0098 — Jake vs. Phill, "Flappy" flight-training chase
Start: chapters/Chapter_37_The_Idiots.md § Flappy — "What followed was a genuine training exercise disguised as a chase."
End:   chapters/Chapter_37_The_Idiots.md § Stride Unbound — "Phill deferred the allocation and went back to Stride, because Jake"
Kind: other · Who: Phill, Jake (winged) · Watching: Mira, Blue, Young Artemis, Billy, Morenaga, Eve (soul-space), Vex (soul-space), Villy, Goddess Artemis, Valdemar, Minaga, the Wyrmgod
Location: Nevermore, the Skybound Marches floor (open sky between islands)
Recorded by: Nevermore screening-room feed, watched live
Outcome: No winner: the chase evolves Jake's [Wings of the Malefic Viper], and Phill's Stride starts to lose its exclusive dependence on Shadow.
Tags: #jake #flappy #wings-of-the-malefic-viper #stride #chase
Source: compressed chapter; a chase/flight-training exercise, kind other.

## FIGHT-ASC-0099 — Phill vs. Jake, tattoo wager finale
Start: chapters/Chapter_42a_Sylphie.md § Seventy-Five Percent — "Jake had adapted. That was the problem."
End:   chapters/Chapter_42a_Sylphie.md § Seventy-Five Percent — "Billy delivered the number without ceremony:"
Kind: other · Who: Phill, Jake · Watching: Mira, Blue, Billy, Morenaga, Young Artemis, Villy, Minaga, Valdemar, Goddess Artemis, the Wyrmgod, Aeon Clok
Location: Nevermore City, Floor 75
Recorded by: Nevermore screening-room feed, watched live
Outcome: Phill wins the tattoo wager: his sincere final piece takes Jake's coverage to about 81%, past the 75% mark.
Tags: #jake #tattoo-wager #pink #chibi-tattoos #bffs
Source: compressed chapter; a tattoo wager contest, kind other.

## FIGHT-ASC-0100 — Vex vs. wolf-Artemis, restaurant chase-and-tackle
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0119 — "*i chase after her, taking advantage of my comfort in the form"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0124 — "Artemis pins you gently with one foreleg across your chest."
Chapter: chapters/Chapter_47_Forehead_Tok.md § The Chase — "Wolf-Artemis gave a low playful wuff, darted forward in a feint"
     to: chapters/Chapter_47_Forehead_Tok.md § The Chase — "The chase escalated — feints chained into feints, false openings"
Kind: spar · Who: Vex (Phill in fox form), Goddess Artemis (wolf form) · Watching: Jake, Mira (fox form), Blue, Billy, Morenaga, Sylphie, Aeon Clok, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex wins the first exchange with a flying tackle; after a long escalation Artemis catches and pins him for real: "Good hunt."
Tags: #vex #wolf-artemis #badum #fox-form #chase
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0101 — Vex vs. fox-Mira & wolf-Artemis
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0136 — "Fox-Mira launches directly at you."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0140 — "Jake goes over sideways with the chair."
Chapter: chapters/Chapter_47_Forehead_Tok.md § Petting Coach — "Fox-Mira bowed, yipped a challenge, and launched at Vex directly."
     to: chapters/Chapter_47_Forehead_Tok.md § Petting Coach — "Goal three required routing both hunters toward Jake's chair"
Kind: spar · Who: Vex (Phill in fox form), Mira (fox form), Goddess Artemis (wolf form) · Watching: Jake, Blue, Billy, Morenaga, Sylphie, Aeon Clok, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex stays uncaught, makes fox and wolf crash into each other, then routes both into Jake's chair and knocks him over.
Tags: #vex #fox-mira #wolf-artemis #jakes-chair
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0102 — Vex vs. Jake, fox-archery forehead toks
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0142 — "Jake sees the grin first."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0148 — "And three hunters completely ignore him."
Chapter: chapters/Chapter_47_Forehead_Tok.md § Petting Coach — "Jake, deeply offended, declared a new goal of his own: catch the fox."
     to: chapters/Chapter_47_Forehead_Tok.md § Relational Arrows — "A single arrow chained through three separate connections in sequence"
Kind: spar · Who: Vex (Phill in fox form), Jake, Mira (fox form), Goddess Artemis (wolf form) · Watching: Blue, Billy, Morenaga, Sylphie, Aeon Clok, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex lands repeated forehead toks on Jake (five by Billy's count) and develops relational movement and relational arrows.
Tags: #vex #jake #forehead-tok #fox-archery #relational-arrows
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Fox/wolf archery lessons and further toks on Jake continue 0149-0156.) Chapter: compressed chapter. Retcon RC-21 (Phill's ruling 2026-09-28): where this chapter names Sacred [Stride Through Connected Paths] or shows Stride evolving into it, that is non-canon; Stride stays Divine [Stride Along the Paths Between] and the relational movement is an application of it.

## FIGHT-ASC-0103 — Mira, Artemis & Vex vs. Jake, three-on-one hunt
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0157 — "(jake considers the situation. He is a hunter, famously talented"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0158 — "He slowly lifts both hands."
Chapter: chapters/Chapter_47_Forehead_Tok.md § The Hunted Becomes the Hunter, Briefly — "Jake, a famously talented hunter, one of the best of the current era"
     to: chapters/Chapter_47_Forehead_Tok.md § The Hunted Becomes the Hunter, Briefly — "Cornered, surrounded, three bows raised, Jake raised both hands"
Kind: spar · Who: Jake, Mira (fox form), Goddess Artemis (wolf form), Vex (Phill in fox form) · Watching: Blue, Billy, Morenaga, Sylphie, Aeon Clok, Villy
Location: Nevermore, sixteenth city floor restaurant and a low wall outside
Outcome: The three hunters corner Jake past a low wall; he raises both hands and points them at the spectators instead.
Tags: #jake #three-on-one #vex #hunt
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0104 — The Tic-Tok Incident, Vex & co. vs. Aeon
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0159 — "(Aeon suddenly gets a very bad feeling)"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0162 — "Aeon: “I gave a True Blessing to a menace.”"
Chapter: chapters/Chapter_48_The_Tic_Tok_Incident.md § Prime Target — "Aeon Clok stopped smiling the instant he understood where three armed hunters"
     to: chapters/Chapter_48_The_Tic_Tok_Incident.md § The Hunter's Answer — "Aeon started laughing — he had time to, because he understood"
Kind: other · Who: Vex (Phill in fox form), Mira (fox form), Goddess Artemis (wolf form), Aeon Clok · Watching: Jake, Blue, Billy, Morenaga, Sylphie, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex toks Aeon twice (the Tic-Tok Incident), Aeon reverses the arrow back onto Vex, and Vex returns it through the Chosen connection via a new Bloodline adaptation.
Tags: #aeon-clok #tic-tok-incident #hunters-answer #clocky #vex
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter; a prank fight, kind other.

## FIGHT-ASC-0105 — Vex vs. Jake, retaken shot & catch severance
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0163 — "(Aeon considers things for a long moment."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0172 — "Because now there is a second fascinating relationship in the room:"
Chapter: chapters/Chapter_48_The_Tic_Tok_Incident.md § Enter Continuity Here, Exit There — "Aiming at Jake, Vex refined the technique one final time."
     to: chapters/Chapter_48_The_Tic_Tok_Incident.md § Sever the Consequence, Not the Event — "Vex reached for the arrow's own historical self-connection and exited"
Kind: test · Who: Vex (Phill in fox form), Jake · Watching: Aeon Clok, Mira (fox form), Goddess Artemis (wolf form), Blue, Billy, Morenaga, Sylphie, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex re-enters the arrow's own continuity to tok Jake on the nose, then severs Jake's catch from its authority so the caught arrow escapes his hand.
Tags: #vex #jake #historical-continuity #catch-severance
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Boundary between FIGHT-ASC-0104 and FIGHT-ASC-0105 drawn at Aeon's reversal (0163).) Chapter: compressed chapter.

## FIGHT-ASC-0106 — Aeon vs. Jake, Phill shielding
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0178 — "The faint temporal distortion around Aeon sharpens."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0182 — "The temporal shimmer around Jake fades as Aeon lets the latest experiment end."
Chapter: chapters/Chapter_48_The_Tic_Tok_Incident.md § "Erm, Phill, Can You Sever the Consequences of What I Just Said?" — "Aeon, testing precisely that distinction, raised a hand and delivered"
     to: chapters/Chapter_48_The_Tic_Tok_Incident.md § Reflecting the Ping — "Jake's world snapped back into sync. Aeon's did not."
Kind: other · Who: Aeon Clok, Jake, Vex (Phill in fox form, shielding) · Watching: Villy, Goddess Artemis (wolf form), Mira (fox form), Blue, Billy, Morenaga, Sylphie
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex neutralizes each of Aeon's retaliations on Jake by directional severance, then flips Aeon's perceptual-delay effect back onto Aeon himself.
Tags: #aeon-clok #directional-severance #directional-authority #jake
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter; kind other (Phill shields Jake from Aeon's retaliation).

## FIGHT-ASC-0107 — Jake vs. Vex, punch-inversion test
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0192 — "Just enough to make it clear he's about to test the stupidest possible interpretation"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0192 — "Jake: “That felt like punching myself.”"
Chapter: chapters/Chapter_49a_Distributed_Sensory_Network.md § Tank — "Jake, testing the simplest possible interpretation of the idea, proposed"
     to: chapters/Chapter_49a_Distributed_Sensory_Network.md § Tank — "The testing escalated with Jake's full enthusiasm, because he was Jake"
Kind: test · Who: Jake, Vex (Phill in fox form) · Watching: Aeon Clok, Goddess Artemis (wolf form), Mira (fox form), Blue, Billy, Morenaga, Sylphie, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex inverts the recipient of each of Jake's strikes, so Jake's own punches and taps land their force on Jake.
Tags: #jake #vex #force-inversion #tank
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0108 — Wolf-Artemis vs. Vex, swipe-inversion test
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0192 — "Artemis steps forward in wolf form."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0192 — "She changes her center of mass before the consequence fully resolves."
Chapter: chapters/Chapter_49a_Distributed_Sensory_Network.md § Tank — "Artemis wanted something harder — whether the inversion could preserve"
     to: chapters/Chapter_49a_Distributed_Sensory_Network.md § Tank — ""You reflected the consequence. I used it.""
Kind: test · Who: Goddess Artemis (wolf form), Vex (Phill in fox form) · Watching: Jake, Aeon Clok, Mira (fox form), Blue, Billy, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: The first inverted swipe throws Artemis's foreleg sideways; by the third she absorbs the returned force into her next step.
Tags: #wolf-artemis #vex #force-inversion #tank
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0109 — Jake vs. Vex, bank-shot kick routed to Villy
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0194 — "The next kick comes in."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0103-0202.md msg 0194 — "Villy: “You used my Chosen as a conceptual bank shot.”"
Chapter: chapters/Chapter_49a_Distributed_Sensory_Network.md § The Bank Shot — "Testing kicks, Vex tried something new: instead of letting a flipped"
     to: chapters/Chapter_49a_Distributed_Sensory_Network.md § The Bank Shot — "Villy, delighted, immediately wanted to know whether it went both ways"
Kind: test · Who: Jake, Vex (Phill in fox form), Villy (unwitting recipient) · Watching: Aeon Clok, Goddess Artemis (wolf form), Mira (fox form), Blue, Billy, Morenaga, Sylphie
Location: Nevermore, sixteenth city floor restaurant
Outcome: Vex reflects Jake's kick and routes it onward through Jake's Chosen bond, so it lands as a small shove on Villy across the room.
Tags: #bank-shot #villy #jake #vex #consequence-routing
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0110 — Jake shoots Phill, arrow-inversion series
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0219 — "Also jake. Shoot me with an arrow"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0220 — "Jake's bow gets hit by his own arrow."
Chapter: chapters/Chapter_49b_Distributed_Sensory_Network.md § Shoot Me With an Arrow — "Phill turned to Jake. "Also — shoot me with an arrow.""
     to: chapters/Chapter_49b_Distributed_Sensory_Network.md § Shoot Me With an Arrow — "Phill varied the timing deliberately from there — immediate reversal"
Kind: test · Who: Jake, Phill · Watching: Aeon Clok, Goddess Artemis (wolf form), Mira, Blue, Billy, Morenaga, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Phill reverses Jake's arrows at varying points of flight, stacks the reversal with catch-severance, and at the earliest timing makes Jake's arrow strike his own bow.
Tags: #jake #arrow-inversion #directional-authority #shoot-me-with-an-arrow
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0111 — Jake vs. Phill, target-redirect tug-of-war
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0222 — "“Change targets after release.”"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0222 — "“Flipping the target doesn't steal control.”"
Chapter: chapters/Chapter_49b_Distributed_Sensory_Network.md § Changing Targets, Retaining Control — "Jake proposed the next test himself: what if he changed the arrow's target"
     to: chapters/Chapter_49b_Distributed_Sensory_Network.md § Changing Targets, Retaining Control — "A third round turned into an outright tug-of-war"
Kind: test · Who: Jake, Phill · Watching: Aeon Clok, Goddess Artemis (wolf form), Mira, Blue, Billy, Morenaga, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Flipping the target does not steal Jake's control; their tug-of-war zigzags the arrow until it drops to the floor.
Tags: #jake #target-redirect #tug-of-war #control
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0112 — Phill vs. Jake's bow, designation severance
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0222 — "“What happens if I stop the bow from launching it?”"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0222 — "Then falls vertically at Jake’s feet."
Chapter: chapters/Chapter_49b_Distributed_Sensory_Network.md § String, Force, and What Makes an Arrow an Arrow — "Next: could he stop the bow from ever launching the arrow"
     to: chapters/Chapter_49b_Distributed_Sensory_Network.md § String, Force, and What Makes an Arrow an Arrow — "The deepest test, targeting *this object → arrow as a Record-supported"
Kind: test · Who: Phill, Jake · Watching: Aeon Clok, Goddess Artemis (wolf form), Mira, Blue, Billy, Morenaga, Villy
Location: Nevermore, sixteenth city floor restaurant
Outcome: Phill dry-fires Jake's bow by severing the string-to-arrow transfer, then cuts the arrow's Record-supported category so Jake's arrow-specific augmentation fails to attach.
Tags: #jake #designation #severance #arrow-identity
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter.

## FIGHT-ASC-0113 — "DNS-poisoned" archery tests
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0222 — "“What makes this an arrow?”"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0226 — "The arrow is not a bow."
Chapter: chapters/Chapter_50_DNS-Poisoned_Archery.md § The Arrow That Wasn't — "He pointed at the arrow in Jake's hand."
     to: chapters/Chapter_50_DNS-Poisoned_Archery.md § The Arrow That Wasn't — "Artemis pushed one final variant — could the bow satisfy"
Kind: test · Who: Phill, Jake · Watching: Aeon Clok, Artemis, Mira, Blue, Billy, Villy
Location: Nevermore, a café/training patio
Outcome: Phill redirects Jake's skill-validation lookups ("DNS-poisoned my archery"), finding that validation, recipient and effect components can be routed separately.
Tags: #jake #dns-poisoned #skill-validation #component-routing
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter. The chapter header lists 'Young Artemis' as the Artemis present.

## FIGHT-ASC-0114 — Phill punches Jake, armor misdirection
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0227 — "*after a bit, more training, I have another idea. Armour."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0228 — "The armour does exactly what armour should."
Chapter: chapters/Chapter_50_DNS-Poisoned_Archery.md § The Punch and the Breeze — ""Hey Jake, let me punch you.""
     to: chapters/Chapter_50_DNS-Poisoned_Archery.md § The Punch and the Breeze — "Artemis offered a sharper distinction: could Phill make the armor"
Kind: test · Who: Phill, Jake · Watching: Aeon Clok, Artemis, Mira, Blue, Billy, Villy
Location: Nevermore, a café/training patio
Outcome: By rerouting the armor's protective check and then its protect-Jake function, Phill makes Jake's plate protect itself and Jake gets pushed back a step.
Tags: #jake #armor-misdirection #directional-authority #punch
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter. The chapter header lists 'Young Artemis' as the Artemis present.

## FIGHT-ASC-0115 — Phill punches Jake, counterforce routing
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0229 — "*then another idea hits. Punch -> armour -> distribute force through armour."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0230 — "Jake shoots backward.Not violently enough"
Chapter: chapters/Chapter_50_DNS-Poisoned_Archery.md § Weaponizing His Own Armor — "Phill punched Jake's chestplate again, this time letting the armor"
     to: chapters/Chapter_50_DNS-Poisoned_Archery.md § Weaponizing His Own Armor — "BOOM. Jake launched several metres backward, caught midair by Artemis"
Kind: test · Who: Phill, Jake · Watching: Aeon Clok, Artemis, Mira, Blue, Billy, Villy
Location: Nevermore, a café/training patio
Outcome: Phill turns the armor's defensive counterforce into Jake alongside the punch, launching him several metres; Artemis catches him in midair.
Tags: #jake #counterforce #my-armour-just-hit-me #reaction-reversal
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter. The chapter header lists 'Young Artemis' as the Artemis present.

## FIGHT-ASC-0116 — Phill vs. Jake, arena round one ("the Flywheel")
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0234 — "The arena gives a soft tone."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0236 — "Jake leaves the ground."
Chapter: chapters/Chapter_51_The_Hunt_Takes_What_Is_Returned.md § The First Exchange — "Jake fired instantly — not one arrow, three, on different trajectories"
     to: chapters/Chapter_51_The_Hunt_Takes_What_Is_Returned.md § The Flywheel — "BOOOOM. Jake left the ground, twisted midair, landed feet-first"
Also told: chapters/Chapter_52a_Textile_Casualties.md § Full Commitment — "Phill marked him — [Mark of the Relentless Hunter], the relationship"
       to: chapters/Chapter_52a_Textile_Casualties.md § Full Commitment — "BOOOOM. Jake left the ground, twisted, landed, skidded"
Kind: spar · Who: Phill, Jake · Watching: Mira, Blue, Billy, Villy, Aeon Clok, Goddess Artemis (wolf form)
Location: Nevermore sparring arena
Outcome: Phill stores every hit in a momentum circuit and releases it as one palm strike that launches Jake across the arena onto one knee; the spar continues.
Tags: #jake #flywheel #the-hunt-takes-what-is-returned #arena-spar
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Also retold in 52a.) Chapter: compressed chapter. Retcon RC-21 (Phill's ruling 2026-09-28): where this chapter names Sacred [Stride Through Connected Paths] or shows Stride evolving into it, that is non-canon; Stride stays Divine [Stride Along the Paths Between] and the relational movement is an application of it. The chapter header lists 'Young Artemis', but the text shows Goddess Artemis in wolf form (Jake's girlfriend, tail and claws). Also told in chapters/Chapter_52a_Textile_Casualties.md: compressed chapter. This is a retelling of FIGHT-ASC-0116 (the same arena round one, told again in Ch 52a's 'Full Commitment'). Retcon RC-21 (Phill's ruling 2026-09-28): where this chapter names Sacred [Stride Through Connected Paths] or shows Stride evolving into it, that is non-canon; Stride stays Divine [Stride Along the Paths Between] and the relational movement is an application of it.

## FIGHT-ASC-0117 — Phill vs. Jake, arena round two ("Textile Casualties")
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0237 — "Okay. Let's see what I can actually do."
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0203-0304.md msg 0258 — "He taps the sword lightly with one finger."
Chapter: chapters/Chapter_52a_Textile_Casualties.md § The Wolf in the Audience — "Phill saw an opening and took it without hesitation — converting a dodged punch"
     to: chapters/Chapter_52b_Textile_Casualties.md § Artemis-Echo: Jake — "Jake tapped the sword lightly with one finger."
Kind: spar · Who: Phill, Jake · Watching: Goddess Artemis (wolf form), Mira, Blue, Billy, Villy, Aeon Clok
Location: Nevermore sparring arena
Outcome: Jake's shirt is destroyed piece by piece; Phill replays Artemis's real call of "Jake", drops him to one knee with a sword at his throat, and Jake concedes the exchange.
Tags: #jake #textile-casualties #artemis-echo #historical-continuity #arena-spar
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter; spans Ch 52a → Ch 52b. Retcon RC-21 (Phill's ruling 2026-09-28): where this chapter names Sacred [Stride Through Connected Paths] or shows Stride evolving into it, that is non-canon; Stride stays Divine [Stride Along the Paths Between] and the relational movement is an application of it. The chapter header lists 'Young Artemis', but the text shows Goddess Artemis in wolf form (Jake's girlfriend, tail and claws).

## FIGHT-ASC-0118 — Phill vs. Young Artemis, first-date archery wager (owner call)
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0435 — "I can make you swear in other ways"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0458 — "One boot comes off."
Chapter: chapters/Chapter_56b_The_Fainting_Incident.md § Wagers — "That set the tone for what followed: a real archery duel laced with real flirting."
     to: chapters/Chapter_56b_The_Fainting_Incident.md § Wagers — "She surrendered her boots with theatrical, affectionate resignation"
Kind: other · Who: Phill, Young Artemis
Location: An archery range in the woods outside Nevermore
Outcome: The wagers go Phill's way: he wins the execution-match and the borrowed-bow knot shot, and Young Artemis surrenders her boots.
Tags: #young-artemis #first-date #archery-wager #flirting
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Owner judgement call (contest, not combat), as for FIGHT-ASC-0118.) Chapter: compressed chapter; owner call: archery contest, kind other. As written, the text has her surrender her boots after both the shirt-staked wager and the final belt-staked wager.

## FIGHT-ASC-0119 — Phill vs. Young Artemis, moving-target wager (owner call)
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0461 — "You shoot first *i grin, preparing to transform into Vex"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0464 — "Then down at her own belt."
Chapter: chapters/Chapter_57_Art.md § Mistress of the Hunt — "She led him barefoot through the grass to a cluster of trees"
     to: chapters/Chapter_57_Art.md § Two Seconds Late — "She surrendered her belt with theatrical resignation"
Kind: other · Who: Phill, Young Artemis
Location: An archery range in the woods outside Nevermore (hanging-disk targets in a cluster of trees)
Outcome: Phill wins: his split, two-second-delayed vision defeats her distraction, he hits the third disk dead center, and she surrenders her belt.
Tags: #young-artemis #vex #two-seconds-late #archery-wager
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Owner judgement call.) Chapter: compressed chapter; owner call: archery contest, kind other.

## FIGHT-ASC-0120 — Phill vs. Young Artemis, arrow-catch challenge (owner call)
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0466 — "“You catch it before it touches the ground.”"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0407-0507.md msg 0468 — "You catch the shaft less than a handspan from the ground."
Chapter: chapters/Chapter_57_Art.md § Catch It — "The next challenge had no skills, no sensory tricks, no Bloodline cleverness allowed at all"
     to: chapters/Chapter_57_Art.md § Catch It — "His hand moved, fast and clean, catching the shaft a handspan from the ground"
Kind: other · Who: Phill, Young Artemis
Location: An archery range in the woods outside Nevermore
Outcome: Phill catches her released arrow a handspan from the ground without breaking eye contact and wins the challenge.
Tags: #young-artemis #arrow-catch #archery-wager #connection-sense
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal). Owner judgement call.) Chapter: compressed chapter; owner call: archery contest, kind other.

## FIGHT-ASC-0121 — Phill vs. Jake, Arena 7-C duel (recorded)
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-006_messages-0508-0609.md msg 0573 — "The chief healer looks between the two of you one last time"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-006_messages-0508-0609.md msg 0595 — "The chief healer immediately shouts:“GOOD. MATCH OVER."
Chapter: chapters/Chapter_59_Wake_the_Fuck_Up.md § Begin — "The chief healer raised one hand."
     to: chapters/Chapter_60_The_Half-Second_Lie.md § You Win — "The chief healer shouted the match over immediately, and Phill released him."
Kind: duel · Who: Phill, Jake · Watching: Goddess Artemis, Villy, the chief healer, Nevermore medical team
Location: Nevermore, Arena 7-C (reinforced high-grade challenge arena)
Recorded by: arena footage, replayed with Villy's play-by-play in Ch. 61a–61b
Outcome: Phill wins with a symmetrical half-second sensory delay: Jake ends disarmed and kneeling with a blade at his throat and says "…You win."
Tags: #jake #arena-7-c #sensory-manipulation #half-second-lie #wake-the-fuck-up
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter; spans Ch 59 → Ch 60.

## FIGHT-ASC-0122 — Aeon Clok vs. Mirror Boss, blind prediction test
Start: TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-008_messages-0710-0811.md msg 0741 — "The mirror is copying form, timing tendencies, decision structure"
End:   TX-ROOT-20260927-001 canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-008_messages-0710-0811.md msg 0757 — "Then the entire construct fractures into silver-grey temporal residue"
Chapter: chapters/Chapter_66a_The_Mirror_and_the_Watchmaker.md § The Commentary — "The Mirror Boss opened by copying Aeon's form and timing tendencies"
     to: chapters/Chapter_66a_The_Mirror_and_the_Watchmaker.md § The Final Lesson — "The construct flickered twice, then fractured into silver-grey temporal residue."
Kind: monster · Who: Aeon Clok, the Mirror Boss · Watching: Phill, Villy, Jake, Goddess Artemis, Mira, Art, Eve, Billy, Blue
Location: Nevermore arena, watched from the sleepover
Recorded by: live arena feed watched at the sleepover (Villy commentating)
Outcome: Aeon wins: he refuses the Mirror's single enforced progression, catches its hand, and the construct fractures into temporal residue.
Tags: #aeon-clok #mirror-boss #sealed-prediction #second-tuesday #villy-commentary
Source: Replay from the transcript (Pre-fork shared history (New Canon export, retold in chapters) -> ASC. Message numbers count `## USER`/`## ASSISTANT` blocks (the manifest's retained-visible-message ordinal).) Chapter: compressed chapter; the fight is watched on a live arena feed, with the commentary, 'second Tuesday' and redaction scenes interleaved.

## FIGHT-ASC-0123 — Phill vs. peak-C Sim-Jake, bespoke Eve encounter
Start: TX-ROOT-20261020-001 canons/ROOT/transcripts/sessions/2026-10-20/TX-ROOT-20261020-001/shard-002_messages-0101-0206.md msg 0166 — "Eve: “Encounter active.”"
End:   TX-ROOT-20261020-001 canons/ROOT/transcripts/sessions/2026-10-20/TX-ROOT-20261020-001/shard-002_messages-0101-0206.md msg 0170 — "Eve: “Encounter concluded.”"
Kind: duel · Who: Phill, Sim-Jake (peak-C extrapolation) · Watching: Jake, Mira, Art, Eve, Villy
Location: Eve-built ruined city at night (Nevermore)
Recorded by: Eve projection to spectators
Outcome: With empathy suppressed, Phill severs Sim-Jake's Bloodline integration, then his sight-to-processing link, and kills him with an arrow under the jaw.
Tags: #sim-jake #eve #severance #empathy
Source: Raw transcript (sealed ROOT live spool Part 1, `TX-ROOT-20261020-001`). Sits between CP-20261002-002 and CP-20261002-003, i.e. before the ASCENDANT fork at CP-20261002-004 -> pre-fork, ASC; the ASC timeline (04_Timeline.md) carries it. Not in chapters 1-72. Aftermath (empathy restored, The Hunter's Answer) follows to ~msg 0180.

## FIGHT-ASC-0124 — Phill vs. Valdemar — 512-thread unarmed training spar (week-long)
Start: TX-ASC-20261007-001 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-001/shard-001_messages-0001-0092.md msg 0024 — "Valdemar crossed the distance with the same brutal economy"
End:   TX-ASC-20261007-001 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-001/shard-001_messages-0001-0092.md msg 0070 — "Phill caught Valdemar cleanly across the jaw."
Kind: spar · Who: Phill, Valdemar · Watching: Jake, Villy, Aeon, Eve (via the Nevermore weave)
Location: Nevermore, testing chamber
Outcome: No winner: after over a week of no-skill sparring Phill learns to fight coherently with 512 threads, lands real hits, and Valdemar ends it delighted and moves to the next lesson.
Tags: #valdemar #training #parallel-threads #unarmed #nevermore
Source: Package has no '## Message' headings: message numbers are retained USER:/ASSISTANT: block ordinals (manifest messages_start/end), under '## Batch — … source turns' headings. Assistant messages are single long lines, so quotes are exact substrings inside the stated block. One continuous bout from msg 0024 (first exchange; Phill's palm strike is 0025–0026) through 0070; days pass inside it (0037–0038). Soul-space combat models of Mira, Art, Artemis, 82 Jakes and 19 Villys run inside Phill's head during the spar (0046–0064); they are simulations, not separate on-page bouts. Valdemar's next-lesson setup is 0072.

## FIGHT-ASC-0125 — Phill vs. Jake — three-objective drill into extended spar (Derek, tarp, mana circle)
Start: TX-ASC-20261007-001 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-001/shard-001_messages-0001-0092.md msg 0074 — "Valdemar raised one hand.Valdemar: “Begin.”"
End:   TX-ASC-20261007-001 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-001/shard-002_messages-0093-0182.md msg 0144 — "Jake went completely limp."
Kind: spar · Who: Phill, Jake · Watching: Valdemar (officiating), Villy, Aeon, Eve (via the Nevermore weave)
Location: Nevermore, reshaped testing chamber (pedestal, cup, marked doorway)
Recorded by: Valdemar recorded it; replayed with director's commentary in TX-ASC-20261007-002 msg 0094 (that replay says the exact turn-level export was not accessible, so it is not an exact replay)
Outcome: Phill wins: he takes the cup and token in the opening exchange and holds the line, then ends the spar by knocking Jake unconscious with a mana-driven strike to the temple. Valdemar: "You still won."
Tags: #jake #valdemar #derek #tarp #training
Source: Package has no '## Message' headings: message numbers are retained USER:/ASSISTANT: block ordinals (manifest messages_start/end), under '## Batch — … source turns' headings. Assistant messages are single long lines, so quotes are exact substrings inside the stated block. Treated as one bout: Valdemar's no-skills/no-weapons drill (Jake must cross the line, break the cup or keep the token) flows into open sparring with no reset. Beats: step on Jake's punch for cup and token (0081–0082), Derek seat (0084), Derek shockwave trip (0094), Not-Derek (0098), chair-leg tok (0100), tarp sweep (0102), Vex-frame kick (0104), mana-circle 'come take it' stretch (0115–0133), knockout (0143–0144). Shards 001→002 (crosses at msg 0092/0093). Valdemar's critique is 0146.

## FIGHT-ASC-0126 — Phill vs. Mira, Art & Artemis — affectionate 3v1 spar (kisses and cuddles only)
Start: TX-ASC-20261007-002 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-002/shard-001_messages-0001-0094.md msg 0072 — "Phill smiled.Then he stepped."
End:   TX-ASC-20261007-002 canons/ASCENDANT/transcripts/sessions/2026-10-07/TX-ASC-20261007-002/shard-001_messages-0001-0094.md msg 0074 — "the fight simply dissolved into four people tangled together on the floor"
Kind: spar · Who: Phill, Mira, Art, Artemis
Location: Not stated (where Phill finds his partners after Villy's alchemy lab)
Outcome: No winner: Phill lands kisses with his new style until the three adapt and pin him, then he pulls all three into a cuddle pile ("Victory." "Whose?" "Yes.").
Tags: #mira #art #artemis #affectionate-spar #three-on-one
Source: Package has no '## Message' headings: message numbers are retained USER:/ASSISTANT: block ordinals (manifest messages_start/end), under '## Batch — … source turns' headings. Assistant messages are single long lines, so quotes are exact substrings inside the stated block. Rules set in 0070 (no strikes or painful holds; win = pinned under sufficient affection). Borderline: a combat-like spar with affectionate attacks only; included as a spar. Package uses straight double quotes in this section.

## FIGHT-ASC-0127 — Phill vs. Villy's Domain — consented forced-entry breach and persistence test
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-003_turns-0100-0150.md msg 0252 — "Phill tried again.This time the Stride wasn"
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-003_turns-0100-0150.md msg 0288 — "At the inn, space beside the table acquired a Phill."
Kind: test · Who: Phill, Villy (his Domain) · Watching: Aeon, Jake, Valdemar, Mira, Art, Artemis (at the inn; cannot see inside, Villy relays)
Location: Nevermore inn → inside Villy's (the Malefic Viper's) Domain
Outcome: Phill breaches the Domain (Villy consents to the attempt, not the success), survives hours inside while it keeps trying to evict him, then leaves under his own power.
Tags: #villy #domain #breach #stride #test
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Msg 0248 (turn 0123) is a failed passive-boundary step-in; Villy consents to a genuine forced attempt in 0250 (t0124). The Domain is opaque to everyone except Villy (0259 OOC, t0129). The earlier step OUT of Aeon's Domain (0235–0238, t0117–0118) met no active opposition (Aeon neither helped nor stopped him), so it is excluded as a non-contest.

## FIGHT-ASC-0128 — Phill vs. Artemis's Divine Realm — hostile breach, persistence and 'foundations'
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-004_turns-0151-0200.md msg 0396 — "Phill approached it the same way he had Villy"
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-005_turns-0201-0250.md msg 0430 — "NEW PERSISTENCE ROUTE CONFIRMED ONCE."
Kind: test · Who: Phill, Artemis (her Divine Realm)
Location: Artemis's Divine Realm
Outcome: Phill breaks in against Artemis's active refusal, outlasts her removal attempts (Bloodline data pulse, construct that she grudgingly calls 'foundations'), and confirms a persistence route; not ownership or permission.
Tags: #artemis #divine-realm #breach #bloodline #lodge
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Spans shards 004→005. Includes the 'HERE I FUCKING AM' exchange (0403, t0201) and the Bloodline pulse (0419, t0209). Msgs 0427–0430 (t0213–0214) are Artemis's all-out removal push, which Phill survives; the role-reversed chase after it is a separate entry (0432). The 'research paper vs dinner story' recap (~0501, t0250) is not a separate fight.

## FIGHT-ASC-0129 — Phill hunts Artemis inside her own Realm — chase and tackle
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-005_turns-0201-0250.md msg 0432 — "Artemis moved.No countdown.No ceremonial start."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-005_turns-0201-0250.md msg 0434 — "He slammed into Artemis."
Kind: spar · Who: Phill, Artemis
Location: Artemis's Divine Realm
Outcome: Phill catches Artemis and tackles her to the ground; she concedes it as a big win but disputes that it meets their full-strength wager (0218).
Tags: #artemis #hunt #divine-realm #chase #wager
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Begins on Artemis's 'Then fucking catch me' at the end of 0430 (t0214). The scene turns sexual afterwards (0439ff, t0219ff); the entry stops at the catch. Artemis's wager reply is 0438 (t0218).

## FIGHT-ASC-0130 — Artemis evicts Phill from her Realm — resisted eviction test
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-006_turns-0251-0300.md msg 0594 — "Her Divine Realm turned against him."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-006_turns-0251-0300.md msg 0596 — "The transition completed.Phill was expelled.There was no dramatic impact."
Kind: test · Who: Artemis, Phill
Location: Artemis's Divine Realm
Outcome: Artemis wins: she adapts to his earlier persistence route and expels him while he actively resists; the lodge then persists without him.
Tags: #artemis #divine-realm #eviction #lodge #test
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Set up in 0591–0592 (t0295: Phill offers 'the catharsis of kicking me out'). After his expulsion the test checks whether the lodge persists; that half is not combat.

## FIGHT-ASC-0131 — Phill vs. Villy's active Domain — stalemate, then the hunt for the Malefic Viper
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-007_turns-0301-0350.md msg 0628 — "Phill stepped.And this time, there was no exploratory phase."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-007_turns-0301-0350.md msg 0664 — "Phill's sword rested against Villy's throat."
Kind: test · Who: Phill, Villy · Watching: Jake, Artemis, Aeon, Mira, Art (outside; Villy narrates)
Location: Villy's Divine Realm/Domain (entered from Artemis's lodge lounge)
Outcome: Phill wins: after a long stalemate against Villy's active resistance he hunts Villy down and puts a sword to his throat ('You fucking earned it'), then collapses from exhaustion.
Tags: #villy #domain #hunt #prey #bloodline
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Challenge set 0623–0626 (t0311–0312). The siege/stalemate (0628–0658, t0313–0328) and the charge-and-chase (0659–0664, t0329–0331) are one continuous contest. Phill collapses after sheathing in 0666 (t0332), and Villy tells the others ('You lot missed the ending').

## FIGHT-ASC-0132 — Phill traps Jake in a covert illusion ("the Aizen shit")
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-013_turns-0602-0650.md msg 1293 — "It was my tactical error..."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-014_turns-0651-0699.md msg 1312 — "The false position shattered."
Kind: test · Who: Phill, Jake · Watching: Villy, Artemis, Aeon, others at the beach-house pool
Location: Pool party in a Divine Realm (Villy's beach house)
Outcome: Phill wins: Jake spends about five subjective minutes (two external seconds) in a constructed illusion, believes he touched Phill, and finds himself three meters away when Phill shatters it.
Tags: #jake #illusion #aizen #deception #test
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Borderline: a non-consented demonstration on Jake, not a physical fight; included because Phill frames it as a fight ('we're in the middle of a fight', 'concede the fight'). Phill says the illusion began at his 'tactical error' line (user msg 1293, t0646, confirmed in 1313, t0656), so assistant text 1294–1310 is inside Jake's illusion. Phill's oath not to use it on friends follows (1325, t0662).

## FIGHT-ASC-0133 — Illusion endurance test on Villy (informed, actively resisting)
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-014_turns-0651-0699.md msg 1368 — "Villy was ready for the transition."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-014_turns-0651-0699.md msg 1394 — "The marketplace vanished.People, stalls, sounds, remembered textures"
Kind: test · Who: Phill, Villy · Watching: Jake, Aeon, Artemis, others at the pool
Location: Pool party in a Divine Realm (Villy's beach house)
Outcome: Villy, fully informed and resisting, stays under; Phill accidentally contacts Villy's Bloodline, then chooses not to exploit it and releases him.
Tags: #villy #illusion #bloodline #consent #test
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Explicit active consent at 1366 (t0682). Villy's Bloodline is confidential (1389–1390, 1395 OOC). The false-release lesson discussion follows (1395–1402).

## FIGHT-ASC-0134 — Phill vs. Villy's soulshape — router-defense attack test (vipers and drill)
Start: TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-016_turns-0749-0797.md msg 1540 — "Then Phill hit it.All at once."
End:   TX-ASC-20261010-001 canons/ASCENDANT/transcripts/sessions/2026-10-10/TX-ASC-20261010-001/shard-016_turns-0749-0797.md msg 1544 — "The router snapped shut."
Kind: test · Who: Phill, Villy
Location: Villy's Divine Realm (beach house)
Outcome: Villy's defense holds: his extended soulshape slows a 1,024-thread 'viper' swarm, a thread drill (barely) and a sneak single thread long enough for him to close the router.
Tags: #villy #bloodline-router #cognition-threads #security #test
Source: Control Experiment package: shards are headed '## Turn NNNN' with '### Phill' / '### Assistant' sub-blocks; 'msg' is the package-wide message ordinal per manifest (turn T: Phill = 2T+1, Assistant = 2T+2), turn given in brackets in notes. Assistant text is one long line, so quotes are exact substrings inside the stated message. Borderline: a consented attack test against Villy, who contests it directly with his soulshape. Earlier router trials (1527–1536, t0763–0767) were query races against Villy's off-switch with no direct contest and are not counted. Bloodline details are confidential.

## FIGHT-ASC-0135 — Phill vs. Umbra — bounded Divine-Realm breach test
Start: TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-008_messages-0689-0786.md msg 0694 — "Shadows began to gather around her."
End:   TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-008_messages-0689-0786.md msg 0696 — "Umbra: “An extremely irritating win.”"
Kind: test · Who: Phill, Umbra · Watching: Jake, Caleb
Location: Court of Shadows (Earth), Caleb's office → Umbra's Divine Realm
Recorded by: Caleb was told to observe and record what he could from outside (0694)
Outcome: Phill wins: he reaches the inner Realm against Umbra's active denial and stays mobile and dangerous enough to meet the agreed success condition; Umbra calls it "an extremely irritating win."
Tags: #umbra #divine-realm #breach #court-of-shadows #vex-security
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Rules negotiated 0687–0693. The earlier Court of Shadows stealth infiltration (0583–0613) evades sentries and wards with no combat and is excluded.

## FIGHT-ASC-0136 — Phill vs. Umbra — assassination-hunt spar, round one (knife wager)
Start: TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-008_messages-0689-0786.md msg 0784 — "And the environment swallowed her."
End:   TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-008_messages-0689-0786.md msg 0786 — "The edge stopped.At her throat."
Kind: spar · Who: Phill, Umbra · Watching: Jake, Caleb (gave the start signal)
Location: Court of Shadows, secured training area
Outcome: Phill wins: he uses his illusion to buy one moment and stops his sword at Umbra's throat; she concedes and hands over her knives (0788).
Tags: #umbra #assassin #spar #knives #illusion
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Rules 0782 (no intentional killing; a clean lethal opening ends the exchange; Umbra vanishes first). Phill fought without equipment activations (0787). Crosses shard 008→009 only at the aftermath (0787).

## FIGHT-ASC-0137 — Phill vs. Umbra — round two, "use everything" (equipment active)
Start: TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-009_messages-0787-0886.md msg 0792 — "The moment Caleb gave the signal, Phill changed the terms of the hunt."
End:   TX-ASC-20261011-001 canons/ASCENDANT/transcripts/sessions/2026-10-11/TX-ASC-20261011-001/shard-009_messages-0787-0886.md msg 0800 — "Then the smallest, unsteady smile.Umbra: “You win.”"
Kind: spar · Who: Phill, Umbra · Watching: Jake, Caleb
Location: Court of Shadows, secured training area
Outcome: Phill wins: with all equipment active he denies Umbra her shadows, distance and weapons, then a fear feedback loop ends with her own knives at her throat. She says "You win."
Tags: #umbra #assassin #spar #equipment #fear
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Round agreed 0789–0790. Beats: shadow-pull and wall throw (0793–0794), causal flicker (0795–0796), punch and disarm (0797–0798), feedback-loop death visions (0799–0800). Hug and aftermath 0801–0802.

## FIGHT-ASC-0138 — Floor 26 ambush — Liora's party vs. three flanking predators
Start: TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-010_messages-0921-1022.md msg 0982 — "The brush resolved almost immediately.Not one creature.Three."
End:   TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-010_messages-0921-1022.md msg 0988 — "The predators withdrew into the brush."
Kind: ambush · Who: Liora (the ranger, not yet named), Frontliner, Caster (Tavian, not yet named), Support, Scout (Phill as a mouse; spotting only), three low-bodied predators · Watching: Eve (via the weave)
Location: Nevermore, Floor 26
Outcome: The party breaks the ambush after Scout points out both flankers: the ranger's shot downs one predator and the other two retreat unchased.
Tags: #scout #liora #floor-26 #ambush #nevermore
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Phill fights only by directing the ranger's gaze (0983, 0985). Exact predator species is not established. The later Bristletail Forager 'defend dinner' moment (1167–1171) is a startle with no combat and is excluded, as are the Stonehide Ridgebeast avoidances.

## FIGHT-ASC-0139 — Liora's party vs. Rootmaw Burrower (Level 234)
Start: TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-012_messages-1125-1226.md msg 1218 — "Then the earth beneath a fallen trunk bulged."
End:   TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-013_messages-1227-1328.md msg 1228 — "The creature collapsed heavily into the torn earth and did not rise again."
Kind: monster · Who: Liora (the ranger), Frontliner, Caster (Tavian), Support, Rootmaw Burrower · Watching: Scout (Phill as a mouse), Eve (via the weave)
Location: Nevermore, Floor 26, uprooted basin
Outcome: The party kills the Rootmaw by denying it soft ground and keeping it above ground, with no casualties; Scout only watches.
Tags: #rootmaw #liora #floor-26 #monster #scout
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Creature stats were set by OOC at 1222. Shard 012→013 boundary sits at 1226/1227.

## FIGHT-ASC-0140 — Floor 26 rescue — two parties vs. two burrowers
Start: TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-013_messages-1227-1328.md msg 1248 — "The ranger stopped at the crest just long enough to take in the scene below."
End:   TX-ASC-20261012-001 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-001/shard-013_messages-1227-1328.md msg 1256 — "The creature tore free of the hardened patch and vanished downslope rather than re-engage."
Kind: monster · Who: Liora (the ranger), Frontliner, Caster (Tavian), Support, Human Vanguard (Lv 226), Unknown Fighter and injured companion (rescued party), Scout (Phill as a mouse; warning only), two burrowing predators · Watching: Eve (via the weave)
Location: Nevermore, Floor 26
Outcome: Scout's squeak saves an injured adventurer from an eruption; the combined parties kill one burrower and drive off the second.
Tags: #scout #liora #floor-26 #rescue #burrower
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Scout is retrieved and ordered to stay tucked (1250–1252). The unnamed members are Liora and Tavian, named later in TX-ASC-20261012-002. Phill's tracking of the missing adventurer afterwards (1265ff) is not combat.

## FIGHT-ASC-0141 — Scout vs. Tavian — teaching "mage duel"
Start: TX-ASC-20261012-002 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-002/shard-006_messages-0152-0179.md msg 0152 — "The tiny mana ball snapped off Scout’s paw"
End:   TX-ASC-20261012-002 canons/ASCENDANT/transcripts/sessions/2026-10-12/TX-ASC-20261012-002/shard-006_messages-0152-0179.md msg 0170 — "Support: “Seven to two.”"
Kind: spar · Who: Scout (Phill as a mouse), Tavian · Watching: Liora, Frontliner, Support, Eve (via the weave)
Location: Nevermore, Floor 26
Outcome: Scout wins 7–2 on the running scoreboard, ending on Tavian's head after Tavian's ground-based Force sensing misses him; Tavian insists it was not a duel.
Tags: #scout #tavian #mage-duel #teaching #force
Source: Message numbers are retained **You**/**ChatGPT** block ordinals (manifest messages_start/end); assistant text is one long line, so quotes are exact substrings inside the stated block. Playful lesson-duel kicked off by Phill's user turn 0151. The scoreboard is quoted by Support (0170) and Frontliner (0174).

## FIGHT-ASC-0142 — Party vs. three Floodjaw Lurkers — Floor 27 drowned courtyard
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-001_messages-0001-0128.md msg 0056 — "Liora: "Move!"A long, scaled head exploded"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-001_messages-0001-0128.md msg 0068 — "beneath the deeper channel.Then the second.Then silence."
Kind: ambush · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Norman the Ripplefin
Location: Nevermore Floor 27 (Flooded Steps), submerged courtyard
Outcome: The party, with Scout placing angled barriers from cover, wounds the three Level-228 Floodjaw Lurkers until they retreat into the deep channel.
Tags: #scout #liora #tavian #floor-27 #floodjaw
Source: Exact normalized transcript. Later on the same floor (msg 0112) a montage line says the Floodjaws tried twice more with one lunge narrated in two sentences; folded into this entry rather than indexed separately. Message numbers counted from each shard filename start.

## FIGHT-ASC-0143 — Party vs. the Siegeborn Colossus — Floor 30 boss (squeak resolution)
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-002_messages-0129-0174.md msg 0146 — "got competitive with your girlfriend.Out in the arena, the Siegeborn"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-002_messages-0129-0174.md msg 0166 — "distinction."Another line appeared.\[Floor 30 Completed\]The gate began"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Eve (via private weave)
Location: Nevermore Floor 30 boss arena
Outcome: The Level-241 Colossus charges, Scout's intent-laden squeak stops it mid-charge, a second squeak asks passage, it steps aside and Nevermore marks the encounter Resolved and Floor 30 Completed with no blows exchanged.
Tags: #scout #squeakmancer #floor-30 #boss #non-combat-resolution
Source: BORDERLINE (owner call): boss encounter that begins with a charge but is resolved without an exchange of blows. Included because it is the formal Floor-30 boss encounter. Message numbers counted from each shard filename start.

## FIGHT-ASC-0144 — Party vs. the Observed Echoes — Minaga labyrinth mirror room
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-004_messages-0242-0308.md msg 0271 — "minutes."Minaga: "And yet."The reflections stepped out of the"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-004_messages-0242-0308.md msg 0271 — "progressively worse at predicting them.Then---Click.Every echo"
Kind: trial · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host, through the walls)
Location: Minaga's Labyrinth (Mage difficulty), mirror-panel chamber
Outcome: The party fights four regenerating recorded-behaviour echoes of themselves, wins by acting unpredictably rather than destroying them, and the room accepts.
Tags: #minaga-labyrinth #tavian #liora #echoes
Source: Exact normalized transcript; whole bout inside one assistant message. Message numbers counted from each shard filename start. Note: this shard's filename range is off by one versus the true ordinal (shards 004/010/015 of TX-ASC-20261015-001 start one ordinal earlier than their filenames say); ordinals given here are the true package ordinals. Numbering note: message numbers follow the manifest range of shard-004; shard-003 of TX-ASC-20261015-001 holds one fewer speaker marker than its declared count, so a count across shards from the start of the package runs one lower here. The quote is the anchor.

## FIGHT-ASC-0145 — Party vs. the Gilded Mawbeast — labyrinth health-bar puzzle
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-004_messages-0242-0308.md msg 0275 — ""This is my hobby."The Mawbeast roared and charged."
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-004_messages-0242-0308.md msg 0275 — "collapsed into fragments.\[Gilded Mawbeast defeated\]For a moment,"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, golden-lit circular arena
Outcome: The party baits the Level-233 Mawbeast's migrating armour, survives its homing-plate second phase, and kills it.
Tags: #minaga-labyrinth #frontliner #health-bar-puzzle #mawbeast
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start. Note: this shard's filename range is off by one versus the true ordinal (shards 004/010/015 of TX-ASC-20261015-001 start one ordinal earlier than their filenames say); ordinals given here are the true package ordinals. Numbering note: message numbers follow the manifest range of shard-004; shard-003 of TX-ASC-20261015-001 holds one fewer speaker marker than its declared count, so a count across shards from the start of the package runs one lower here. The quote is the anchor.

## FIGHT-ASC-0146 — Party vs. three Labyrinth Wardens — Mage subfloor 2 sixth room (montage)
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0312 — "sixth room was combat.Three \[Labyrinth Wardens --- Level 229\] adapted"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0312 — "MORALEFrontliner: "Whose?"Scout: MINEMinaga: "Valid."The seventh room"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Mage subfloor 2, sixth room
Outcome: Montage: the party varies tactics against three adaptive Level-229 Wardens and clears the room; Scout squeaks in one Warden's face "for morale".
Tags: #minaga-labyrinth #montage #wardens
Source: Montage-compressed bout of a few sentences inside a multi-room summary message; included for completeness, owner may drop. Message numbers counted from each shard filename start.

## FIGHT-ASC-0147 — Party vs. the Labyrinth Executioner — Archmage subfloor 3
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0316 — "this."Frontliner: "Worth it."The Executioner moved.Fast.Far too fast for"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0316 — "support's destabilization.The frontliner's full strike.The Executioner"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 3, platform room
Outcome: The party turns the Level-247 Executioner's blows into platform triggers, solves the linked locks, and destroys it with a simultaneous strike.
Tags: #minaga-labyrinth #archmage #executioner
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0148 — Party vs. five Resonant Fanglings — "squeak duel"
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0320 — "have."The third room was combat.Five small creatures skittered out from"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0320 — ""...Fine."Minutes later, the final Fangling dissolved into"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 4, third room
Outcome: Scout trades squeaks with the sonic Fanglings and redirects their pulses while the party destroys all five; encounter cleared.
Tags: #minaga-labyrinth #squeak-duel #fanglings
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0149 — Party vs. the Archmage Composite Challenge (Labyrinth Pursuer and constructs)
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0340 — "four small combat constructs dropped from the ceiling.\[Archmage"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0356 — "at him.Frontliner: "...Right."The Pursuer stepped aside.\[Archmage"
Kind: trial · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (in the room)
Location: Minaga's Labyrinth, Archmage subfloor 4/5 composite chamber
Outcome: Scout's "back off" squeak halts the Level-246 Pursuer; the party stabilises the three linked systems so the constructs stand down without being killed; challenge cleared.
Tags: #minaga-labyrinth #archmage #composite #squeakmancer
Source: Exact normalized transcript. Largely puzzle-solving with hostile constructs; Scout's squeak-debate with Minaga (0322-0352) precedes it and is argument, not combat. Message numbers counted from each shard filename start.

## FIGHT-ASC-0150 — Party vs. the Labyrinth Arbiter — Archmage subfloor 6
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0422 — "accurate."The next room contained an enemy.A large one.\[Labyrinth"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0422 — "Arbiter mirrored them.Then stepped aside.Frontliner: "...Again?"Minaga:"
Kind: trial · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 6
Outcome: After a short exchange of strikes the party learns the Level-252 Arbiter mirrors their engagement state; they lower weapons, it steps aside, encounter resolved.
Tags: #minaga-labyrinth #archmage #arbiter
Source: Brief combat then non-violent resolution, inside one assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0151 — Party vs. three Labyrinth Hounds — under the POWER suppression
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0424 — "new chamber formed.Three enemies stepped out.Not strong.Not by the"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-005_messages-0309-0432.md msg 0424 — "minute later, the last Hound backed away.\[Encounter"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 6 (after choosing to lose POWER)
Outcome: Power-suppressed, the party feigns weakness and uses leverage and redirection until the last of the three Level 230–232 Hounds backs away; encounter resolved.
Tags: #minaga-labyrinth #archmage #hounds #pretend-weaker
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0152 — Party vs. the Labyrinth Mimic-Knight — Archmage subfloor 7
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0450 — "us."Tavian: "Approximately."The Mimic-Knight moved.It opened with the"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0450 — "garbage they had taught it.It lasted fourteen seconds.\[Encounter"
Kind: monster · Who: Liora, Tavian, Frontliner, Support, Scout (Phill in mouse form) · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 7
Outcome: The party feeds the copying Level-255 Mimic-Knight useless habits, then switches to real coordination and clears it in fourteen seconds.
Tags: #minaga-labyrinth #archmage #mimic-knight
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0153 — Scout vs. the Labyrinth Tyrant — morale-bar humiliation
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0474 — "shape stepped through.\[Labyrinth Tyrant --- Level 261\]Frontliner:"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0478 — "its weaponless fists.MORALE: 0%The health bar vanished.\[Labyrinth"
Kind: monster · Who: Scout (Phill in mouse form), Labyrinth Tyrant · Watching: Liora, Tavian, Frontliner, Support, Minaga
Location: Minaga's Labyrinth, Archmage subfloor 8
Outcome: Scout dodges every blow of the Level-261 Tyrant while squeaking cutely, running up its armour to squeak in its face, until its MORALE hits 0% and the encounter resolves; Scout then levels himself to 8.
Tags: #scout #squeakmancer #tyrant #minaga-labyrinth
Source: Exact normalized transcript, msgs 0474 (arrival) to 0478. Message numbers counted from each shard filename start.

## FIGHT-ASC-0154 — Party vs. three Labyrinth Interdictors (Scout asleep)
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0502 — "blocked.The second immediately targeted Tavian.The third went for"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0502 — "joint.Support disrupted the third's footing.The fight ended fast after"
Kind: monster · Who: Liora, Tavian, Frontliner, Support · Watching: Minaga (host), Scout (asleep in Liora's hood, watch-thread only)
Location: Minaga's Labyrinth, Archmage subfloor 8
Outcome: The party beats the intent-reading Level-252–254 Interdictors by separating telegraph from action; encounter cleared without Scout.
Tags: #minaga-labyrinth #liora #interdictors
Source: Exact normalized transcript; single assistant message. Message numbers counted from each shard filename start.

## FIGHT-ASC-0155 — Party vs. the illusory battlefield — "save all three" banners
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0508 — "yes."Minaga: "Go."The battlefield became real enough to hurt.The"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-006_messages-0433-0524.md msg 0508 — "froze.Silence.Then the three banners lowered together.\[Challenge"
Kind: battle · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 9, illusory battlefield
Outcome: Splitting into left, centre and right with Liora and Scout as mobile reserve, the party holds all three positions against illusory soldiers; challenge resolved.
Tags: #minaga-labyrinth #archmage #battlefield #all-three
Source: Exact normalized transcript; illusory soldiers "real enough to hurt". Setup in 0504-0506. Message numbers counted from each shard filename start.

## FIGHT-ASC-0156 — Party vs. the Archmage Breaker — Archmage subfloor 9 (summary)
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0558 — "hulking construct---\[Archmage Breaker --- Level 263\]---whose armor"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0558 — "problem.It went down under a final coordinated sequence.\[Encounter"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, Archmage subfloor 9
Outcome: Rotating one hit each so its adaptive armour never settles, the party brings down the Level-263 Breaker.
Tags: #minaga-labyrinth #archmage #breaker #montage
Source: Short summary narration (two sentences). Message numbers counted from each shard filename start.

## FIGHT-ASC-0157 — Party vs. the role-constructs — Archmage Capstone
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0560 — "SOLVE THE LABYRINTH.A pulse of mana ran through the chamber.Five figures"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0562 — "five bowed.\[ARCHMAGE CAPSTONE --- CLEARED\]The entire enormous"
Kind: trial · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support · Watching: Minaga (host)
Location: Minaga's Labyrinth, subfloor 10 capstone chamber
Outcome: A competitive solve against five construct-analogues of the party (including an enemy mouse); the party synchronises, all five conditions complete and the constructs bow.
Tags: #minaga-labyrinth #capstone #archmage
Source: Exact normalized transcript, msgs 0560-0562. Mostly contested puzzle with some hostile shots/pushes. Message numbers counted from each shard filename start.

## FIGHT-ASC-0158 — Party vs. Boss Minaga — final encounter won by diplomacy
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0562 — "lot."Then someone stepped onto the fallen pillar.Blue skin.Four"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-007_messages-0525-0616.md msg 0580 — "better."Then the arena chimed.\[Final Encounter Evaluation"
Kind: monster · Who: Scout (Phill in mouse form), Liora, Tavian, Frontliner, Support, Boss Minaga · Watching: Host Minaga
Location: Minaga's Labyrinth, final cathedral arena
Outcome: Scout argues the encounter's premises, offers to be hit without hitting back; Boss Minaga stops his blow an inch short, all five conditions complete and the labyrinth is completed without attacking the boss.
Tags: #minaga #final-boss #diplomacy #scout
Source: Exact normalized transcript, msgs 0562-0580. A Demon Lord intro is crushed by a pillar before any fight. The only physical action is a deliberately stopped strike, so this is a boss encounter resolved without combat (judgement call). Chapter 12 entry FIGHT-ASC-0016 (Party vs. Minaga, Floor 40) is a different, ROOT-lineage/earlier fight, not this one. Message numbers counted from each shard filename start.

## FIGHT-ASC-0159 — Liora vs. Mira — blunt-arrow ranger spar
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-010_messages-0794-0878.md msg 0863 — "They found an open practice yard a few streets over---broad enough for"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-010_messages-0794-0878.md msg 0869 — "arm.Silence.Then Support raised both hands.Support: "Double"
Kind: spar · Who: Liora, Mira · Watching: Scout, Art, Tavian, Frontliner, Support
Location: Nevermore Floor 32 city, practice yard
Outcome: First clean blunt-arrow tag wins; both land simultaneously and Support calls a double tag (draw).
Tags: #liora #mira #floor-32 #archery #spar
Source: Exact normalized transcript, msgs 0863-0869 (filename-based). Message numbers counted from each shard filename start. Note: this shard's filename range is off by one versus the true ordinal (shards 004/010/015 of TX-ASC-20261015-001 start one ordinal earlier than their filenames say); ordinals given here are the true package ordinals. Numbering note: message numbers follow the manifest range of shard-010; shard-009 of TX-ASC-20261015-001 holds one fewer speaker marker than its declared count, so a count across shards from the start of the package runs one lower here. The quote is the anchor.

## FIGHT-ASC-0160 — Scout vs. Mira — moving-target shooting rounds
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-010_messages-0794-0878.md msg 0873 — "nocked the arrow.Mira started moving.Not quickly.A step left.Pause.Two"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-011_messages-0879-0962.md msg 0912 — "grin.Mira: "...was a hunter's shot."Art folded her arms.Art: "And"
Kind: spar · Who: Scout (Phill in mouse form), Mira · Watching: Liora, Art, Tavian, Frontliner, Support
Location: Nevermore Floor 32 city, practice yard
Outcome: Mira evades while Scout shoots one blunt practice arrow per round; after early misses Scout lands several tags, ending with a predicted-dodge shot Mira calls a hunter's shot (seventh hit).
Tags: #scout #mira #archery #floor-32
Source: Exact normalized transcript, msgs 0873-0912 (filename-based); Mira does not shoot back (controlled training rounds against a live, evading opponent). Message numbers counted from each shard filename start. Numbering note: message numbers follow the manifest range of shard-010; shard-009 of TX-ASC-20261015-001 holds one fewer speaker marker than its declared count, so a count across shards from the start of the package runs one lower here. The quote is the anchor.

## FIGHT-ASC-0161 — Mira vs. Scout — dodging rounds ("SWAP!")
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-011_messages-0879-0962.md msg 0918 — "Scout stayed perfectly still.Mira watched him.Scout watched"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-011_messages-0879-0962.md msg 0928 — "unnecessary."Liora was laughing now.Liora: "Teacher's assessment?"Mira:"
Kind: spar · Who: Mira, Scout (Phill in mouse form) · Watching: Liora, Art, Tavian, Frontliner, Support
Location: Nevermore Floor 32 city, practice yard
Outcome: Mira shoots reduced-draw blunt arrows at Scout over several rounds; Scout makes every shot miss with stillness, feints and a dance, and Mira declares him a menace.
Tags: #scout #mira #archery #dodging
Source: Exact normalized transcript, msgs 0918-0928. Message numbers counted from each shard filename start.

## FIGHT-ASC-0162 — Phill vs. Scout — scaled ranger-course archery competition
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-015_messages-1192-1260.md msg 1213 — "Phill moved.There was no visible pause between analysis and execution."
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-015_messages-1192-1260.md msg 1235 — "reached out with both tiny paws and clasped it.GOOD COMPETITIONA"
Kind: other · Who: Phill, Scout (Phill's independently persisting thread) · Watching: Liora, Mira, Art, Jake, Tavian, Frontliner, Support, the bowyer
Location: Nevermore Floor 32, bowyer's shop practice range
Outcome: Five-station target course, no skills/magic; Phill wins and Scout scores twenty points, conceding "YOU DID BETTER".
Tags: #phill #scout #archery #competition #owner-call
Source: OWNER CALL: target competition, not combat against the opponent (same class as FIGHT-ASC-0118/FIGHT-ASC-0119/FIGHT-ASC-0120). Rules set 1184-1209 (filename-based). Scout is a persisting Phill thread at this point (Scout continuity experiment, msgs ~1103-1113). The follow-on Jake vs. Scout tracking/trap courses (1244-1261, filename-based) are excluded (no combat). Message numbers counted from each shard filename start. Note: this shard's filename range is off by one versus the true ordinal (shards 004/010/015 of TX-ASC-20261015-001 start one ordinal earlier than their filenames say); ordinals given here are the true package ordinals. Numbering note: message numbers follow the manifest range of shard-015; shard-014 of TX-ASC-20261015-001 holds one fewer speaker marker than its declared count, so a count across shards from the start of the package runs one lower here. The quote is the anchor.

## FIGHT-ASC-0163 — Phill vs. Mira & Art — interference race
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-021_messages-1668-1755.md msg 1693 — "redirect.Eve: "One."Scout:GET PREYEve: "Go."All three launched.Mira did"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-021_messages-1668-1755.md msg 1697 — "back.Eve: "Art third."A beat.Eve: "Margins were small."Mira lifted her"
Kind: other · Who: Phill, Mira, Art · Watching: Artemis, Jake, Villy, Scout, Eve (starter)
Location: Nevermore Floor 32 ten-kilometre race course
Outcome: Race where Mira and Art may interfere: wind-arrows, grabs, a throw and a body-lock slow Phill; Mira wins, Phill second, Art third.
Tags: #mira #art #race #owner-call
Source: Race with on-page combat interference (throws, grapples, wind arrows), so included per "races excluded unless combat occurs"; owner may drop. The earlier plain races (Jake vs. Scout, Phill vs. Scout, Phill vs. Jake skills race, Mira vs. Art) have no combat and are excluded. Message numbers counted from each shard filename start.

## FIGHT-ASC-0164 — Phill & Jake vs. Mira, Art & Artemis — team pursuit
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-021_messages-1668-1755.md msg 1711 — "Phill launches.Not with the raw boosting skill this time.Everything else"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-021_messages-1668-1755.md msg 1739 — "finish flashes.Eve: "Both runners across."A beat.Eve: "Phill and Jake"
Kind: other · Who: Phill, Jake, Mira, Art, Artemis · Watching: Villy, Scout, Eve
Location: Nevermore Floor 32 ten-kilometre course
Outcome: Containment-tag pursuit with arrows, grabs, darkness, conjured benches/wall and reversed-traction floors; both runners cross and Phill and Jake win.
Tags: #jake #pursuit #night-without-horizon #owner-call
Source: BORDERLINE: pursuit with attempted grabs and route-blocking arrows but few landed blows; included under the race-with-combat rule, owner may drop. Rules at 1706-1709. Message numbers counted from each shard filename start.

## FIGHT-ASC-0165 — Phill vs. Art — frictionless unarmed spar
Start: TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-022_messages-1756-1850.md msg 1759 — "The instant Phill crosses the boundary, ordinary contact mechanics stop"
End:   TX-ASC-20261015-001 canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/shard-022_messages-1756-1850.md msg 1787 — "Phill drops their shared center of gravity and bleeds the rotation away"
Kind: spar · Who: Phill, Art · Watching: Mira, Artemis, Jake, Villy, Scout
Location: Nevermore Floor 32, frictionless arena patch
Outcome: Phill sweeps, flings and slingshots Art across the frictionless arena, then kisses and spins her until she concedes the spinning contest; he stops on request.
Tags: #art #frictionless-spar #spinning-contest #consent
Source: Exact normalized transcript (this package supersedes the CP016 Part-4 safe-delta receipt, chunk 020). Dizziness-suppression aftercare follows at 1789-1807. Message numbers counted from each shard filename start.

## FIGHT-ASC-0166 — Phill (remote moving bow) vs. Jake — archery comparison
Start: TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-001_messages-0001-0068.md msg 0021 — "Nah jake should target my target Then it's fair He just gets to hold and"
End:   TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-001_messages-0001-0068.md msg 0034 — "target.Then back at Phill.Jake: "You're better at this."Phill's bow"
Kind: other · Who: Phill, Jake · Watching: Art, Mira, Villy, Artemis, Scout, Eve
Location: Nevermore (post-Floor-32 session), Eve-built range
Outcome: Phill, mana-thread-operating a moving bow while cuddling Art, matches stationary Jake on Eve's moving target; Jake concedes Phill is better at that 3-D setup.
Tags: #jake #archery #remote-bow #owner-call
Source: OWNER CALL: target competition, not combat (same class as FIGHT-ASC-0118). Message numbers counted from each shard filename start.

## FIGHT-ASC-0167 — Phill vs. Artemis — first Authority contest (Eggbert orbit)
Start: TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-005_messages-0291-0416.md msg 0378 — "Artemis nodded once.Artemis: "Then I'll begin below the point where I"
End:   TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-005_messages-0291-0416.md msg 0384 — "small smile.Artemis: "Much better than you did five minutes ago."And"
Kind: test · Who: Phill, Artemis (C-grade-restricted) · Watching: Aeon, Wyrmgod, Villy, Jake, Mira, Art, Scout
Location: Breakfast table (Nevermore)
Outcome: Consensual Authority contest over Eggbert's orbit; Phill adapts but Artemis suppresses the orbit; on release it snaps back and she rules he lost, much better than before.
Tags: #artemis #authority #eggbert #test
Source: Exact normalized transcript. Also preserved in sealed Part-4 spool TX-ASC-20261015-002 msgs 0080-0087 (same event, do not double-count). Message numbers counted from each shard filename start. Same fight also told in TX-ASC-20261015-002 msgs 0080-0087 (sealed live-spool copy).

## FIGHT-ASC-0168 — Phill vs. Artemis — second Authority contest ("A path is not permission")
Start: TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-005_messages-0291-0416.md msg 0390 — "Artemis's attention sharpened immediately.Artemis: "Of course."She"
End:   TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-005_messages-0291-0416.md msg 0402 — "your agency survived the loss."The words settled deeply.Because that was"
Kind: test · Who: Phill, Artemis (C-grade-restricted) · Watching: Aeon, Wyrmgod, Villy, Jake, Mira, Art
Location: Breakfast table (Nevermore)
Outcome: Over several rounds Phill rejects the legitimacy of Artemis's assertions and the orbit snaps back; in the final, consented round she wins but his agency survives, and the System then recognises Nascent Personal Authority.
Tags: #artemis #authority #a-path-is-not-permission #test
Source: Exact normalized transcript, msgs 0390-0402 (System recognition at 0404). Also in sealed Part-4 spool TX-ASC-20261015-002 msgs 0093-0105. Message numbers counted from each shard filename start. Same fight also told in TX-ASC-20261015-002 msgs 0093-0105 (sealed live-spool copy).

## FIGHT-ASC-0169 — Umbra vs. Phill's containment rods — "Umbra in a box"
Start: TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-010_messages-0707-0756.md msg 0712 — "try to get out. But I'm not going to assume I understand the devices"
End:   TX-ASC-20261016-001 canons/ASCENDANT/transcripts/sessions/2026-10-16/TX-ASC-20261016-001/shard-010_messages-0707-0756.md msg 0744 — "serious.Umbra: "Yes. I concede the challenge."A brief pause.Umbra: "You"
Kind: test · Who: Umbra, Phill
Location: Umbra's private study, Court of Shadows
Outcome: Umbra tests the four-rod momentum/connection-cutting enclosure, including a shadow-realm transition that fails to resolve, and formally concedes the challenge; passphrase "please" releases her.
Tags: #umbra #containment #second-date #test
Source: Exact normalized transcript. Lead-in 0706-0708 (cushion and letter-opener slash at a single rod) is a device demo folded into this entry. Message numbers counted from each shard filename start.

## FIGHT-ASC-0170 — Umbra vs. five bladed shadow hunters — facility exercise
Start: TX-ASC-20261018-002 canons/ASCENDANT/transcripts/sessions/2026-10-18/TX-ASC-20261018-002/shard-007_messages-0451-0532.md msg 0475 — "The forest erupts into darkness.Every surrounding shadow fox bursts apart"
End:   TX-ASC-20261018-002 canons/ASCENDANT/transcripts/sessions/2026-10-18/TX-ASC-20261018-002/shard-007_messages-0451-0532.md msg 0519 — "Silence.Five hunters lie defeated.In the courtyard, Novi stares at the display."
Kind: battle · Who: Umbra, five shadow hunters (Phill constructs) · Watching: Phill, Novi (Phill's hostage, watching via system window)
Location: Mindscape facility exercise, forest outside the facility (shadow-wall arena)
Outcome: Wounded twice, Umbra blinds one with dirt and kills it, then uses Phill's gifted intangible-recall daggers inside the hunters' bodies to defeat all five.
Tags: #umbra #novi #shadow-hunters #legendary-daggers
Source: Exact normalized transcript, msgs 0475-0519. Part-6 sealed spool TX-ASC-20261017-001 msgs 0074-0076 holds only the dagger-lookup tail of this fight with an explicit GAP. The preceding armed standoff where the fox captures Novi (0383-0402) is a negotiated capture with no blows and is excluded. Message numbers counted from each shard filename start.

## FIGHT-ASC-0171 — Shadow-spike ambush on Umbra — pouch-shadow tracker
Start: TX-ASC-20261018-002 canons/ASCENDANT/transcripts/sessions/2026-10-18/TX-ASC-20261018-002/shard-008_messages-0533-0549.md msg 0537 — "uch moved.There was no warning.SHNK.The spike erupted upward, punched through Umbra's inner pocket"
End:   TX-ASC-20261018-002 canons/ASCENDANT/transcripts/sessions/2026-10-18/TX-ASC-20261018-002/shard-008_messages-0533-0549.md msg 0537 — "glared at the two assassins.An extremely judgmental little shadow fox."
Kind: ambush · Who: Phill (hidden shadow construct), Umbra, Novi
Location: Mindscape facility, near the window
Outcome: A shadow planted on Novi spikes Umbra through the ribs, shreds both recovered documents and becomes a glaring fox; Phill then steps out of it, critiques, and tosses a healing potion.
Tags: #umbra #novi #ambush #counter-espionage
Source: Exact normalized transcript; single assistant message 0537 (Phill visit 0539-0543). Message numbers counted from each shard filename start.

## FIGHT-ASC-0172 — Phill (fox, then human) vs. Umbra & Novi — corridor fight
Start: TX-ASC-20261018-001 canons/ASCENDANT/transcripts/sessions/20261018-001/shard-001_messages-0001-0077.md msg 0060 — "Phill's next arrow whistles toward Umbra.She doesn't dodge."
End:   TX-ASC-20261018-001 canons/ASCENDANT/transcripts/sessions/20261018-001/shard-002_messages-0078-0145.md msg 0094 — "For several seconds, Umbra remains silent.Then she lowers her daggers.Umbra: "So do I.""
Kind: duel · Who: Phill, Umbra, Novi · Watching: tiny shadow fox
Location: Mindscape facility, upper corridor and storeroom
Outcome: Fox-Phill attacks with a mouthed sword, seeds desolation motes, cages Novi, turns human and fights Umbra with twin swords; after she wounds him (caught dagger) he freezes the motes, heals them and offers "kill me or escape"; Umbra chooses escape.
Tags: #umbra #novi #facility-exercise #desolation-motes
Source: SOURCE STATUS: TX-ASC-20261018-001 is an import_candidate package (manifest status import_candidate; NOT listed in packages.yaml; no callback chunk indexes it; its manifest lists a shard-006 that does not exist). Its notes say it follows TX-ASC-20261018-002 chronologically. Not in a sealed package. Msgs 0060-0094. Message numbers counted from each shard filename start.

## FIGHT-ASC-0173 — Phill (shadow armour) vs. Umbra & Novi — escape to the treeline
Start: TX-ASC-20261018-001 canons/ASCENDANT/transcripts/sessions/20261018-001/shard-002_messages-0078-0145.md msg 0110 — "Phill moves the instant Umbra breaks from cover."
End:   TX-ASC-20261018-001 canons/ASCENDANT/transcripts/sessions/20261018-001/shard-002_messages-0078-0145.md msg 0140 — "missing Umbra's waist by barely a han"
Kind: duel · Who: Phill, Umbra, Novi · Watching: tiny shadow fox
Location: Mindscape facility storeroom, collapsing building and open ground to the treeline
Outcome: Phill in shadow armour hunts Umbra with sword and shadow lash; her intangible dagger forces him to sever his own arm, she frees Novi, spoils his footing and both reach the treeline with the last document; mission successful.
Tags: #umbra #novi #shadow-armour #lethal-consent
Source: Source is the unsealed import candidate (import_candidate TX-ASC-20261018-001, msgs 0110-0140; exercise ended 0141). The sealed Part-6 spool TX-ASC-20261017-001 msgs 0094-0095 preserves one exact mid-fight fragment (= TX-ASC-20261018-001 msg 0122) after an explicit GAP; prefer the import-candidate package for full replay once promoted. Message numbers counted from each shard filename start. Same fight also told in TX-ASC-20261017-001 msgs 0094-0095 (sealed partial fragment).

## FIGHT-ASC-0174 — Phill vs. Jake — shadow-armour spar
Start: TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-001_messages-0001-0100.md msg 0030 — "The first arrow snaps loose—not aimed at centre mass"
End:   TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-001_messages-0001-0100.md msg 0050 — "That round’s yours."
Kind: spar · Who: Phill, Jake · Watching: Umbra, Novi, Mira, Art, Goddess Artemis, Eve
Location: Nevermore, open grassy field outside the inn
Outcome: Phill wins: shadow walls force Jake airborne, a meteor punch grounds him and a shadow cocoon pins him; Jake concedes the round and is only sore.
Tags: #jake #shadow-armour #phasing #final-boss #sparring
Source: Raw transcript (owner-supplied gap-repair export filling GAP-ASC-20261019-001; assistant line breaks flattened, wording exact). Jake set the boundaries at msgs 0025–0028 (no permanent injury, no soul/Record/Bloodline/identity effects, no lethal follow-through); Phill used blunt lashes (msgs 0055–0058).

## FIGHT-ASC-0175 — Shadow-armour durability and phasing test
Start: TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-001_messages-0001-0100.md msg 0063 — "I want you to shoot me"
End:   TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-001_messages-0001-0100.md msg 0076 — "Boss armour has two health bars."
Kind: test · Who: Jake (shooting), Phill · Watching: Umbra, Novi, Mira, Art, Goddess Artemis, Eve
Location: Nevermore, open grassy field outside the inn
Outcome: A serious arrow explodes harmlessly on the chestplate; a full-strength shot pushes Phill back one step and leaves a small crack that closes; a third passes through the phased point of contact, revealing the phasing to Mira, Art, Novi and Artemis.
Tags: #jake #shadow-armour #durability #phasing #reveal
Source: Raw transcript (owner-supplied gap-repair export filling GAP-ASC-20261019-001; assistant line breaks flattened, wording exact).

## FIGHT-ASC-0176 — Phill vs. Goddess Artemis — shadow-armour spar, three phases
Start: TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-001_messages-0001-0100.md msg 0084 — "Artemis abruptly closes the distance, forcing the opening exchange"
End:   TX-ASC-20261019-026 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-026/shard-002_messages-0101-0154.md msg 0120 — "Artemis: “I yield.”"
Kind: spar · Who: Phill, Goddess Artemis · Watching: Jake, Umbra, Novi, Mira, Art, Eve
Location: Nevermore, open grassy field outside the inn, then inside Phill’s shadow domain
Recorded by: Phill recorded the inside of the dome; the group watched it with pauses (msgs 0129–0150)
Outcome: Artemis yields, kneeling inside the domain after remote causal cuts and soul-bound wounds; Phill then crushes the soul connections so she heals.
Tags: #artemis #shadow-armour #causal-attack #wounds-the-soul-remembers #domain #final-boss
Source: Raw transcript (owner-supplied gap-repair export filling GAP-ASC-20261019-001; assistant line breaks flattened, wording exact). Artemis bounded her output (high C, then low B, briefly mid B; msg 0152). Blades allowed, no deliberate maiming or killing (msg 0090). The spectators cannot see inside the dome from msg 0112; the recording is the only view of that part. Followed by Class level 350 and [Dominion of the Horizonless Hunt] (msg 0154).

## FIGHT-ASC-0177 — Causal-sight attack demonstration on Umbra
Start: TX-ASC-20261019-003 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-003/shard-001_messages-0001-0073.md msg 0030 — "Want to see what it looks like if I attack you?"
End:   TX-ASC-20261019-003 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-003/shard-001_messages-0001-0073.md msg 0035 — "I would like it formally recorded that your bullshit is substantially worse when visible."
Kind: test · Who: Phill, Umbra · Watching: Jake (sharing Phill's causal sight), Mira, Art, Artemis, Novi, Sylphie
Location: Mountainside after the second mountain race
Outcome: Phill lands a harmless Step-strike on Umbra's upper arm, then a multi-Step punch to her jaw with its consequence severed; through borrowed causal sight Umbra watches each attack form before impact.
Tags: #umbra #causal-sight #consequence-severance #step #phill-bullshit
Source: Raw transcript (sealed live spool Part 15). Only Jake and Umbra hold the causal sight; the others see the physical events.

## FIGHT-ASC-0178 — Attack-relationship suppression on Jake and Umbra
Start: TX-ASC-20261019-003 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-003/shard-001_messages-0001-0073.md msg 0038 — "Both of you, try to hit me"
End:   TX-ASC-20261019-003 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-003/shard-001_messages-0001-0073.md msg 0041 — "Jake: “That one I’m never calling effortless again.”"
Kind: test · Who: Phill, Jake, Umbra · Watching: Mira, Art, Artemis, Novi, Sylphie
Location: Mountainside after the second mountain race
Outcome: Phill suppresses every causal link between Jake and Umbra and the concept of attacking him, so neither can make a movement count as an attack; he releases it, saying it takes most of his threads.
Tags: #jake #umbra #attack-suppression #censorship-bar-over-causality #phill-bullshit
Source: Raw transcript (sealed live spool Part 15).

## FIGHT-ASC-0179 — Pretend-assassin capture of Art
Start: TX-ASC-20261019-004 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-004/shard-001_messages-0001-0039.md msg 0007 — "Art, can I keep using you as a pretend assassin?"
End:   TX-ASC-20261019-004 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-004/shard-001_messages-0001-0039.md msg 0008 — "Umbra: “I think I now understand several additional ways I can fail.”"
Kind: test · Who: Phill, Art (pretend assassin) · Watching: Umbra, Jake, Mira, Artemis, Novi, Sylphie
Location: Mountainside after the second mountain race (Part 16 continues the Part 15 scene)
Outcome: Phill traces Art's seeking connection, queries its intent, identifies her, and pulls her through it into his arms with a blade at her throat, then kisses her cheek.
Tags: #art #umbra #spy-challenge #connection-fishing #pretend-assassin
Source: Raw transcript (sealed live spool Part 16). A consenting capture demonstration, so kind is test.

## FIGHT-ASC-0183 — Umbra's solo Nightmare Domain test
Start: TX-ASC-20261019-027 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-027/shard-001_messages-0001-0019.md msg 0014 — "*the world around umbra vanishes into darkness, every connection to movement or action suppressed entirely"
End:   TX-ASC-20261020-015 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-015/shard-001_messages-0001-0027.md msg 0006 — "Umbra: “End it.”"
Kind: test · Who: Phill (domain caster), Umbra · Watching: Goddess Artemis, Jake, Mira, Novi, Art, Sylphie
Location: mountainside outside Phill's Nightmare Domain
Outcome: Umbra climbs in steps from light pressure (60% of Artemis's level at msg 0016) through 80% and 90% to the level Artemis endured, asks Phill to "Hold it here" for a minute, then ends it herself ("I’ve got what I wanted." / "End it."); the domain vanishes and Phill catches her.
Tags: #umbra #nightmare-domain #consent #hold-not-stop #novi
Source: Starts in owner gap-repair package `TX-ASC-20261019-027` (fills `GAP-ASC-20261019-005`; assistant line breaks flattened, wording exact) and continues in sealed Part 17, `TX-ASC-20261020-015`, from msg 0001 ("*i continue to 80% of what Artemis experienced*"). Non-attacking, consent-bounded test: Artemis's level was Umbra's initial ceiling and "stop" would end it (msgs 0010–0011). Added after this index was first committed, so it takes the next free ID while sitting here in story order.

## FIGHT-ASC-0180 — Group Nightmare Domain test (start is in Part 17)
Start: TX-ASC-20261020-015 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-015/shard-001_messages-0001-0027.md msg 0017 — "Okay, 3,2,1, nightmare domain"
End:   TX-ASC-20261019-008 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-008/shard-001_messages-0001-0010.md msg 0009 — "The instant Jake, Mira, and Art stated their limits, the domain released them."
Kind: test · Who: Phill (domain caster), Jake, Mira, Art, Goddess Artemis, Novi (separate inner dome, gentler curve) · Watching: Umbra
Location: Mountainside recovery area, inside Phill's Nightmare Domain dome
Outcome: Novi stops early and Phill walks her out; Jake, Mira and Art reach the old 100% step (Artemis's earlier yield level, rescaled at TX-008 msg 0010 to official 70%), state their limits and are released at once onto the futon, while Artemis chooses to continue.
Tags: #nightmare-domain #consent #novi #jake #qualitative-change
Source: Raw transcript (sealed Part 17 `TX-ASC-20261020-015` msgs 0017–0024, then live captures CAP-000001 to 000004, `TX-ASC-20261019-005` to `-008`). Novi's run ends in TX-ASC-20261019-007 msgs 0006–0009. The percentages before TX-008 msg 0010 are on the old informal scale.

## FIGHT-ASC-0181 — Artemis's solo Nightmare Domain test to 85%
Start: TX-ASC-20261019-008 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-008/shard-001_messages-0001-0010.md msg 0010 — "This is officially 70% the next will be 75%"
End:   TX-ASC-20261019-025 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-025/shard-001_messages-0001-0012.md msg 0010 — "Artemis appeared in the pillow pile and immediately regained full control"
Kind: test · Who: Phill (domain caster), Goddess Artemis · Watching: Umbra, Jake, Mira, Art, Novi
Location: Mountainside recovery area, inside Phill's Nightmare Domain dome
Outcome: On the rescaled curve Artemis climbs to 85% and holds there by choice (Phill joins her inside the dome), then stops once she has learned what she wanted; Phill releases her to the pillow pile and surrounds himself with a no-Artemis zone.
Tags: #nightmare-domain #artemis #eighty-five #luthien-beren #consent
Source: Raw transcript spanning TX-ASC-20261019-008 to -025: through TX-009 to TX-017 and TX-019, plus gap repairs TX-024 and TX-025 (TX-018 is maintenance only). GAP-ASC-20261019-006, between TX-013 and TX-014, covers only /transcript maintenance messages. The people outside cannot hear inside and learn what happens through Phill's relays.

## FIGHT-ASC-0182 — Villy's Nightmare Domain test (retained to 90%)
Start: TX-ASC-20261019-022 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-022/shard-001_messages-0001-0058.md msg 0024 — "i raise my hand and a dome forms around Villy."
End:   TX-ASC-20261019-023 canons/ASCENDANT/transcripts/sessions/2026-10-19/TX-ASC-20261019-023/shard-001_messages-0001-0039.md msg 0037 — "So the percentage is measuring **your output**, not a linear scale of suffering."
Kind: test · Who: Phill (domain caster), Villy · Watching: Jake, Mira, Art, Goddess Artemis, Umbra, Novi (TX-022 only)
Location: Inside Phill's Nightmare Domain dome, watched by the group through a System window
Outcome: Villy climbs to 90% and holds there by his own choice at the end of the retained text; a later package (TX-ASC-20261020-001) has him say he voluntarily spent time at 99%.
Tags: #villy #nightmare-domain #hold-not-stop #ninety #consent
Source: Raw transcript (CAP-018 to CAP-019). Retained only to 90%: the climb to 99% and Villy's stop are not in any package, and no GAP record covers that span (CP025 says the exact text is unavailable). Only Phill hears Villy inside the dome.


## FIGHT-ASC-0185 — Phill (shadow armour) vs. Mira — circle-boundary boss fight
Start: TX-ASC-20261020-005 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-005/shard-001_messages-0001-0031.md msg 0030 — "Mira: “Whenever you’re ready.”"
End:   TX-ASC-20261020-006 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-006/shard-001_messages-0001-0031.md msg 0013 — "Mira: “...Yes.”"
Kind: test · Who: Phill (shadow armour, shadow foxes), Mira · Watching: Jake, Art, Artemis, Umbra, Novi
Location: Nevermore inn grounds, inside a circle Mira drew herself
Outcome: Mira, pinned in shadow, is licked by Phill's shadow fox; two tiny foxes (Fen and Jen) emerge and playfight in front of her, and she concedes ("I want it on record that I object to the methodology."). She reappears bruised; the armour melts back into Phill.
Tags: #mira #shadow-armour #circle-challenge #fen #jen #shadow-fox #concession
Source: Raw transcript. Rules set at `TX-ASC-20261020-005` msgs 0017–0030 (Mira wins if any part of Phill crosses the circle or she genuinely breaches the armour; the edge is fixed in space even if the line is destroyed). The body of the fight between msg 0030 and `TX-ASC-20261020-006` msg 0001 is not in the retained transcript (`GAP-ASC-20261022-001`); never reconstruct it. A bounded consenting test, so kind is test.

## FIGHT-ASC-0186 — Umbra's pre-restriction baseline assessment of Phill
Start: TX-ASC-20261020-007 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-007/shard-001_messages-0001-0030.md msg 0016 — "*Umbra moved first.*"
End:   TX-ASC-20261020-007 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-007/shard-001_messages-0001-0030.md msg 0026 — "Umbra: “You pass.”"
Kind: test · Who: Umbra, Phill · Watching: Jen (on Phill's shoulder)
Location: a quieter training space away from the Nevermore inn
Outcome: Phill answers Umbra's escalating knife feints with Valdemar-style minimal mana redirection and early interruption, then adds [Instincts of the Unwritten Hunt], "the Hunt takes what is given" (user's wording) and [Convergence of the Relentless Hunt]. Umbra passes him and names the limit: "Your efficiency is bounded by your map."
Tags: #umbra #baseline #academy-prep #valdemar-technique #pre-memory-restriction
Source: Raw transcript. Intercut with Jake briefing Caleb on the contract (msgs 0007–0010). Before the memory restriction; not evidence that it had happened.

## FIGHT-ASC-0184 — Academy padded-knife close-range baseline
Start: TX-ASC-20261020-010 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-010/shard-001_messages-0001-0118.md msg 0068 — "*He raised one padded training knife.*"
End:   TX-ASC-20261020-010 canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-010/shard-001_messages-0001-0118.md msg 0082 — "The padded knife had never reached him."
Kind: test · Who: Academy instructor vs Phill as "Jake" (his undercover-exercise cover name)
Location: Academy physical-baseline training room
Outcome: Three slow, telegraphed padded-knife attacks are avoided or redirected; final escape roll creates space, though technique needs improvement. No serious injury. Instructor emphasizes survival and disengagement over winning.
Tags: #academy #assessment #padded-knife #undercover-exercise
Source: `TX-ASC-20261020-010` shard-001 msgs 0068–0082. "Jake" is restricted Phill's cover name in the active exercise (Jake Thayne is "Charlie"), so the trainee is Phill.

## FIGHT-ASC-0187 — Umbra's shadow-construct authority test of Phill's blade
Start: TX-ASC-20261025-004 canons/ASCENDANT/transcripts/sessions/2026-10-25/TX-ASC-20261025-004/shard-001_messages-0001-0082.md msg 0065 — "Thank you mistress *i take the blade, study it, and form my own"
End:   TX-ASC-20261025-004 canons/ASCENDANT/transcripts/sessions/2026-10-25/TX-ASC-20261025-004/shard-001_messages-0001-0082.md msg 0068 — "Umbra watches the construct again as Phill reinforces it"
Kind: test · Who: Umbra, Phill (as a Court "recruit" in the role-play) · Watching: nobody
Location: a private room (Phill's by the last stated scene change)
Outcome: Phill forms a shadow blade from overlapping definitions backed by his personal authority; Umbra presses with shadow mana, intent ("Become dull"), redefinition ("Tool", "Decoration", "Object") and authority, and the blade holds; she recognises an ownership claim she had not taught and stops. Bounded consenting construct-stability exercise, no harm.
Tags: #umbra #phill #authority #shadow-blade #construct-stability #role-play
Source: `TX-ASC-20261025-004` msgs 0061–0082 (Umbra's demonstration at 0064). Umbra learns of his personal authority only after the test (msgs 0069–0076).

## FIGHT-ASC-0188 — Academy self-defence class: balance-under-pressure partner drills
Start: TX-ASC-20261027-001 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-001/shard-001_messages-0001-0100.md msg 0056 — "The instructor nodded.Instructor: “Good. Keep your knees relaxed.”"
End:   TX-ASC-20261027-001 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-001/shard-002_messages-0101-0168.md msg 0103 — "Vi accepted Phill's hand and rose to her feet"
Kind: test · Who: Phill (as "Jake", skills/instincts sealed) vs instructor, then Phill and Vi (Umbra) as partners · Watching: Charlie, Eli, other Academy students
Location: Academy training wing, self-defence classroom mats
Outcome: Phill learns to recover balance by relying on the stumble-catch instinct and his threads; he then guides Vi, finds and exploits her mistakes (feet too close, weight over-committed), and she improves; he kisses her when she falls (a joke promise). Safe, unskilled, no serious injury.
Tags: #academy #self-defence #balance #vi #novice #sparring-prep
Source: `TX-ASC-20261027-001` msgs 0049–0103. The class also covers safe falling (msgs 0101–0168) which is not scored here.

## FIGHT-ASC-0189 — Phill vs. Umbra: courtyard shadow-control spar before Court operatives
Start: TX-ASC-20261027-007 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-007/shard-002_messages-0101-0169.md msg 0108 — "*I wrap myself in shadow skin, and steal control of the shadows from her and send them back towards her."
End:   TX-ASC-20261027-008 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-008/shard-001_messages-0001-0099.md msg 0013 — "Umbra gives him a short nod.Umbra: "Agreed."She turns toward the courtyard"
Kind: spar · Who: Phill (shadow skin, then integrated shadow armour), Umbra · Watching: about twenty Court operatives and Court members (a courtyard cleared by Umbra)
Location: a courtyard inside the Court of Shadows
Outcome: Phill matches and redirects her shadow strands, binds her and kisses her nose; she flattens the courtyard's shadows and he dodges; he challenges her to fight as Umbra and, in armour with tenfold gravity from his authority, captures her arm, spikes her throat and collars her with a hunter/prey condition. Umbra concedes that exchange, then reverses the condition by changing what the relationship means (entering control voluntarily, pinning him), and the two call it and reopen the courtyard. Used as a lesson for the operatives.
Tags: #umbra #phill #shadow-control #authority #collar #lesson #operatives #shadow-armour
Source: `TX-ASC-20261027-007` msgs 0076–0169 (chase from 0076, spar from 0108); `TX-ASC-20261027-008` msgs 0001–0013. The collar is a real, state-dependent condition, not decoration.

## FIGHT-ASC-0190 — Basic no-abilities spar: Phill vs. a Court operative
Start: TX-ASC-20261027-008 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-008/shard-001_messages-0001-0099.md msg 0018 — "*I take a stance* Whenever you're ready"
End:   TX-ASC-20261027-008 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-008/shard-001_messages-0001-0099.md msg 0021 — "The operative settles into the rhythm Phill gives him."
Kind: spar · Who: Phill, one Court operative (unnamed) · Watching: Umbra, other operatives
Location: the same Court courtyard
Outcome: With no skills, shadows, authority or equipment tricks, Phill lets the operative set the rhythm, yields and checks conventionally, teaches him to rely on contact, then steps round an over-committed cross into a held rear choke without cranking it; the lesson is structure, expectation and over-commitment. No injury.
Tags: #court-operative #basic-spar #no-abilities #structure #lesson
Source: `TX-ASC-20261027-008` msgs 0017–0022.

## FIGHT-ASC-0191 — "Kill me": operatives' attempts on Phill
Start: TX-ASC-20261027-008 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-008/shard-001_messages-0001-0099.md msg 0066 — "Good.  You will not be harmed in any way. This isn't clever wordplay or a t"
End:   TX-ASC-20261027-008 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-008/shard-001_messages-0001-0099.md msg 0069 — "The operative with the blade studies Phill for one last moment.Then they move."
Kind: test · Who: Phill vs a Court operative with a blade (others offered) · Watching: Umbra, operatives
Location: the Court courtyard
Outcome: Phill, at full combat speed, negates damage connections; a blade across his throat cuts but leaves no wound, blood or consequence. The demonstration is stopped there; Umbra agreed not to retaliate and Phill would not allow her to. He later says Villy told him he could destroy his body and probably his true soul but would not trust that as final.
Tags: #court-operative #negation #damage-immunity #consent #demonstration #causal-rejection
Source: `TX-ASC-20261027-008` msgs 0064–0075. Only a knife attempt is on the page.

## FIGHT-ASC-0192 — Villy's graduated soul-pressure training of Phill
Start: TX-ASC-20261027-010 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-010/shard-001_messages-0001-0099.md msg 0033 — "The senior healer gives Phill a look of pure professional innocence."
End:   TX-ASC-20261027-010 canons/ASCENDANT/transcripts/sessions/2026-10-27/TX-ASC-20261027-010/shard-002_messages-0100-0142.md msg 0118 — "The Malefic Viper lets the pressure fade completely this time."
Kind: test · Who: Villy (the Malefic Viper, applying non-destructive pressure), Phill · Watching: Umbra, a senior healer and medics
Location: the Court's medical wing
Outcome: Over many hours Villy raises spiritual pressure in increments; Phill clears only the fatigue and keeps the strain, learns counter-pressure, a passive ambient presence and localised pressure nodes; he gains the title [The Soul That Refused to Tire]. Villy's estimate of his passive spiritual resistance rises from good B-grade to solid or mid A-grade. Never damaging; Phill ends it ("Shall we move onto other areas for now?").
Tags: #villy #soul-pressure #soul-tempering #ambient-presence #title #medical-wing #consent
Source: `TX-ASC-20261027-010` msgs 0031–0142. The hours between are summarised in the scene.

## FIGHT-ASC-0193 — Umbra vs. one hundred tiny Phills — Mira's wooden-spoon dare
Start: TX-ASC-20261102-006 canons/ASCENDANT/transcripts/sessions/2026-11-02/TX-ASC-20261102-006/shard-001_messages-0001-0100.md msg 0030 — "The common room sprang into being in an instant"
End:   TX-ASC-20261102-006 canons/ASCENDANT/transcripts/sessions/2026-11-02/TX-ASC-20261102-006/shard-001_messages-0001-0100.md msg 0048 — "The simulation registered the room cleared."
Kind: other · Who: Umbra (no skills or weapons; a wooden spoon) vs. one hundred simulated tiny Phills with tiny spoons · Watching: Phill, Mira, Jake Thayne, Caleb, Art, Artemis, Eve (on screens)
Location: a simulated common room with mouseholes in Phill's soul space
Outcome: The replicas develop crude doctrine, then quiet trial-and-error tactics; a rug pull puts Umbra on one knee under twenty of them and she switches the spoon to her other hand. She funnels them with furniture and clears all one hundred; the last sets down his spoon ("Reasonable.").
Tags: #umbra #tiny-phills #dare #wooden-spoon #simulation #soul-space #mira
Source: `TX-ASC-20261102-006` msgs 0027–0048 (Mira's dare 0028; owner OOC on replica portrayal 0039–0042: the replicas are limited behavioural echoes of Phill, not comic relief). A dare inside Phill's soul space, where no permanent injury is possible.

## FIGHT-ASC-0194 — Phill vs. Jake Thayne under the corridor wards, two rounds
Start: TX-ASC-20261112-012 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-012/shard-001_messages-0001-0016.md msg 0002 — "Jake's grin changes the instant the memory blockers lift."
End:   TX-ASC-20261112-012 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-012/shard-001_messages-0001-0016.md msg 0010 — "Jake: "Worth it.""
Kind: spar · Who: Phill, Jake Thayne (both suppressed to pre-System strength and speed; experience blockers removed) · Watching: Umbra, Artemis
Location: Phill's facility training room
Outcome: Phill wins both rounds: a wrist counter against Jake's body lock, then (after teaching it) a diagonal draw and hip throw when Jake offers his wrist as bait.
Tags: #jake #wards #no-skills #technique #wrist-counter #hip-throw
Source: `TX-ASC-20261112-012` msgs 0001–0010 (callback 206). Owner: Jake is still peak C-grade.

## FIGHT-ASC-0195 — Phill vs. a young Valhal warrior
Start: TX-ASC-20261112-014 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-014/shard-001_messages-0001-0014.md msg 0010 — "The warrior studies Phill's stance."
End:   TX-ASC-20261112-014 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-014/shard-001_messages-0001-0014.md msg 0012 — "Artemis: "Clean knockdown. Phill wins.""
Kind: spar · Who: Phill, a young Valhal warrior (both warded) · Watching: Valdemar, the Valhal delegation, Umbra, Mira, Artemis (referee), Jake, Caleb
Location: Phill's facility training hall
Outcome: Phill wins in under two seconds: he steps forward and off-line into the warrior's body-lock entry and kicks out the near foot.
Tags: #valhal #wards #no-skills #foot-sweep #tournament-warmup
Source: `TX-ASC-20261112-014` msgs 0007–0012 (callback 207).

## FIGHT-ASC-0196 — Phill vs. a Valhal senior instructor
Start: TX-ASC-20261112-014 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-014/shard-001_messages-0001-0014.md msg 0014 — "The senior instructor smiles and steps onto the mat."
End:   TX-ASC-20261112-015 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-015/shard-001_messages-0001-0008.md msg 0002 — "He rotates cleanly over Phill and lands in a controlled breakfall."
Kind: spar · Who: Phill, a Valhal senior instructor (both warded) · Watching: Valdemar, the delegation, the tournament field
Location: Phill's facility training hall
Outcome: Phill wins: a rising pull and feinted turn draw counter-pressure, he releases all resistance, drops under the arm and throws the instructor over his hip.
Tags: #valhal #wards #no-skills #hip-throw #release
Source: `TX-ASC-20261112-014` msgs 0013–0014 and `-015` 0001–0004 (callback 207).

## FIGHT-ASC-0197 — Technique Tournament QF1: Valdemar vs. Artemis
Start: TX-ASC-20261112-015 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-015/shard-001_messages-0001-0008.md msg 0008 — "Artemis and Valdemar face each other across the mat."
End:   TX-ASC-20261112-016 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-016/shard-001_messages-0001-0006.md msg 0004 — "Umbra: "Clean knockdown. Valdemar wins.""
Kind: spar · Who: Valdemar, Artemis (both warded) · Watching: the tournament field, the Valhal delegation, Saelira and Aven
Location: Phill's facility training hall
Outcome: Valdemar wins after Artemis makes him hop on one leg; he redirects her momentum across her supporting leg.
Tags: #tournament #valdemar #artemis #wards #no-skills
Source: `TX-ASC-20261112-015` 0005 – `-016` 0004 (callback 208).

## FIGHT-ASC-0198 — Technique Tournament QF2: Caleb vs. Mira
Start: TX-ASC-20261112-016 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-016/shard-001_messages-0001-0006.md msg 0006 — "Mira and Caleb step onto the mat."
End:   TX-ASC-20261112-016 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-016/shard-001_messages-0001-0006.md msg 0006 — "Umbra: "Clean knockdown. Caleb wins.""
Kind: spar · Who: Caleb Thayne, Mira (both warded) · Watching: the tournament field
Location: Phill's facility training hall
Outcome: Caleb wins with a controlled trip across her supporting leg.
Tags: #tournament #caleb #mira #wards #no-skills
Source: `TX-ASC-20261112-016` msgs 0005–0006 (callback 208).

## FIGHT-ASC-0199 — Technique Tournament QF3: Umbra vs. Villy
Start: TX-ASC-20261112-017 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-017/shard-001_messages-0001-0006.md msg 0002 — "Artemis steps forward to referee."
End:   TX-ASC-20261112-017 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-017/shard-001_messages-0001-0006.md msg 0006 — "Artemis: "Clean knockdown. Umbra wins.""
Kind: spar · Who: Umbra, Villy (both warded; no poison) · Watching: Phill, Saelira, Aven, the tournament field
Location: Phill's facility training hall
Outcome: Umbra wins: she trains Villy's pressure response and then changes it once he relies on it.
Tags: #tournament #umbra #villy #wards #no-skills
Source: `TX-ASC-20261112-017` msgs 0001–0006 (callback 208).

## FIGHT-ASC-0200 — Technique Tournament QF4: Phill vs. Jake Thayne
Start: TX-ASC-20261112-018 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-018/shard-001_messages-0001-0006.md msg 0002 — "Artemis: "Gentlemen. Ready?""
End:   TX-ASC-20261112-018 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-018/shard-001_messages-0001-0006.md msg 0006 — "Artemis: "Clean knockdown! Phill wins!""
Kind: spar · Who: Phill, Jake Thayne (both warded) · Watching: the tournament field
Location: Phill's facility training hall
Outcome: Phill wins with his refined, reset-free technique: the trip becomes a redirection across Jake's new base. Jake opened with his own attack for the first time ("Learn how to win").
Tags: #tournament #jake #wards #no-skills #combat-model
Source: `TX-ASC-20261112-018` msgs 0001–0006 (callback 208).

## FIGHT-ASC-0201 — Technique Tournament SF1: Caleb vs. Valdemar
Start: TX-ASC-20261112-019 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-019/shard-001_messages-0001-0010.md msg 0002 — "Caleb settles into a low, balanced stance."
End:   TX-ASC-20261112-020 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-020/shard-001_messages-0001-0008.md msg 0002 — "Artemis: "Clean knockdown! Caleb wins!""
Kind: spar · Who: Caleb Thayne, Valdemar (both warded) · Watching: the tournament field, the Valhal delegation
Location: Phill's facility training hall
Outcome: Caleb wins: told to "fight him like you deal with my bullshit", he stops overthinking, moves with Valdemar's reversal and catches his supporting ankle. Caleb advances to the final.
Tags: #tournament #caleb #valdemar #wards #no-skills #new-valdemar
Source: `TX-ASC-20261112-019` 0002 – `-020` 0002 (callback 208).

## FIGHT-ASC-0202 — Technique Tournament SF2: Phill vs. Umbra
Start: TX-ASC-20261112-020 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-020/shard-001_messages-0001-0008.md msg 0006 — "Umbra's fingertips meet Phill's."
End:   TX-ASC-20261112-021 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-021/shard-001_messages-0001-0006.md msg 0002 — "Artemis: "Clean knockdown! Phill wins!""
Kind: spar · Who: Phill (in Umbra's own stance, adapted), Umbra (both warded) · Watching: the tournament field
Location: Phill's facility training hall
Outcome: Phill wins. He spends the exchange cancelling her options until she commits to exploiting his expected elbow deflection, then doesn't deflect: foot behind her rear foot, half crouch, palm to chest, rising push. Umbra: "...You pushed me." Phill advances to the final against Caleb.
Tags: #tournament #umbra #wards #no-skills #simple-answer
Source: `TX-ASC-20261112-020` msgs 0003–0008 and `TX-ASC-20261112-021` msgs 0001–0002 (callbacks 208–209).

## FIGHT-ASC-0203 — Technique Tournament final: Phill vs. Caleb (retconned)
Start: TX-ASC-20261112-022 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-022/shard-001_messages-0001-0015.md msg 0004 — "The training hall quieted as Caleb stepped onto the mats opposite Phill."
End:   TX-ASC-20261112-023 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-023/shard-001_messages-0001-0018.md msg 0016 — "Artemis: Clean knockdown. Phill wins the tournament!"
Kind: spar · Who: Phill (Bloodline pulse, [Sovereign of the Hunt]; all 2,048 threads), Caleb Thayne (both warded) · Watching: the tournament field, Valhal delegation, Saelira, Aven
Location: Phill's facility training hall
Outcome: Phill wins the tournament in a few seconds: one step off Caleb's checking hand that also places his foot outside Caleb's supporting leg, then elbow and shoulder control and a hip turn. Six adjustments, none wasted. The first, evenly matched version in CAP 117 (`-022` 0009–0012) is superseded by owner ruling.
Tags: #tournament #final #caleb #bloodline #threads #retcon
Source: `TX-ASC-20261112-022` 0003–0008 (opening, Bloodline pulse) and `TX-ASC-20261112-023` 0016 (retconned fight); owner ruling `-022` 0015 (callbacks 210–211).

## FIGHT-ASC-0204 — Lantern District simulation: Umbra vs. a Valhal instructor (concealed objectives)
Start: TX-ASC-20261112-029 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-029/shard-001_messages-0001-0010.md msg 0008 — "The training hall begins to change."
End:   TX-ASC-20261112-032 canons/ASCENDANT/transcripts/sessions/2026-11-12/TX-ASC-20261112-032/shard-001_messages-0001-0004.md msg 0004 — "The simulated city dissolves."
Kind: trial · Who: Umbra, a Valhal instructor (identities concealed from each other; abilities scaled to an agreed ceiling), plus a simulated assassin · Watching: Phill, Valdemar, Caleb, Artemis, Villy, Saelira, Aven, Jake, Valhal warriors
Location: a simulated river city in Phill's facility training hall
Outcome: Both objectives met. Umbra extracted the witness Elira Voss and the original order (CV-17-041) alive and unexposed, and took down the simulated assassin in under two seconds (alive, suicide capsule removed). The instructor disarmed the chapel device and delivered the original to the authenticated courier at the boundary, with 14 s left. In the debrief the participants evaluate their own choices; the Caleb-corrects-Umbra exchange was removed by owner ruling (`ALT-SYNC-20261112-116`).
Tags: #umbra #valhal #simulation #objectives #assassin #negotiation
Source: `TX-ASC-20261112-029` 0008 – `-032` 0004 (callbacks 215–216); owner additions `-029` 0009 (identity concealment) and `-030` 0003 (the assassin).

## FIGHT-ASC-0205 — Caleb vs. Eirik: courier-depot retrieval (three cases, Steve)
Start: TX-ASC-20261113-001 canons/ASCENDANT/transcripts/sessions/2026-11-13/TX-ASC-20261113-001/shard-001_messages-0001-0030.md msg 0028 — "The training hall shifted as Phill teleported both competitors"
End:   TX-ASC-20261113-004 canons/ASCENDANT/transcripts/sessions/2026-11-13/TX-ASC-20261113-004/shard-001_messages-0001-0016.md msg 0014 — "Genuine objective extracted with 3 seconds remaining."
Kind: trial · Who: Caleb Thayne (thief) vs. Eirik of Valhal (defender; modest physical advantage; abilities on) · Watching: Phill, Umbra, Valdemar, Villy, Jake, Artemis, Mira, Saelira, Aven, Valhal delegation
Location: Phill's facility training hall (simulation)
Outcome: Caleb wins with 3 s left: he takes the genuine cylinder from under Eirik's armour after watching him confirm it, tears free of a waist lift, and leaves jacket and boot behind. Eirik clipped Caleb with a decoy case (bonus objective, admitted), used [Emergency Route Lockdown] well, and went through a load-bearing wall. Debrief: Caleb wasted 15 minutes; Eirik revealed the real case; "why not just bear hug him for 20 seconds?"
Tags: #caleb #eirik #valhal #simulation #objective #steve #trial
Source: `TX-ASC-20261113-001` 0017 – `-005` 0012 (callbacks 218–221); CAP 119–120 overlap. Owner OOC `-004` 0003 (Steve hijacking; Caleb wasting time) corrected the second half.

## FIGHT-ASC-0206 — Three-way vault extraction: Phill vs. Umbra vs. Valdemar
Start: TX-ASC-20261113-006 canons/ASCENDANT/transcripts/sessions/2026-11-13/TX-ASC-20261113-006/shard-001_messages-0001-0012.md msg 0006 — "Deployment Point Alpha — 30:00"
End:   TX-ASC-20261113-010 canons/ASCENDANT/transcripts/sessions/2026-11-13/TX-ASC-20261113-010/shard-001_messages-0001-0016.md msg 0008 — "Transcendent skills used: None"
Kind: trial · Who: Phill (no Transcendent skills, by his own choice), Umbra, Valdemar (physical stats equalised; other skills on; automaton security) · Watching: Jake, Caleb, Villy, Eirik and the hall
Location: a randomised high-tech facility in Phill's training hall
Outcome: Phill wins. He took over the security network (`EXP-ASC-0181`), cut and repaired the vault, and was back at Alpha about 8½ minutes in. There he waited in a sealed, lit, foam-ringed bunker. Valdemar fought rerouted patrols, was foamed and nearly hit by a lift, and punched the empty vault until the end. Umbra was foamed, found the repaired vault and broke in through the ceiling. Phill pinned her with a shadow wave and tendrils, impaled her reaching hand with a shadow spike from the armour and slammed her into the wall; she yielded ("You beat me. Fairly"). He carried her across the line; 18 min 08 s elapsed (owner ruling).
Tags: #phill #umbra #valdemar #vault #simulation #shadow-armour #no-transcendent #trial
Source: `TX-ASC-20261113-005` 0015 – `-010` 0008 (callbacks 222–224).

## FIGHT-ASC-0207 — Phill vs. a veteran Valhal instructor: colosseum duel (no tricks that trivialise it)
Start: TX-ASC-20261114-001 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-001/shard-001_messages-0001-0042.md msg 0024 — "The training hall transformed around them."
End:   TX-ASC-20261114-001 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-001/shard-001_messages-0001-0042.md msg 0038 — "VICTOR — PHILL"
Kind: duel · Who: Phill (shadow armour, two of Umbra's knives, then two short swords; spiritual pressure) vs. the unnamed veteran Valhal instructor (axe; full strength) · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: a simulated colosseum in Phill's facility training hall (death prevention on)
Outcome: Phill wins with a sword under the ribs. Key exchanges: a vanished-and-resummoned knife to break a bind; shadow spikes against a knee; a teleport behind for a calf strike; [Fangs of Desolation] through the axe haft; [The Hunt Takes What Is Given] on the instructor's committed counter. Owner OOC before the fight (`-001` 0019) re-grounded power scaling: Phill is a fresh B-grade, far from Valdemar's level, and Valhal's warriors are not meek; the fight was replayed (0022).
Tags: #phill #valhal #instructor #duel #shadow-armour #simulation
Source: `TX-ASC-20261114-001` 0017–0038 (callback 226); owner OOC 0019, replay 0021–0022.

## FIGHT-ASC-0208 — Phill vs. the same instructor: "can't be bothered" rounds (stored force, the arrow, the stolen axe)
Start: TX-ASC-20261114-002 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-002/shard-001_messages-0001-0044.md msg 0005 — "*i put away my swords"
End:   TX-ASC-20261114-002 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-002/shard-001_messages-0001-0044.md msg 0030 — "I liked you better when you were stabbing me."
Kind: demonstration · Who: Phill vs. the veteran instructor · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: the simulated colosseum
Outcome: Phill wins every round without a real exchange. Round 1: he absorbs the full force of the first strike, phases through the second with the [Odyssey Suit], then taps the instructor's chest and releases the stored force. Round 2: one arrow layered through [The Hunt Has No Prescribed Form] (reinforcement, concealment, [Stride Through Cause and Connection], [The Hunt Takes What Is Returned]) turns the block into extra force. Round 3: he teleports the axe out of the instructor's hand twice. His answer to protecting an armoury: more Authority than Phill, present to contest it (owner OOC 0073: Authority is rare; Phill is an anomaly). The instructor wants a rematch against the bow.
Tags: #phill #valhal #instructor #authority #archery #odyssey-suit #demonstration
Source: `TX-ASC-20261114-001` 0047 – `-002` 0030 (callback 226).

## FIGHT-ASC-0209 — Phill vs. Valdemar: "show me how hard is good" (B-grade output, no Authority, no teleporting, no Transcendences)
Start: TX-ASC-20261114-003 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-003/shard-001_messages-0001-0026.md msg 0006 — "THERE'S THE LITTLE BASTARD WHO WALKED INTO MY HALL AND DEMANDED A FIGHT!"
End:   TX-ASC-20261114-004 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-004/shard-001_messages-0001-0020.md msg 0002 — "Swing hard good. Apparently swing smart even fucking better."
Kind: duel · Who: Phill (heavy shadow armour, greatsword, boosting skill, 2,048 threads) vs. Valdemar (restricted to B-grade output, golden aura) · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: the simulated colosseum
Outcome: Phill wins on a fatal simulated injury. He advances into the axe, swaps grips to slam the hilt into Valdemar's jaw and cuts the axe arm; drops the greatsword to seize the haft; phases the limbs Valdemar is levering; and lands a reinforced roundhouse. He crushes Valdemar between two shadow walls with a thunderclap pressure wave, then threads a shadow haft through the broken axe head and hurls it back into his upper chest. Owner OOC: re-ground to his earlier armour fights and current stats (0093); **Valdemar is human, famously so** (0101); check lore for Valdemar's aura and response to damage (0109). Valdemar: "He fought, adapted, got inside my guard, exploited my mistakes."
Tags: #phill #valdemar #duel #shadow-armour #threads #valhal
Source: `TX-ASC-20261114-003` 0005 – `-004` 0004 (callback 227).

## FIGHT-ASC-0210 — Assassination: Phill vs. Runa's defence of civilians (Kjell and Siv as secret allies)
Start: TX-ASC-20261114-004 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-004/shard-001_messages-0001-0020.md msg 0014 — "Space folds."
End:   TX-ASC-20261114-005 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-005/shard-001_messages-0001-0010.md msg 0010 — "Which, I suspect, is rather the point."
Kind: trial · Who: Phill (assassin; all normal abilities and equipment, no Transcendences or teleportation) vs. Runa (Valhal defensive instructor; full skill set; designed the defence), with Kjell and Siv, chosen privately · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: a defensive valley-and-underground site Runa designed in the training hall simulation
Outcome: Phill kills three people under Runa's protection, Runa included, in about 75 seconds. He never sees the preparation (a shadow wall). Marked arrows ([Archery of the Unwritten Hunt], [The Hunt Has No Prescribed Form] carrying [Unseen Hunter Beyond Notice] and [Mark of the Relentless Hunter]) find every target. Desolation-laden volleys strip the defences while he moves in, phasing through rock. He floods the chamber with [Dominion of the Horizonless Hunt] and soul pressure, passes straight through Runa and fires an imbued knife at the fleeing civilian. Debrief: the arrows and the infiltration were one attack, not two phases.
Tags: #phill #runa #kjell #siv #valhal #assassination #archery #simulation #trial
Source: `TX-ASC-20261114-004` 0007 – `-006` 0008 (callback 228).

## FIGHT-ASC-0211 — Defence: Phill, Umbra and Jake protect six civilians vs. Runa, Siv and Kjell (cards, Blackjack and "Goodbye, Kjell")
Start: TX-ASC-20261114-007 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-007/shard-001_messages-0001-0014.md msg 0010 — "Phill activates the countdown."
End:   TX-ASC-20261114-011 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-011/shard-001_messages-0001-0016.md msg 0016 — "Defenders victorious"
Kind: trial · Who: Defenders: Phill (commander; never leaves the card table; garrison of shadow soldiers and ten clones each of Phill, Jake and Umbra under manual thread control), Umbra (designed the fortress; roaming security), Jake (hunter-interceptor) · Attackers: Runa, Siv, Kjell · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: a mountain fortress Umbra designed in the training hall simulation
Outcome: Defenders win: 6/6 civilians evacuated with 3:12 left, no breaches. Jake kills Runa after Umbra overloads the attackers' communication network: she pumps mana into the link, then severs it behind the mana so it detonates at the nodes. Umbra stabs Siv. She seals Kjell in an Assassin Trap and pushes it off a ledge ("Goodbye, Kjell"); he frees himself with the release phrase but never reaches the civilians. Phill shares [Unseen Hunter Beyond Notice], [Desolation of the Supporting Link], [Fangs of Desolation] and his connection view with Jake and Umbra as "tactical assets" through Covenants. He loses a card round on purpose and deals the old man a run of terrible Blackjack hands. Owner OOC: the arrows shouldn't have been visible (0188).
Tags: #phill #umbra #jake #runa #siv #kjell #valhal #defence #covenant #assassin-trap #simulation #trial
Source: `TX-ASC-20261114-006` 0011 – `-011` 0016 (callbacks 229–230).

## FIGHT-ASC-0212 — Runa vs. one shadow clone of Umbra ("training wheels off")
Start: TX-ASC-20261114-012 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-012/shard-001_messages-0001-0018.md msg 0018 — "Runa nods once."
End:   TX-ASC-20261114-013 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-013/shard-001_messages-0001-0016.md msg 0004 — "Caleb, I have just been beaten by ONE."
Kind: spar · Who: Runa vs. Phill's shadow construct of Umbra (his combat model; thread-driven; not her authority or independent skills) · Watching: Umbra, Jake, Caleb, Artemis, Mira, Villy, Saelira, Aven, Valdemar, the Valhal delegation
Location: the training mats in Phill's facility
Outcome: The clone beats Runa once its tactical restraints are lifted. Phill reveals the fortress held ten clones each of himself, Jake and Umbra. Real Umbra: a flattering imitation, but missing her personality. Phill: "if I'm in charge of someone's safety, you're not getting fucking close."
Tags: #runa #umbra #shadow-clone #threads #spar
Source: `TX-ASC-20261114-012` 0015 – `-013` 0004 (callback 230).

## FIGHT-ASC-0213 — Phill vs. Jake: knives vs. katars, both under the cartoon violence filter
Start: TX-ASC-20261114-015 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-015/shard-001_messages-0001-0022.md msg 0012 — "The filter settled over Phill and Jake."
End:   TX-ASC-20261114-015 canons/ASCENDANT/transcripts/sessions/2026-11-14/TX-ASC-20261114-015/shard-001_messages-0001-0022.md msg 0022 — "You fucking stamped me."
Kind: spar · Who: Phill (two of Umbra's knives, his favourites) vs. Jake (katars); both see the filtered version · Watching: Umbra, Caleb, Artemis, Mira, Villy, Saelira, Aven
Location: the chess lounge in the training hall
Outcome: Phill wins with a knife that becomes a rubber "OUT!" stamp. Steps: a thrown knife to Jake's foot (it shows as a foam dart); a shadow returns the knife to his hand; a headbutt and a heel kick; an archery-imbued knife into the other thigh; a kick to the injured ankle (Jake "slips on a banana"); a shadow flings the knife into his bicep while Phill lunges. Jake: "the most humiliating technically excellent knife fight I've ever had."
Tags: #phill #jake #spar #filter #knives #katars
Source: `TX-ASC-20261114-015` 0009 – `-016` 0002 (callback 231).

## FIGHT-ASC-0214 — The chess siege: the defenders vs. the Valhal army under Runa and Valdemar
Start: TX-ASC-20261115-001 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-001/shard-001_messages-0001-0035.md msg 0012 — "The countdown reaches zero across the assembled Valhal ranks."
End:   TX-ASC-20261115-002 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-002/shard-001_messages-0001-0033.md msg 0026 — "39. d7# — Checkmate."
Kind: exercise (siege) · Who: Caleb (commander), Jake, Artemis, Phill's twelve shadow archers vs. Valhal (Runa commanding, Valdemar, Kjell, hundreds of warriors); at the board, Phill (White) vs. Umbra · Watching: Mira (referee), Villy, Saelira, Aven, Aeon, Maja, Adam
Location: Phill's defensive facility around the chess lounge
Outcome: **The defenders win when the game ends: 39. d7#**, a Najdorf Sicilian in which Steve, the d-pawn, mates. Mira: "Thirty-nine moves, no illegal moves." None of the defenders is eliminated. Caleb trades the outer ring for time while Runa restricts the retreat routes. Jake is recalled and extracted in an emergency. The archers (EXP-ASC-0196) control the corridors. One teleporting arrow strikes Valdemar's head and a second his knee (EXP-ASC-0197). An officer barrage removes Runa and Kjell. Jake (bishop) takes Umbra's king's bodyguard; Caleb (bishop) falls to Umbra's queen. **Export loss:** `-002` 0010–0012 (moves 30–32, the marks, the barrage) are missing; the owner's FEN before move 32 and later dialogue give the outcome. Afterwards the facility is dissolved except the chess lounge and training hall.
Related: EXP-ASC-0195, EXP-ASC-0196, EXP-ASC-0197
Tags: #chess-siege #valhal #runa #valdemar #caleb #jake #artemis #umbra #chess #exercise
Source: callbacks 237–239.

## FIGHT-ASC-0215 — Valdemar vs. the ankle goblin (one untouchable shin-kicking shadow)
Start: TX-ASC-20261115-003 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-003/shard-001_messages-0001-0052.md msg 0033 — "The shadow kicks him squarely in the shin."
End:   TX-ASC-20261115-003 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-003/shard-001_messages-0001-0052.md msg 0043 — "It blew me a fucking kiss."
Kind: prank · Who: Phill's severed shadow warrior vs. Valdemar · Watching: everyone in the chess lounge
Location: the training hall
Outcome: Valdemar can't touch it (EXP-ASC-0198); it kicks his shin until he comes to the lounge. Phill: "Noone's home, come back tomorrow." The shadow flips Valdemar off. Phill makes him say please ("NOW CALL OFF YOUR FUCKING ANKLE GOBLIN!"). It blows him a kiss and vanishes. Valdemar asks for twelve.
Related: EXP-ASC-0198, FIGHT-ASC-0216
Tags: #valdemar #shadows #severance #prank #comedy
Source: callback 239.

## FIGHT-ASC-0216 — Valdemar vs. twelve untouchable shadows, then varied styles and Shadow Valdemar
Start: TX-ASC-20261115-003 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-003/shard-001_messages-0001-0052.md msg 0047 — "NOW THAT'S A FUCKING INVITATION!"
End:   TX-ASC-20261115-004 canons/ASCENDANT/transcripts/sessions/2026-11-15/TX-ASC-20261115-004/shard-001_messages-0001-0045.md msg 0040 — "Shadow Valdemar catches its original with a perfectly timed sweep."
Kind: training · Status: ongoing at the endpoint · Who: twelve severed shadows (Phill, practising through them) vs. Valdemar · Watching: Umbra, Jake, Artemis, Caleb, Mira, Villy, Saelira, Aven
Location: the training hall
Outcome: Perfect coordination: "one fighter using twelve bodies" puts Valdemar flat on his back. He adapts with a lower, compact stance ("You're trying to control where I can move"). Phill reads while practising the movements through the shadows, and the adapted models improve with Valdemar. Valdemar asks for twenty-four; Phill varies the styles instead (Jake, Umbra, Artemis, Valdemar, Phill, shadow-armour, assassin shadow-armour, variations, Caleb). **Shadow Valdemar** speaks from Phill's model ("FUCK OFF, VILLY!"). No result yet; the fight continues in the background.
Related: EXP-ASC-0198, EXP-ASC-0199, FIGHT-ASC-0215
Tags: #valdemar #shadows #severance #training #models #ongoing
Source: callbacks 239–240.

## FIGHT-ASC-0217 — Phill vs. the Lodestar Matron on a barren world (god-kill)
Start: TX-ASC-20261121-027 canons/ASCENDANT/transcripts/sessions/2026-11-21/TX-ASC-20261121-027/shard-001_messages-0001-0014.md msg 0003 — "*i raise my hand, and with desolation I sever the connections around her"
End:   TX-ASC-20261121-027 canons/ASCENDANT/transcripts/sessions/2026-11-21/TX-ASC-20261121-027/shard-001_messages-0001-0014.md msg 0008 — "But somewhere in the multiverse, the consequences of a goddess's death were only beginning."
Kind: duel to the death · Status: completed; the Matron is dead · Who: Phill (Jake observing) vs. the Lodestar Matron (Fourteenth of the Holy Light, true body) · Watching: Jake
Location: a barren stone plain outside the Matron's realm, by a binding agreement
Outcome: Terms (agreed in TX-ASC-20261121-026 msgs 0010-0012, Phill teleports them there at 0015-0016): outside her realm; if Phill kills her, Ell'Hakan's whole Truesoul goes to Jake to release to the System. Her six golden spears do nothing (severed ability to harm him); Phill severs the mana's ability to answer her and her Authority resolving outside her body, sets [Dominion of the Horizonless Hunt] on her, freezes her causal location, severs contact from leverage, delays her vision, closes the distance with [Stride Through Cause and Connection] and kills her with [Fangs of Desolation] and [Wounds the Soul Remembers]; the whole broadcast gap is under a minute. Her last words: "You really… …meant it." Jake takes Ell'Hakan's Truesoul and releases it (no resurrection). Phill (msg 0009): "Disappointing fight"; he would have spared her if she had returned the soul. Rewards (TX-ASC-20261121-030 and -035): Class 350 to 499 (+149, peak B), Race 350 to 425, [Godslayer]. The A-grade evolution follows in -036 onwards.
Related: EXP-ASC-0232
Tags: #matron #holychurch #godslayer #ellhakan #jake #desolation
Source: callbacks 280–282. Re-pointed 2026-12-18 to the corrected re-export (TX-ASC-20261121-025..054) after the original TX-ASC-20261121-001..023 was found to have scrambled roles and message order.

## FIGHT-ASC-0218 — Phill (The Unending Procession) vs. the Wyrmgod (proper dragon)
Start: TX-ASC-20261123-002 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-002/shard-001_messages-0001-0018.md msg 0005 — "I teleport away a couple hundred meters and form The Unending Procession"
End:   TX-ASC-20261123-005 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-005/shard-001_messages-0001-0022.md msg 0003 — "I'd offer you a hand up"
Kind: training spar (consensual, A-grade output) · Status: completed; Phill wins · Who: Phill vs. the Wyrmgod · Watching: the circle
Location: Phill's training hall, expanded to several kilometres
Outcome: Phill's 400 m Procession form meets the Wyrmgod's dragon form. He redirects the Wyrmgod's strikes with [The Hunt Takes What Is Returned], hides attacks with [The Silence Before the Knife], crushes with [The End That Consumes Its Roads], whips him with [The Killing Ground Without Horizon] and answers his soul pressure with Authority; the evolved [The Hunt Answers All Opposition] works on the Wyrmgod's defending Authority and he falls into a crater. In the middle Phill forges [The Thousandfold Soul] (owner canon). Phill helps him up and extracts the Desolation. Skill evolutions and the Bloodline are in `02`.
Related: FIGHT-ASC-0219, FIGHT-ASC-0220
Tags: #wyrmgod #procession #dragon #authority #evolution #phill
Source: callbacks 298–299.

## FIGHT-ASC-0219 — Phill (Convergence Aspect, early-B stats) vs. Jake
Start: TX-ASC-20261123-005 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-005/shard-001_messages-0001-0022.md msg 0018 — "Begin."
End:   TX-ASC-20261123-006 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-006/shard-001_messages-0001-0008.md msg 0004 — "good fight jake"
Kind: friendly duel (wards, lethal damage prevented, wounds healed) · Status: completed · Who: Phill vs. Jake · Watching: the circle
Location: Phill's training hall arena
Outcome: Phill restricts his stats to where they were in early B-grade and fights Jake with the Convergence Aspect (bow, two swords, extra arms, filaments), at about 20% of his skill then with combinations. He lifts the limits at the end: "that fight was significantly more worthwhile and fun than killing that goddess."
Related: FIGHT-ASC-0218, FIGHT-ASC-0217
Tags: #jake #convergence-aspect #duel #phill
Source: callback 300.

## FIGHT-ASC-0220 — Phill (two bodies) vs. Valdemar at peak A-grade
Start: TX-ASC-20261123-006 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-006/shard-001_messages-0001-0008.md msg 0006 — "I go all out from the beginning"
End:   TX-ASC-20261123-008 canons/ASCENDANT/transcripts/sessions/2026-11-23/TX-ASC-20261123-008/shard-001_messages-0001-0008.md msg 0001 — "the closer body graps his hand"
Kind: friendly duel (wards, lethal damage prevented) · Status: completed · Who: Phill (Convergence Aspect, then a second body) vs. Valdemar · Watching: Mira, Art, Artemis, Novi, Dina, Tonken, Saelira, Aven
Location: Phill's training hall arena
Outcome: Phill fights Valdemar at peak A-grade; a leg section becomes a filament and a second body forms, and the two attack from opposite sides. Valdemar is stabbed from two directions; the fight ends with a handshake and both turn back to elf form (Phill2: "I can form additional bodies now").
Related: FIGHT-ASC-0219
Tags: #valdemar #bodies #thousandfold-soul #convergence-aspect #phill
Source: callbacks 300.

## FIGHT-ASC-0221 — Phill (Paradox Aspect) vs. Minaga, controlled non-Euclidean spar
Start: TX-ASC-20261124-023 canons/ASCENDANT/transcripts/sessions/2026-11-24/TX-ASC-20261124-023/shard-001_messages-0001-0027.md msg 0003 — "step to both sides and swing at minaga"
End:   TX-ASC-20261124-023 canons/ASCENDANT/transcripts/sessions/2026-11-24/TX-ASC-20261124-023/shard-001_messages-0001-0027.md msg 0026 — "i take it out spar is over then"
Kind: controlled spar (Villy's wards) · Status: completed · Who: Phill vs. Minaga · Watching: Villy, Jake
Location: an arena in Villy's Divine Realm
Outcome: Phill fights in the Paradox Aspect with ordinary and non-Euclidean strikes, steps and parries, then adds concealment, uncommitted attacks and causal movement; his own sense of movement stays coherent. He ends it by building a shadow-assembled spatial battlefield; Minaga is distracted by the architecture and calls it.
Related: EXP-ASC-0240, FIGHT-ASC-0222
Tags: #minaga #paradox-aspect #non-euclidean #spar #phill
Source: callback 310.

## FIGHT-ASC-0222 — Phill (early-B stats) vs. Jake, testing Jake's B-grade evolution
Start: TX-ASC-20261124-025 canons/ASCENDANT/transcripts/sessions/2026-11-24/TX-ASC-20261124-025/shard-001_messages-0001-0024.md msg 0003 — "i apply artificial restrictions on my stats"
End:   TX-ASC-20261124-025 canons/ASCENDANT/transcripts/sessions/2026-11-24/TX-ASC-20261124-025/shard-001_messages-0001-0024.md msg 0017 — "I literally have extra me's to spare"
Kind: test spar · Status: completed (moves into dilated training) · Who: Phill vs. Jake · Watching: Villy
Location: a second arena in Villy's Divine Realm
Outcome: Phill stops Jake's arcane arrows with Desolation on his palm, throws concealed shadow marbles and runs [The Killing Ground Without Horizon] to test Jake's new instincts. Jake accepts two subjective years of training with a Training Phill in the 300:1 hall, joined by Artemis.
Related: FIGHT-ASC-0221, EXP-ASC-0242
Tags: #jake #b-grade #evolution #test #phill
Source: callbacks 310–311.

## FIGHT-ASC-0223 — Bill (Phill, restricted) vs. Instructor Hilda: the quarterstaff assessment
Start: TX-ASC-20261125-012 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-012/shard-001_messages-0001-0030.md msg 0013 — "i'll go first, yeah"
End:   TX-ASC-20261125-012 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-012/shard-001_messages-0001-0030.md msg 0022 — "a promising foundation"
Kind: assessment bout · Status: completed · Who: Bill (Phill, restricted to early D-grade) vs. Hilda · Watching: Ingrid, Erik, Lyrien, Valdemar, Gudrun
Location: Valhal Academy admissions assessment space
Outcome: Bill holds the quarterstaff like a spear, is never touched, and reads as "remarkably lucky"; Hilda recommends the introductory martial curriculum rather than remedial instruction.
Related: EXP-ASC-0245
Tags: #bill #valhal #hilda #assessment #phill
Source: callback 316.

## FIGHT-ASC-0224 — Phill (peak D-grade) vs. Valdemar (D-grade): the Vanguard teaching spar
Start: TX-ASC-20261125-023 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-023/shard-001_messages-0001-0024.md msg 0011 — "What are we calling a round?"
End:   TX-ASC-20261125-024 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-024/shard-001_messages-0001-0020.md msg 0010 — "Clean touch. Phill wins."
Kind: teaching spar · Status: completed · Who: Phill vs. Valdemar · Watching: Gudrun, Hilda, Bill, Ingrid, Erik, Lyrien, students
Location: the Academy training grounds, Valhal
Outcome: First clean touch, three rounds with Vanguard shortswords against a Vanguard axe. Phill wins round one, enters a battle trance, and wins the third round; final score Phill 2, Valdemar 1. The axe is undamaged.
Related: FIGHT-ASC-0225
Tags: #valdemar #vanguard #battle-trance #valhal #phill
Source: callback 318.

## FIGHT-ASC-0225 — Phill (early A-grade, no skills) vs. Valdemar (peak A-grade): the non-Euclidean bout
Start: TX-ASC-20261125-025 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-025/shard-001_messages-0001-0018.md msg 0001 — "many have tried big boy"
End:   TX-ASC-20261125-025 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-025/shard-001_messages-0001-0018.md msg 0004 — "Valdemar lay flat on his back"
Kind: spar · Status: completed · Who: Phill vs. Valdemar · Watching: Gudrun, Hilda, Team Anxiety, students
Location: a reinforced arena at the Academy, Valhal
Outcome: Both shoulders down loses; no active skills. Phill keeps human form but fights with non-Euclidean geometry; the exchange ends in a distortion of space with Valdemar flat on his back. Phill wins and Valdemar demands a rematch.
Related: FIGHT-ASC-0224, FIGHT-ASC-0222
Tags: #valdemar #non-euclidean #eidolon #valhal #phill
Source: callback 318.

## FIGHT-ASC-0226 — Seven assassin teams of B-grade Phills vs. Jake and Artemis
Start: TX-ASC-20261125-034 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-034/shard-001_messages-0001-0024.md msg 0015 — "If you land a killing shot"
End:   TX-ASC-20261125-035 canons/ASCENDANT/transcripts/sessions/2026-11-25/TX-ASC-20261125-035/shard-001_messages-0001-0012.md msg 0002 — "Exercise concluded — Assassin victory"
Kind: training hunt · Status: completed · Who: 35 B-grade Phill manifestations vs. Jake and Artemis · Watching: sixteen Phills
Location: the training forest
Outcome: No Transcendences or Phill-specific skills; wards stop lethal blows. After two hours 19 assassins remain; Teams Four and Seven coordinate and eliminate Jake. Artemis could have continued but the victory condition was met.
Related: FIGHT-ASC-0222, EXP-ASC-0247
Tags: #jake #artemis #b-grade #assassins #training #phill
Source: callback 320.

## FIGHT-ASC-0227 — Phill vs. the central violet entity at the engagement reception
Start: TX-ASC-20261127-016 canons/ASCENDANT/transcripts/sessions/2026-11-27/TX-ASC-20261127-016/shard-001_messages-0001-0068.md msg 0029 — "I will give you one chance to leave."
End:   TX-ASC-20261127-016 canons/ASCENDANT/transcripts/sessions/2026-11-27/TX-ASC-20261127-016/shard-001_messages-0001-0068.md msg 0032 — "The central entity's violet radiance collapses."
Kind: authority duel · Status: completed · Who: Phill vs. the central entity (later restored as Othar) · Watching: Umbra, the Primordials (not involved)
Location: the Court's garden reception
Outcome: Offered one chance to leave, the central entity asserts a metaphysical cessation of Phill; Phill grasps its causal existence and Desolation consumes it entirely. The other two are offered the same and the third leaves.
Related: EXP-ASC-0268
Tags: #authority #desolation #engagement #othar #phill
Source: callback 334.

## FIGHT-ASC-0228 — Bill (peak D restricted) vs. Hilda: the restricted arm wrestle
Start: TX-ASC-20261128-006 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-006/shard-001_messages-0001-0060.md msg 0017 — "I can manage both *i grin and count them in*"
End:   TX-ASC-20261128-006 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-006/shard-001_messages-0001-0060.md msg 0052 — "Brokk: Winner, Hilda!"
Kind: bout · Status: completed · Who: Bill (Phill) vs. Hilda (and Brokk) · Watching: Team Anxiety
Location: a tavern in Valhal
Outcome: Hilda regulates her strength to mid D-grade; Bill improves technique rather than strength and loses on purpose.
Tags: #bill #hilda #arm-wrestling #valhal
Source: callback 339.

## FIGHT-ASC-0229 — Phill (Bill, unrestrained) vs. Hilda: the second arm wrestle
Start: TX-ASC-20261128-012 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-012/shard-001_messages-0001-0078.md msg 0011 — "Use your full strength and technique. I'll"
End:   TX-ASC-20261128-012 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-012/shard-001_messages-0001-0078.md msg 0050 — "Hilda laughs and releases your hand, shaking"
Kind: bout · Status: completed · Who: Phill (as Bill) vs. Hilda
Location: Hilda's home
Outcome: Equal technique first; Bill lets her win, then shows she cannot move his arm when he unrestricts strength; he discloses Strength 375,642 and Perception 442,135.
Related: FIGHT-ASC-0228
Tags: #hilda #strength #arm-wrestling #bill
Source: callback 340.

## FIGHT-ASC-0230 — Phill vs. the two gate guards: one minute for a day's shift
Start: TX-ASC-20261128-020 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-020/shard-001_messages-0001-0047.md msg 0021 — "Land a blow on me within 1 minute, and ill take"
End:   TX-ASC-20261128-020 canons/ASCENDANT/transcripts/sessions/2026-11-28/TX-ASC-20261128-020/shard-001_messages-0001-0047.md msg 0036 — "The first guard gives you a genuinely"
Kind: wager · Status: completed · Who: Phill vs. two Valhal gate guards · Watching: Valdemar, Gudrun, Umbra, Jake
Location: Valhal's Great Gate
Outcome: The guards land a cut with twelve seconds left; Phill splits two 2,048-thread bodies with glaives and takes their shift while they drink with Valdemar and Gudrun.
Tags: #valhal #guards #wager #phill
Source: callback 342.

## FIGHT-ASC-0231 — Phill – Gate 2 vs. Hadrik
Start: TX-ASC-20261130-012 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-012/shard-001_messages-0001-0046.md msg 0029 — "*i restrict my stats to where i estimate his are"
End:   TX-ASC-20261130-012 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-012/shard-001_messages-0001-0046.md msg 0038 — "Hadrik smiles, sheathing his sword."
Kind: spar · Status: completed · Who: Phill – Gate 2 vs. Hadrik · Watching: Phill – Gate 1
Location: Valhal's Great Gate
Outcome: Phill restricts his stats to Hadrik's level and coaches him with controlled glaive touches; Hadrik asks for another session.
Tags: #hadrik #gate #spar
Source: callback 355.

## FIGHT-ASC-0232 — Phill vs. Hadrik's party: round 1
Start: TX-ASC-20261130-013 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-013/shard-001_messages-0001-0032.md msg 0015 — "sure thing, i'll use lesser forms of my skills w"
End:   TX-ASC-20261130-013 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-013/shard-001_messages-0001-0032.md msg 0032 — "Sigrid's golden defensive aura brightens as she"
Kind: spar · Status: completed · Who: Phill vs. Hadrik, Runa, Sigrid, Torven and Einar · Watching: The party
Location: Valhal's Great Gate
Outcome: Mid-grade B attributes, Troublebug and lesser skill forms; all five are eliminated by the training enchantment without Phill being touched.
Related: FIGHT-ASC-0233
Tags: #hadrik #runa #sigrid #torven #einar
Source: callback 355.

## FIGHT-ASC-0233 — Phill vs. Hadrik's party: round 2
Start: TX-ASC-20261130-014 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-014/shard-001_messages-0001-0030.md msg 0009 — "*i step to where i started before and summon my"
End:   TX-ASC-20261130-014 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-014/shard-001_messages-0001-0030.md msg 0030 — "The training enchantment flashes, and Hadrik mat"
Kind: spar · Status: completed · Who: Phill vs. Hadrik, Runa, Sigrid, Torven and Einar · Watching: The party
Location: Valhal's Great Gate
Outcome: The party fights as a team; Phill still eliminates all five; Torven heals someone before being eliminated.
Related: FIGHT-ASC-0232, FIGHT-ASC-0234
Tags: #hadrik #team
Source: callback 355.

## FIGHT-ASC-0234 — Phill vs. Hadrik's party: round 3 (no bow)
Start: TX-ASC-20261130-016 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-016/shard-001_messages-0001-0042.md msg 0003 — "i take my position ready"
End:   TX-ASC-20261130-016 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-016/shard-001_messages-0001-0042.md msg 0018 — "Torven's barrier dissolves into fragments of man"
Kind: spar · Status: completed · Who: Phill vs. Hadrik, Runa, Sigrid, Torven and Einar · Watching: The party
Location: Valhal's Great Gate
Outcome: Attributes at B-grade, skills unrestricted; Phill removes Einar, Hadrik, Runa, Sigrid and Torven with knives, shadow-steps and Desolation; they are shaken but unharmed.
Related: FIGHT-ASC-0233
Tags: #hadrik #knives #assassin
Source: callback 356.

## FIGHT-ASC-0235 — Bill vs. Erik: chair against quarterstaff
Start: TX-ASC-20261130-021 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-021/shard-001_messages-0001-0060.md msg 0035 — "i'm happy to go for a practice match"
End:   TX-ASC-20261130-021 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-021/shard-001_messages-0001-0060.md msg 0056 — "Erik looks at the offered chair and bursts out l"
Kind: spar · Status: completed · Who: Bill vs. Erik · Watching: The instructor, Ingrid, Lyrien
Location: Valhal Academy practice floor
Outcome: Bill locks the quarterstaff in the chair's legs and finally levers Erik to the floor; the instructor halts it.
Tags: #bill #erik #chair
Source: callback 358.

## FIGHT-ASC-0236 — Bill vs. Lyrien: the war fan
Start: TX-ASC-20261130-022 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-022/shard-001_messages-0001-0044.md msg 0017 — "i'll do another spar *i smile*"
End:   TX-ASC-20261130-022 canons/ASCENDANT/transcripts/sessions/2026-11-30/TX-ASC-20261130-022/shard-001_messages-0001-0044.md msg 0026 — "Lyrien: Very weird. I kept wanting to use it lik"
Kind: spar · Status: completed · Who: Bill vs. Lyrien · Watching: Erik, Ingrid, the instructor
Location: Valhal Academy practice floor
Outcome: Bill, with his combat experience still removed, follows Lyrien's movement through the mist; both find it weird and fun.
Tags: #bill #lyrien #fan
Source: callback 358.

## FIGHT-ASC-0237 — Phill vs. Valdemar: the death match
Start: TX-ASC-20261201-014 canons/ASCENDANT/transcripts/sessions/2026-12-01/TX-ASC-20261201-014/shard-001_messages-0001-0024.md msg 0024 — "((Rewinding to Gudrun's starting signal. All you"
End:   TX-ASC-20261201-015 canons/ASCENDANT/transcripts/sessions/2026-12-01/TX-ASC-20261201-015/shard-001_messages-0001-0026.md msg 0010 — "Valdemar grabs your hand, pulls you into an enor"
Kind: duel · Status: completed · Who: Phill vs. Valdemar · Watching: Gudrun, Umbra, Villy, Jake, Eve, Mira, Art, Artemis
Location: the Temporary Shadowbound Domain
Outcome: (Only the redo counts, from `-014` 0024; the owner told us to skip the earlier narration.) Unprepared, full strength; Phill restores himself twice with causal save states, rejects Valdemar's prescience from his domain and kills him with [The End That Consumes Its Roads]; the domain restores Valdemar automatically ("I just lost to an A-grade"); both wear badges.
Related: EXP-ASC-0328
Tags: #phill #valdemar #death-match
Source: callback 377.

## FIGHT-ASC-0238 — Phill vs. Oras the All-Seeing
Start: TX-ASC-20261205-015 canons/ASCENDANT/transcripts/sessions/2026-12-05/TX-ASC-20261205-015/shard-001_messages-0001-0020.md msg 0011 — "3,2,1, begin."
End:   TX-ASC-20261205-017 canons/ASCENDANT/transcripts/sessions/2026-12-05/TX-ASC-20261205-017/shard-001_messages-0001-0036.md msg 0008 — "*Oras inclines his immense manifestation towards"
Kind: duel · Status: completed · Who: Phill vs. Oras · Watching: Umbra, Artemis, Villy, Jake, Mira, Art, Eve, Aven, Clara, Minaga, Valdemar, Gudrun, Vaelis
Location: the Void outside Void Base Camp (Phill's constructed domain)
Outcome: Consensual, both under causal restoration triggers (EXP-ASC-0482). Phill turns the arena into his own reality, uses avatars, causal dislocation of blocked attacks, reversion of Oras's split, and severs the Void around the domain so Oras cannot leave; Oras's trigger fires: Phill wins; Oras restored with his memories and Records. Owner corrections on Oras's passivity, the avatars and skipped actions apply.
Related: EXP-ASC-0482
Tags: #phill #oras #void-god
Source: callback 448.

## FIGHT-ASC-0239 — Valdemar vs. Oras
Start: TX-ASC-20261205-018 canons/ASCENDANT/transcripts/sessions/2026-12-05/TX-ASC-20261205-018/shard-001_messages-0001-0040.md msg 0027 — "((valdemar finishes his cake))"
End:   TX-ASC-20261205-029 canons/ASCENDANT/transcripts/sessions/2026-12-05/TX-ASC-20261205-029/shard-001_messages-0001-0022.md msg 0014 — "*An enormous luminous countdown appears against "
Kind: duel · Status: unfinished · Who: Valdemar vs. Oras · Watching: Gudrun, Villy, Artemis, Jake, Umbra and the rest; Phill asleep for most of it
Location: the Void outside Void Base Camp
Outcome: Unfinished: Oras leads in the Void, both wounded; stopped by Phill's dinner countdown for Gudrun. **Left unfinished by owner ruling (5 Dec).**
Tags: #valdemar #oras #void-god
Source: callback 449.

## FIGHT-ASC-0240 — The tiny mana-civilization siege: Phill's tiny army vs. Art's fort
Start: TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-003_messages-0201-0300.md msg 0203 — "*while i sit there watching I make a tiny bow and "
End:   TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-003_messages-0201-0300.md msg 0298 — "*Tiny Phill’s squad was about to be swallowed.* Th"
Kind: battle · Status: completed · Who: Phill's mana constructs (Tiny Phill, Tiny Arnold, engineers, knights, drone) vs. Art's fort and defenders · Watching: Jake, Mira, Eve; Goddess Artemis arrives during it
Location: Nevermore, the party's room during Jake's mana-bow lesson (pre-fork, SYNC-20261002-002)
Outcome: Harmless miniature war; Tiny Phill's siege engines and drone flatten Art's defences; Art's defenders surrender. Tiny Phill's nose kiss to Art was the only direct real-Phill intervention. The constructs were not established as sentient people.
Tags: #tiny-phill #arnold #art #siege #pre-fork
Source: callback 455.

## FIGHT-ASC-0241 — The Last Hunt: the party vs. the adaptive spatial entity — Floor 100
Start: TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-004_messages-0301-0400.md msg 0369 — "if it hasn't announced itself, its not friendly *I"
End:   TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-004_messages-0301-0400.md msg 0382 — "*Phill’s hand closed on nothing visible.* *But the"
Kind: monster · Status: completed · Who: Phill, Jake, Mira, Art vs. an unnamed adaptive spatial entity · Watching: —
Location: Nevermore Floor 100, "The Last Hunt"
Outcome: The entity adapts to relational interception and committed-action exploitation; Phill switches to Desolation sweeps, then clamps its sight/hearing-to-processing connections and the team kills it. Its death reshapes the floor's paths.
Tags: #floor-100 #the-last-hunt #desolation #party
Source: callback 455.

## FIGHT-ASC-0242 — Phill vs. the stronger beast on Jake's route ("The Apex Is a Direction")
Start: TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-004_messages-0301-0400.md msg 0399 — "You say its too strong, lets test that theory, if "
End:   TX-ASC-20261003-001 canons/ASCENDANT/transcripts/sessions/2026-10-03/TX-ASC-20261003-001/shard-005_messages-0401-0500.md msg 0416 — "*Phill drew the bow.* The tone of the hunt changed"
Kind: monster · Status: completed · Who: Phill vs. a beast stronger than him · Watching: Jake, Mira, Art; the duplicate "Other Phill"
Location: Nevermore Floor 100, Jake's route
Outcome: Phill folds its defensive response into his shots ("the Valdemar special"), layers Desolation and [Wounds the Soul Remembers], then punches through its charge with [The Hunt Takes What Is Returned]. Given one chance to leave, the beast retreats: "Target surpassed without destruction."
Tags: #floor-100 #jakes-path #apex #redirection
Source: callback 455.

## FIGHT-ASC-0243 — Goddess Artemis's arrow challenge: "Prey"
Start: TX-ROOT-20260930-001 canons/ROOT/transcripts/sessions/2026-09-30/TX-ROOT-20260930-001/shard-011_messages-1001-1094.md msg 1039 — "*i stand in the middle of the clearing* here works"
End:   TX-ROOT-20260930-001 canons/ROOT/transcripts/sessions/2026-09-30/TX-ROOT-20260930-001/shard-011_messages-1001-1094.md msg 1048 — "*Phill keeps walking.* *No pause. No feint. No las"
Kind: test · Status: completed · Who: Phill vs. Goddess Artemis (real body) · Watching: Jake, Mira, Art, Villy
Location: forest-based Nevermore training area
Outcome: Phill narrowly dodges the first shot. On a voluntary second attempt he walks at her, dodges after release, closes, and taps her forehead: "Prey."
Tags: #artemis #prey #archery #pre-fork
Source: callback 456.

## FIGHT-ASC-0244 — Phill vs. Goddess Artemis: the Floor 48 Dharma Monkey date hunt
Start: TX-ROOT-20260930-001 canons/ROOT/transcripts/sessions/2026-09-30/TX-ROOT-20260930-001/shard-011_messages-1001-1094.md msg 1051 — "*i smile* 48th floor. *Artemis moves us both to th"
End:   TX-ROOT-20260930-001 canons/ROOT/transcripts/sessions/2026-09-30/TX-ROOT-20260930-001/shard-011_messages-1001-1094.md msg 1070 — "*Artemis straightens as Phill releases her, one ha"
Kind: duel · Status: completed · Who: Phill vs. Goddess Artemis (with a [Dharma Monkey] as the other win condition) · Watching: —
Location: Nevermore Floor 48
Outcome: Phill hunts Artemis's hunt of the monkey, uses a ~0.01-second sensory delay to make her miss the grab, steps through the predator↔prey connection with [Stride Along the Paths Between] and wins with a knife at her carotid. Artemis concedes; the monkey escapes.
Related: FIGHT-ASC-0243
Tags: #artemis #date #floor-48 #dharma-monkey #pre-fork
Source: callback 456.

## FIGHT-ASC-0245 — Jake vs. Goddess Artemis: distraction trial, baseline round
Start: TX-ROOT-20261001-002 canons/ROOT/transcripts/sessions/2026-10-01/TX-ROOT-20261001-002/shard-001_messages-0001-0100.md msg 0057 — "Begin! ---"
End:   TX-ROOT-20261001-002 canons/ROOT/transcripts/sessions/2026-10-01/TX-ROOT-20261001-002/shard-001_messages-0001-0100.md msg 0058 — "*The arena barrier sealed with a low pulse of mana"
Kind: spar · Status: completed · Who: Jake vs. Goddess Artemis (normal gear) · Watching: Phill, Mira, Art, Villy, Blue, Billy, Morenaga
Location: the arena Phill and Jake used for their baseline match (City Floor 16)
Outcome: Two extremely close mutual-lethal-line exchanges: a tie, twice.
Related: FIGHT-ASC-0246
Tags: #jake #artemis #distraction-trial #pre-fork
Source: callback 458.

## FIGHT-ASC-0246 — Jake vs. Goddess Artemis: distraction trial, outfit round
Start: TX-ROOT-20261001-002 canons/ROOT/transcripts/sessions/2026-10-01/TX-ROOT-20261001-002/shard-001_messages-0001-0100.md msg 0069 — "Begin! ---"
End:   TX-ROOT-20261001-002 canons/ROOT/transcripts/sessions/2026-10-01/TX-ROOT-20261001-002/shard-001_messages-0001-0100.md msg 0070 — "*The signal flashed.* Artemis moved first. Not sid"
Kind: spar · Status: completed · Who: Jake ("Unfairly Formal") vs. Goddess Artemis ("The Misdirection") · Watching: Phill, Mira, Art, Villy, Blue, Billy, Morenaga
Location: the same arena
Outcome: Jake finds Artemis's hidden Flutters mid-fight, then kicks Hubris across the stone instead of catching it; Artemis tracks the bow and Jake lands his lethal line first by about 0.2 s (Morenaga). Jake wins the fight, and Phill rules the kick the decisive distraction.
Related: FIGHT-ASC-0245
Tags: #jake #artemis #distraction-trial #hubris #pre-fork
Source: callback 458.

## FIGHT-ASC-0247 — Phill vs. Gudrun (multiverse 2): armed spar, twin short swords
Start: TX-ASC-20261206-002 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-002/shard-004_messages-0299-0398.md msg 0325 — "*i conjure my 2 short swords and take a stance* --"
End:   TX-ASC-20261206-002 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-002/shard-004_messages-0299-0398.md msg 0332 — "*Gudrun's smile widens.* **Gudrun:** “Ah. That exp"
Kind: spar · Status: completed (paused by Gudrun) · Who: Phill (twin short swords) vs. Gudrun (training weapon) · Watching: Little Moon (referee)
Location: a Valhal training ground, second multiverse
Outcome: Purely martial, Paths not doing the work. Phill fights with the technique built from his Valdemar training ("I prefer to only respond to what is real, not what might happen"). No decisive advantage either way; Gudrun calls a halt, delighted ("You're making me reconsider some habits I've had for a very long time").
Related: FIGHT-ASC-0248
Tags: #gudrun #valhal #spar #valdemar-style #little-moon #multiverse-2 #post-cp093
Source: callback 459.

## FIGHT-ASC-0248 — Phill vs. Gudrun (multiverse 2): unarmed spar, grappling allowed
Start: TX-ASC-20261206-002 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-002/shard-004_messages-0299-0398.md msg 0335 — "*i dismiss my swords and take a much lighter stanc"
End:   TX-ASC-20261206-002 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-002/shard-004_messages-0299-0398.md msg 0340 — "*Gudrun laughs with you, thoroughly immersed in th"
Kind: spar · Status: completed · Who: Phill (unarmed, light stance) vs. Gudrun · Watching: Little Moon (referee)
Location: the same Valhal training ground
Outcome: Victory by submission or decisive advantage. Phill uses the redirection style from the Jake spar after Valdemar ("hit what is true"; the ruling at 0336 cites 04_Timeline.md): he leads her own strikes into his, and commits only when she gives him nothing to redirect. Phill secures a decisive advantage and Gudrun concedes ("Well earned!"); she invites him to make it regular. Then the stone "too heavy for Valdemar to lift" (0345).
Related: FIGHT-ASC-0247
Tags: #gudrun #valhal #spar #unarmed #hit-what-is-true #little-moon #multiverse-2 #post-cp093
Source: callback 459.

## FIGHT-ASC-0249 — Team Team vs. an opposing party: the Fundamentals of Party Combat practice match
Start: TX-ASC-20261207-001 canons/ASCENDANT/transcripts/sessions/2026-12-07/TX-ASC-20261207-001/shard-008_messages-0700-0799.md msg 0775 — "**Pew Pew:** Thank you, Make. I'm glad someone e"
End:   TX-ASC-20261207-001 canons/ASCENDANT/transcripts/sessions/2026-12-07/TX-ASC-20261207-001/shard-009_messages-0800-0839.md msg 0822 — "yes it is *I smile* I can actually do more, but "
Kind: spar · Status: incomplete (three eliminations on the opposing side; the chat moves on at 0822 and no result is called) · Who: Team Team (Make Make, Stab Stab, Pew Pew, Mix Mix, Bonk Bonk, Plan Plan) vs. an opposing D-grade party (mage, fighter, rogue, healer) · Watching: the instructor
Location: the Order's party-combat training arena
Outcome: Make Make's disruptive mana missile unravels the opposing mage's spell; barricades, a small tower for Pew and six personal floating shields; Mix throws lemonade; Phill heals every eliminated opponent. About 92,000 of Make Make's 100,000 mana remain. The opposing mage and healer ask to attend his class.
Related: EXP-ASC-0519
Tags: #team-team #party-combat #order #make-make #post-cp094
Source: callback 460.

## FIGHT-ASC-0250 — Phill (S-grade avatar) vs. the alternative Jake: a no-Transcendence archery and melee spar
Start: TX-ASC-20261206-001 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-001/shard-003_messages-0201-0300.md msg 0269 — "No reality warping, just a good old archer and melee "
End:   TX-ASC-20261206-001 canons/ASCENDANT/transcripts/sessions/2026-12-06/TX-ASC-20261206-001/shard-003_messages-0201-0300.md msg 0290 — "Jake straightens as his exhaustion and injuries disap"
Kind: spar · Status: complete (Phill stops, heals Jake fully; Jake wants a rematch after lunch) · Who: Phill's million-thread S-grade avatar (limited to 5% of his stats, about 18.6 million) vs. the alternative Jake (late S-grade, Race level 1,247, about 18.6 million effective attributes, generated not canon) · Watching: the alternative Phill, Mira, Art, and Phill's friends in the observation chamber
Location: a temporary reality created by Phill (Ernest, per the owner OOC at 0277)
Outcome: no reality manipulation and no Transcendences: archery with [Archery Beyond the Foundations of Existence], shadow step, [Stride Along the Paths Between], a shadow-armour greatsword melee form, an assassin form with two short swords. The avatar is not tired and Jake is pressured and delighted; Phill gives Jake a detailed improvement analysis.
Related: EXP-ASC-0522
Tags: #spar #phill #jake #alternative-jake #s-grade #post-cp092
Source: callback 461.

## FIGHT-ASC-0251 — Make Make vs. the party-combat instructor (capture run): the equalised-attribute friendly spar
Start: TX-ASC-20261207-002 canons/ASCENDANT/transcripts/sessions/2026-12-07/TX-ASC-20261207-002/shard-001_messages-0001-0016.md msg 0008 — "my sandwich..."
End:   TX-ASC-20261207-003 canons/ASCENDANT/transcripts/sessions/2026-12-07/TX-ASC-20261207-003/shard-001_messages-0001-0014.md msg 0007 — "*I shake it*"
Kind: spar · Status: complete (the instructor concedes a point after the shield flail and the pulled-construct trip) · Who: Phill (Make Make, D-grade avatar) vs. the party-combat instructor (B-grade in this run, attributes equalised, techniques independent) · Watching: Umbra (Stab Stab, holding the sandwich), Jake (Pew Pew), Villy, Valdemar, Gudrun
Location: the Order's party-combat training hall
Outcome: Make wins with an expanding shield bubble, a three-missile sequence, a fog-and-block trap, a lash that siphons the shield's mana, and a shield flail plus a pulled block behind the calves. The instructor asks him to teach mana manipulation and wants a rematch. A different run of the same CP095 message from the one in `TX-ASC-20261209-001` (see `FIGHT-ASC-0252`; owner ruled the export canon on 12 Dec; these captures stay unpromoted evidence).
Related: FIGHT-ASC-0252
Tags: #spar #make-make #party-combat #instructor #capture-run #post-cp095
Source: callback 471.

## FIGHT-ASC-0252 — Make Make vs. Aldren Voss (C-grade): the unequalised friendly spar
Start: TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-001_messages-0001-0100.md msg 0009 — "Yes sir *I smile*"
End:   TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-001_messages-0001-0100.md msg 0030 — "You seize the dissipating golden mana before it can fully"
Kind: spar · Status: complete (Voss concedes after the lightning armour; Plan Plan calls the stop) · Who: Phill (Make Make, D-grade avatar, about 40,000 of 100,000 mana left) vs. the instructor (C-grade, unequalised attributes, abilities allowed; surrender, mana sparks upwards or an observer's call ends it) · Watching: Umbra, Jake, Villy, Valdemar, Gudrun (Plan Plan referees)
Location: the Order's party-combat training hall
Outcome: Make uses only free-form mana until his first skill, [Shadow Step] (0027): a frequency-matched mist that feeds on the instructor's aura, a copied-signature missile barrage, a feedback loop on his shield, a palm strike that overloads his armour, then the dismissed armour turned into lightning. The instructor concedes, becomes Make's student ("an anti-mage tank") and is invited to dinner at 19:00. Canon run (owner, 12 Dec).
Related: FIGHT-ASC-0251, EXP-ASC-0535
Tags: #spar #make-make #party-combat #aldren-voss #c-grade #shadow-step #post-cp095
Source: callback 471.

## FIGHT-ASC-0253 — Phill vs. Jake: a hunters' contest with Phill replicating Jake's Path (9 Dec)
Start: TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-018_messages-1701-1800.md msg 1735 — "so i dont use my own abilities, but i can do effecti"
End:   TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-018_messages-1701-1800.md msg 1768 — "*Jake stretches experimentally as his injuries disap"
Kind: spar · Status: complete (Phill heals Jake) · Who: Phill (an S-grade manifestation, equal attributes, using only a model of Jake's skills and the sphere artefact) vs. Jake Thayne · Watching: Villy, Gudrun, Umbra, Clara, Caleb
Location: a training reality in the Willowmere sanctuary
Outcome: Conditions at 1723–1734. Phill uses [One Step], [Arcane Powershot], [Arcane Awakening] at 100% and a spatially displaced arrow; Jake's Bloodline warns him but he is overwhelmed. Jake critiques the result.
Related: EXP-ASC-0545
Tags: #spar #jake #phill #hunt #post-cp095
Source: callback 472.

## FIGHT-ASC-0254 — Jake (borrowed skills) vs. Phill: the skill-loan spar (9 Dec)
Start: TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-020_messages-1901-2000.md msg 1930 — "*Gudrun looks between you both.* **Gudrun:** Same st"
End:   TX-ASC-20261209-001 canons/ASCENDANT/transcripts/sessions/2026-12-09/TX-ASC-20261209-001/shard-021_messages-2001-2098.md msg 2025 — "*I offer jake my hand, smiling genuinely* Yeah, the "
Kind: spar · Status: complete (Phill offers a hand; the stopping conditions are met) · Who: Jake Thayne (no Bloodline, no own skills, B-grade cognition, using Phill's lent Class skills) vs. Phill · Watching: Gudrun (referee), Caleb, Clara
Location: a training reality
Outcome: Jake spends much of the bout experimenting with the loaned skills; Phill advises him afterwards to commit harder and to think about how each skill was evolved. Phill ends it with a desolation wave and a teleport-and-heal on standby.
Related: EXP-ASC-0546
Tags: #spar #jake #phill #skill-loan #post-cp095
Source: callback 472.

## FIGHT-ASC-0255 — Phill vs. Vaeroth (God of Dominion and Hierarchy): the Authority duel (12 Dec)
Start: TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-004_messages-0301-0400.md msg 0309 — "So if i can prove myself superior to you, you'll shu"
End:   TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-004_messages-0301-0400.md msg 0328 — "*The severed connections are restored. Vaeroth's man"
Kind: duel · Status: complete (Vaeroth withdraws his complaint) · Who: Phill (Fourth Circle in the narrative, God of Freedom and Unbound Potential) vs. Vaeroth, Seventh Circle · Watching: Villy, Umbra, Jake, Clara
Location: a temporary reality beside Villy's pool
Outcome: Phill's Authority unravels the relationship Vaeroth imposes, severs his mana and divine energy, and one reinforced punch ends it. He restores everything and Vaeroth yields.
Tags: #duel #vaeroth #seventh-circle #liberation #post-cp095
Source: callback 473.

## FIGHT-ASC-0256 — Phill vs. Kharvoss (God of Conquest and Martial Dominion): the unarmed fight (12 Dec)
Start: TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-007_messages-0601-0700.md msg 0626 — "*The temporary reality unfolds beside the pool like "
End:   TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-007_messages-0601-0700.md msg 0638 — "*Kharvoss flexes all four arms, finding his movement"
Kind: duel · Status: complete (Phill heals him and ends it) · Who: Phill (unarmed) vs. Kharvoss, Seventh Circle, four arms · Watching: Valdemar, Jake, Umbra, Villy, Clara
Location: a temporary battlefield reality beside the pool
Outcome: [The Hunt Answers All Opposition] and [Reinforcement of the Living Hunt] turn his blows into counters; Phill tests a composite technique ([Desolation of the Living Symphony], Clara notes it).
Tags: #duel #kharvoss #seventh-circle #unarmed #post-cp095
Source: callback 473.

## FIGHT-ASC-0257 — Phill vs. Sarynth (God of Predation): the hunt in a 100 km reality (12 Dec)
Start: TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-007_messages-0601-0700.md msg 0699 — "*I create another temporary reality 100km across wit"
End:   TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-008_messages-0701-0800.md msg 0710 — "*Sarynth turns as Phill appears beside the spectator"
Kind: duel · Status: complete (Phill finds and strikes her in under a second) · Who: Phill (two short swords, one skill from Jake's Bloodline copy) vs. Sarynth, Seventh Circle · Watching: Villy, Jake, Umbra, Clara
Location: a 100 km temporary reality of woodland, jungle and swamp
Outcome: Rules: Phill may use 1 item or ability, Sarynth any number; an imminent killing blow evacuates the loser. Phill locates her through causal disturbances 37 km away and strikes across the distance; Sarynth calls it humbling.
Tags: #hunt #sarynth #seventh-circle #predation #post-cp095
Source: callback 473.

## FIGHT-ASC-0258 — Phill vs. Dravok (God of Absolute Command): the glaive duel (12 Dec)
Start: TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-008_messages-0701-0800.md msg 0761 — "yes, i agree *I stand up, and create another arena r"
End:   TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-008_messages-0701-0800.md msg 0800 — "*Dravok's injuries disappear as Phill restores him. "
Kind: duel · Status: complete (Phill wins the glaive 'Dave') · Who: Phill (Tenth Circle in the export) vs. Dravok, Eighth Circle · Watching: Villy, Umbra, Mira, Clara
Location: a temporary arena reality
Outcome: Terms: if Phill wins he takes Dravok's glaive. Dravok's recall command fails; Phill turns it on him, uses the blunt end of the glaive (named Dave), and ends it with a flick between the legs, then heals him. Dravok apologises and joins the pool party.
Tags: #duel #dravok #eighth-circle #glaive-dave #post-cp095
Source: callback 473.

## FIGHT-ASC-0259 — Phill (simulation Run 02) vs. Vilastromoz: the cleared objective (12 Dec)
Start: TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-013_messages-1201-1300.md msg 1256 — "*You step outside your workshop area, addressing the"
End:   TX-ASC-20261212-001 canons/ASCENDANT/transcripts/sessions/2026-12-12/TX-ASC-20261212-001/shard-013_messages-1201-1300.md msg 1274 — "*Vilastromoz looks at his staff, then at the spot wh"
Kind: trial · Status: complete (the simulated Vilastromoz surrenders) · Who: The simulated Phill (S-grade, mortal, about 1.03 sextillion effective attributes) vs. the simulated Vilastromoz (Primordial) · Watching: Villy, Umbra, Jake, Artemis, Clara and Mira in the observation chamber
Location: the simulation's workshop meadow
Outcome: Passive defences intercept his toxic principles; Phill cuts him once and he surrenders: the original experimental objective is met. The conversation about existential risk and Project Exodus follows (1275–1306).
Related: EXP-ASC-0551, EXP-ASC-0553
Tags: #simulation #vilastromoz #primordial #run-02 #post-cp095
Source: callback 473.

## FIGHT-ASC-0260 — Phill vs. Valdemar, then five against one: the arm wrestle (12 Dec night)
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-001_messages-0001-0100.md msg 0075 — "Actually valdemar Arm wrestle me *i grin*"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-001_messages-0001-0100.md msg 0092 — "*You take a leisurely sip of tea before gradually mo"
Kind: other · Status: complete (Phill wins both) · Who: Phill vs. Valdemar; then Phill vs. Valdemar, Gudrun, Umbra, Villy and Zomo together · Watching: Clara (officiating), Mira, Art, Artemis, Eve, Jake
Location: the music room at Willowmere, Day 112 night
Outcome: Pure Strength; Phill conceptually reinforces the table and area, Valdemar may use anything. Phill wins one-on-one, then beats all five at once while sipping tea (Mira feeds him a biscuit, Art brings tea). Clara puts his Strength at about 115.46 quintillion; Villy calls his combined attributes just over one sextillion.
Related: EXP-ASC-0556
Tags: #arm-wrestle #valdemar #gudrun #zomo #strength #post-cp096
Source: callback 474.

## FIGHT-ASC-0261 — Phill vs. Valdemar: the arm-wrestle rematch after Qualitative Ascendancy
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-002_messages-0101-0200.md msg 0131 — "... More? I guess? In every possible way, more? *i t"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-002_messages-0101-0200.md msg 0140 — "*Valdemar grins.* **Valdemar:** Well, if you're sure"
Kind: other · Status: complete (Valdemar cannot move Phill's arm) · Who: Phill (about 1.155 quadrillion Strength after the conversion) vs. Valdemar · Watching: the Willowmere company
Location: the music room at Willowmere
Outcome: Nothing moves; Valdemar's roughly 42 billion is about 0.00364% of Phill's remaining Strength ("like arguing with a geographical feature"). Phill then relaxes his arm for the passive test (EXP-ASC-0558) and Valdemar still cannot bring it down.
Related: EXP-ASC-0557, EXP-ASC-0558
Tags: #arm-wrestle #valdemar #qualitative-ascendancy #post-cp096
Source: callback 474.

## FIGHT-ASC-0262 — Valdemar's full-strength axe against Phill drinking tea, then against his finger
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-002_messages-0101-0200.md msg 0143 — "Hey vald , wanna hit me full strength with your axe "
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-002_messages-0101-0200.md msg 0154 — "*Valdemar's grin widens.* **Valdemar:** Oh, I bloody"
Kind: test · Status: complete (no damage) · Who: Valdemar (full augmented strength, axe) vs. Phill (unprotected, drinking tea) · Watching: the Willowmere company; Eve reinforces the surroundings
Location: Willowmere
Outcome: A full-strength strike from behind does nothing to Phill (the body itself resists; no barrier or absorption); only his shirt is cut, and he repairs it with a thought. A blow against his raised finger rings (CLANG); an enlarged axe booms; still no damage, and the axe is undamaged. Valdemar: "I'm going to need a bigger axe."
Related: EXP-ASC-0559
Tags: #valdemar #axe #durability #consenting-test #post-cp096
Source: callback 474.

## FIGHT-ASC-0263 — The Valhal students try to make Phill react (the equipment wager)
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-002_messages-0101-0200.md msg 0167 — "Absolutely"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-003_messages-0201-0300.md msg 0266 — "*The healer breaks into a delighted smile.* **Healer"
Kind: test · Status: complete (five students win gifts) · Who: Phill vs. a queue of Valhal students: the spearwoman, a warhammer student, a lightning mage, a shield-bearer, a spatial-displacement mage, a twin-blade swordsman, the healer Elara and others · Watching: Valdemar, Gudrun, Umbra, Clara, the class instructor
Location: the Valhal training hall
Outcome: Wager (0193): anyone who makes Phill react wins equipment of their choice. Winners: the shield-bearer makes him laugh ([The Shield of Understanding]); the spatial mage moves the floor and he steadies himself ([The Wandering Horizon]); the spearwoman flicks a pebble at his tea and he erases it ([The Spear of Honest Measure]); the swordsman's [Returning Momentum] widened his eyes ([The Twin Principles]); Elara baits him into accepting her warming spell ([The Hands That Learn]).
Related: EXP-ASC-0560, EXP-ASC-0561, EXP-ASC-0563
Tags: #valhal #students #wager #elara #spearwoman #post-cp096
Source: callback 475.

## FIGHT-ASC-0264 — Phill vs. the last Valhal student: the lesson-spar against forms
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-003_messages-0201-0300.md msg 0272 — "*The final student steps forward. A young man dresse"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-003_messages-0201-0300.md msg 0292 — "*The student looks at your short sword and then at h"
Kind: spar · Status: complete (the student touches Phill's sleeve) · Who: Phill (one short sword, speed restricted) vs. a young swordsman with a wooden practice sword · Watching: Valdemar, Gudrun, Umbra, Clara, the instructor and class
Location: the Valhal training hall
Outcome: The student trades the equipment prize for a lesson. Phill breaks his reliance on rehearsed forms ("Forget form, hit me"); the student touches his sleeve ("I got you!") and decides to develop his own forms. The instructor will change the training to include more experimentation.
Tags: #valhal #lesson #forms #post-cp096
Source: callback 475.

## FIGHT-ASC-0265 — Phill vs. Valdemar: the motionless spar of actualised cuts and parries
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-004_messages-0301-0400.md msg 0381 — "Absolutely *i take a stance*"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-004_messages-0301-0400.md msg 0398 — "*You meet Valdemar's physical swing with your blade "
Kind: spar · Status: complete (non-competitive, experimental) · Who: Phill (combat divine form, long blade) vs. Valdemar (axe, authority-actualised cuts) · Watching: Gudrun, Umbra, Clara, Elara
Location: the Valhal training hall
Outcome: Valdemar's actualised cuts are parried by Phill's blade carrying conceptual weight; a cut placed straight on the shoulder fails against his natural conceptual durability. Phill parries without moving; they trade feints, three-cut attacks and a cut that is also a parry, then combine physical and conceptual strikes. Clara: Valdemar's Records changed throughout; he has established new martial principles.
Related: EXP-ASC-0565
Tags: #valdemar #authority #actualised-cut #parry #post-cp096
Source: callback 475.

## FIGHT-ASC-0266 — Unreasonable Odds hunt 1: the bronze-feathered wind bird (peak D-grade restrictions)
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-005_messages-0401-0500.md msg 0461 — "Let's go! *i shout in a whisper*"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-005_messages-0401-0500.md msg 0468 — "*The bird launches itself upwards, only to collide h"
Kind: monster · Status: complete (killed) · Who: Phill (support: healing and barriers), Jake, Artemis, Art, Clara (scouting), all restricted to peak D-grade, vs. a late C-grade bronze-feathered wind bird
Location: an unnamed hunting planet under a pale golden sky
Outcome: An angled barrier drives its dive into the ground; Art is cut by the beak and healed; Phill seals the bird's area attack inside a barrier shell and it shreds itself, then a barrier above stops its launch; Art pins it, Artemis hits the chest and Jake's arrow kills. The carcass then vanishes as the causal sandwich debt is settled (EXP-ASC-0567).
Related: EXP-ASC-0567
Tags: #hunt #unreasonable-odds #d-grade-restriction #sandwich #post-cp096
Source: callback 476.

## FIGHT-ASC-0267 — Unreasonable Odds hunt 2: the pair of bronze birds above the plateau
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-005_messages-0401-0500.md msg 0475 — "Yep, I'm happy to stay as support"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-005_messages-0401-0500.md msg 0488 — "*Your barrier materialises across the bird's escape "
Kind: monster · Status: complete (both killed) · Who: Phill (support), Jake, Artemis, Art, Clara, peak D-grade, vs. two bronze wind birds
Location: a rocky plateau on the hunting planet
Outcome: Phill gives Art climbing air platforms and launches her with springboard barriers through the birds' combined vortex; a bowl-shaped barrier over a beak reflects its wind blast. Art kills the first; the second, poisoned, is forced down at the ridge and killed by Jake, Artemis and Art. Phill's restricted mana runs low. Lunch for tomorrow's classes ("Operation Lunchbox").
Tags: #hunt #unreasonable-odds #barriers #art #post-cp096
Source: callback 476.

## FIGHT-ASC-0268 — Unreasonable Odds vs. a freshly evolved B-grade flightless bird, with D-grade engineering
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-006_messages-0501-0600.md msg 0539 — "*i guide Clara into making a series of barriers desi"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-006_messages-0501-0600.md msg 0548 — "*Your remaining mana flows into the ground, taking o"
Kind: monster · Status: complete (killed) · Who: Phill, Clara, Jake (bait), Artemis, Art, all at peak D-grade, vs. an 8-metre charcoal-feathered B-grade bird
Location: the hunting planet
Outcome: Jake baits; Phill's barriers lock the knee and slope under the foot so the bird breaks its own leg; Clara's dormant barriers seal its retreat; staple barriers anchor neck and leg to the earth; Clara's dish turns its throat blast back into its beak; Phill's last mana sinks the bindings into stone and the archers and Art finish it. Phill and Clara end mana-exhausted (Artemis's mana potion).
Related: EXP-ASC-0568
Tags: #hunt #unreasonable-odds #b-grade #barriers #clara #post-cp096
Source: callback 476.

## FIGHT-ASC-0269 — Phill severs and causally eradicates Arthur (Day 113)
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-011_messages-1001-1100.md msg 1027 — "*i stand up. I access my genesis systems and put a f"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-011_messages-1001-1100.md msg 1034 — "*Villy studies you for a moment before gradually wit"
Kind: other · Status: complete (Arthur gone) · Who: Phill vs. Arthur (his first separate cognitive thread, given an F-grade body) · Watching: Villy (independent containment)
Location: a private room at Willowmere inside a 1000:1 temporal bubble and Villy's containment
Outcome: Phill sets a resurrection flag on Arthur in the Genesis systems, pushes his thread into a body restricted to F-grade, severs the connection, then imposes causal eradication from all causal chains and timelines. No Truesoul, continuity or causal endpoint survives; Phill permanently loses four cognitive threads; memories of Arthur remain his own.
Tags: #arthur #causal-eradication #villy #threads #post-cp096
Source: callback 479.

## FIGHT-ASC-0270 — Phill vs. Carmen: the unarmed spar at equal attributes
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-018_messages-1701-1800.md msg 1753 — "yeah i'll equalise to your attributes Otherwise unre"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-018_messages-1701-1800.md msg 1780 — "*Carmen's combination sails over your head as you su"
Kind: spar · Status: complete (Phill throws and sweeps her twice) · Who: Phill (attributes matched to hers, unarmed martial arts) vs. Carmen (early B-grade Runemaiden, boxer)
Location: where Carmen was training, inside Phill's 1000:1 time-dilation field
Outcome: Phill reads her runes' activation to predict strikes, redirects force back through her arm with a hammerfist, hip-throws her and sweeps her legs. Carmen adapts repeatedly and returns to her boxing; she lands a jab. The spar feeds the assessment and rune redesign (EXP-ASC-0583).
Related: EXP-ASC-0583
Tags: #carmen #runemaiden #unarmed #martial-arts #post-cp096
Source: callback 482.

## FIGHT-ASC-0271 — Phill vs. Carmen: the rematch with the temporary rune overlay
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-018_messages-1701-1800.md msg 1799 — "sure *I smile and take a stace*"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-019_messages-1801-1900.md msg 1802 — "*You redirect Carmen's opening jab and attempt the s"
Kind: spar · Status: complete (Carmen puts Phill on his back) · Who: Phill (same conditions) vs. Carmen (with Phill's temporary runic overlay)
Location: the same place, inside the dilation field
Outcome: Her defensive runes no longer interrupt her offence and no longer telegraph; she lands a rib punch and a glancing hook, counters his hip throw and puts him on his back; about 20 more minutes of sparring. She decides to make the changes permanent and asks to learn the network.
Related: EXP-ASC-0584, EXP-ASC-0585
Tags: #carmen #runemaiden #rune-overlay #post-cp096
Source: callback 482.

## FIGHT-ASC-0272 — The Pit of Minagi, round one: Vilastromoz vs. 2,333 Minagas
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-020_messages-1901-1992.md msg 1901 — "deal"
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-020_messages-1901-1992.md msg 1948 — "*Umbra smiles and settles back into your embrace.* *"
Kind: battle · Status: complete (Villy concedes at 1,238 eliminations) · Who: Villy vs. 2,333 Minagas (2,316 divine plus 17 mortal) · Watching: Phill (resurrecting the eliminated), Umbra, Clara (measurements), Jake; later Valdemar and Gudrun
Location: an arena built for the purpose in Nevermore
Outcome: Proper combat, no permanent deaths, poison allowed; Phill resurrects every eliminated Minaga to the stands. The collective's interconnected array forces Villy back once; after Phill's taunt Villy kills all 17 mortal Minagas. Final 1,238 of 2,333 (53.1%) eliminated; voluntary concession. Predictions: Phill 800, Jake 650, Umbra 900, Valdemar 1,000; above 950 Villy won the right to plan Phill and Umbra's next date.
Related: FIGHT-ASC-0273
Tags: #pit-of-minagi #villy #minaga #nevermore #post-cp096
Source: callback 482.

## FIGHT-ASC-0273 — The Pit of Minagi, round two: Valdemar vs. 2,333 Minagas (Valdemar wins, 2,333 of 2,333)
Start: TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-020_messages-1901-1992.md msg 1961 — "Oh valdemar! practice the technique we were working "
End:   TX-ASC-20261213-001 canons/ASCENDANT/transcripts/sessions/2026-12-13/TX-ASC-20261213-001/shard-020_messages-1901-1992.md msg 1992 — "**Umbra:** Precisely, darling. Concealing the nature"
Kind: battle · Status: complete (Valdemar eliminates all 2,333; continued in `TX-ASC-20261214-001` msgs 0001–0022) · Who: Valdemar (axe, conceptual cuts) vs. 2,333 Minagas · Watching: Phill (resurrecting), Umbra, Clara, Jake, Villy, Gudrun
Location: the Pit of Minagi arena in Nevermore
Outcome: Valdemar practises the conceptual cut Phill taught him (cuts placed independently of the axe, up to three at once) and passes Villy's 1,238 and Gudrun's 1,800. The Minagas can block single conceptual cuts but not hold the weight while also stopping the physical blow. Predictions: Phill 1,500, Jake 1,600, Gudrun 1,800, Valdemar all. Final results board: Valdemar 2,333, Vilastromoz 1,238, Minagas permanently lost 0; Phill heals Valdemar afterwards. Rounds three and four: FIGHT-ASC-0275 and -0276.
Related: FIGHT-ASC-0272, FIGHT-ASC-0265, FIGHT-ASC-0275
Tags: #pit-of-minagi #valdemar #minaga #conceptual-cut #post-cp096
Source: callbacks 482 and 483 (end: `TX-ASC-20261214-001` msg 0022 — "*Valdemar's accumulated injuries disappear, his depl").

## FIGHT-ASC-0274 — Phill's durability test: Minaga's strongest divine instance, then all 2,316 divine Minagas combined
Start: TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0031 — "*I teleport into the middle of the arena* I'll jus"
End:   TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0038 — "**Minaga:** Coordinated offensive magic it is, the"
Kind: test · Status: complete · Who: Phill (natural attributes, standing still, no skills or Authority) vs. Minaga's strongest divine instance, then 2,316 divine Minagas acting as one
Location: the Pit of Minagi arena in Nevermore
Outcome: A concentrated divine blast, then a stronger focused one, then the combined working of every divine Minaga: Phill does not move or flinch. Asked whether his attributes changed, he says "slightly". Clara declines to disclose them. Minaga withdraws the option that let Phill keep his full attributes.
Related: FIGHT-ASC-0275, EXP-ASC-0588
Tags: #pit-of-minagi #minaga #durability #post-cp096
Source: callback 483.

## FIGHT-ASC-0275 — The Pit of Minagi, round three: Phill vs. 2,333 Minagas (restricted)
Start: TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0050 — "**Clara:** Three... two... one... BEGIN! *The time"
End:   TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0056 — "*All 2,333 Minagas return to life, fully restored."
Kind: battle · Status: complete (Phill wins, 00:54.87) · Who: Phill vs. 2,333 Minagas (2,316 divine plus 17 mortal) · Watching: Umbra, Clara (timing), Jake, Villy, Valdemar, Gudrun
Location: the Pit of Minagi arena in Nevermore
Outcome: Terms: attributes capped at the arithmetic mean of all 2,333 Minagas; physical combat and non-conceptual combat skills only; no magic, no conceptual attacks, no time pausing, no Authority attacks; Regalia without its attribute enhancements, [Finality without Precedence] and [Silence that Remains]. Phill uses [Beyond the Veil], [Beyond Every Horizon: Stride], [The Unwritten Hunt: Arsenal + Opposition] and [The Infinite Mind: Instinct + Analysis]. 212 eliminations at 6 s, 586 at 14 s, 1,312 at 29 s, 2,000 at 43 s; all 2,333 at 00:54.87 (42.52 per second). Predictions: Jake 12 min, Villy 8, Gudrun 18, Valdemar 5, Umbra 3 (winner), Clara 4:30; Phill abstained. Phill resurrects everyone.
Related: FIGHT-ASC-0272, FIGHT-ASC-0273, FIGHT-ASC-0276
Tags: #pit-of-minagi #phill #minaga #restricted-combat #post-cp096
Source: callback 483.

## FIGHT-ASC-0276 — The Pit of Minagi, round four: Umbra vs. 2,333 Minagas
Start: TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0074 — "*Umbra glances over her shoulder, smiling mischiev"
End:   TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-001_messages-0001-0100.md msg 0094 — "*Gudrun smiles knowingly and returns her attention"
Kind: battle · Status: complete (Umbra wins, 2,333 eliminations) · Who: Umbra (unrestricted, concealed) vs. 2,333 Minagas · Watching: Phill (resurrecting, then sharing his perception with everyone except the Minagas), Clara, Jake, Villy, Valdemar, Gudrun
Location: the Pit of Minagi arena in Nevermore
Outcome: Umbra vanishes; the Minagas cannot find her and fall in formation after formation (37, 89, 214, 412 eliminations early on). Phill finds her with his perception and shares it so the audience can watch (Gudrun: "she's almost dancing"). Phill resurrects the fallen repeatedly. Complete victory. Afterwards (msgs 0146–0148) Umbra asks him to ask her before sharing her perception of concealed techniques.
Related: FIGHT-ASC-0275
Tags: #pit-of-minagi #umbra #minaga #concealment #post-cp096
Source: callback 483.

## FIGHT-ASC-0277 — Phill vs. Valdemar at matched conventional attributes, unrestricted
Start: TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-002_messages-0101-0200.md msg 0105 — "deal ((Gudruns risk-o-meter immediately shifts))"
End:   TX-ASC-20261214-001 canons/ASCENDANT/transcripts/sessions/2026-12-14/TX-ASC-20261214-001/shard-002_messages-0101-0200.md msg 0110 — "*You activate [Inviolable Existence: Restoration],"
Kind: duel · Status: complete (Phill wins in the first exchange; Valdemar restored) · Who: Phill's combat body (1,000,000 threads, qualitative attributes, skills and Authorities unrestricted) vs. Valdemar (matched conventional attributes, divine power, Authority, axe) · Watching: Umbra (in Phill's arms through the regular body), Villy, Gudrun, Clara, Jake, Minaga
Location: the Pit of Minagi arena in Nevermore
Outcome: Gudrun's Risk-o-meter reads "Extreme danger — Having fun: Yes" the moment Phill agrees. Valdemar's axe and three conceptual cuts meet [Inviolable Existence: Aegis + Continuity]; [Beyond Every Horizon: Time + Causality], [The Unwritten Hunt: Godfall + Opposition, Desolation, Finality], Stride and [Finality without Precedence] end the fight with Valdemar's death. Phill restores him with [Inviolable Existence: Restoration], Truesoul included; the meter reads Safe. Valdemar: "I couldn't even cut through your defences."
Related: EXP-ASC-0589, EXP-ASC-0590, FIGHT-ASC-0265
Tags: #valdemar #anti-primordial-technique #risk-o-meter #matched-attributes #post-cp096
Source: callback 484.

## FIGHT-ASC-0278 — Eric (Phill's merchant body) vs. Lyra: the shop assassination attempt
Start: TX-ASC-20261216-012 canons/ASCENDANT/transcripts/sessions/2026-12-16/TX-ASC-20261216-012/shard-001_messages-0001-0050.md line 445 — "Then Lyra emerges from concealment inside the shop, holding a dagger."
End:   TX-ASC-20261216-012 canons/ASCENDANT/transcripts/sessions/2026-12-16/TX-ASC-20261216-012/shard-001_messages-0001-0050.md line 593 — "She withdraws into the shadows, abandoning the assassination attempt."
Kind: ambush · Status: complete (Lyra withdraws; no kill) · Who: Phill's merchant body "Eric" (disguised late D-grade, defensive bracelet) vs. Lyra (Court of Shadows operative on a contract) · Watching: none (neighbours arrive after)
Location: Eric's enchantment shop, a mercantile planet's market street
Outcome: Lyra attacks with a shadow-infused dagger and shadow-mana pulses; Eric's defensive bracelet pulses her back and shields him; the shop alarm and Eric's cries draw neighbours and she withdraws "Not tonight." Umbra's instruction beforehand: keep the cover, defend yourself, spare the operative if possible.
Related: none
Tags: #lyra #eric #court-of-shadows #contract #merchant-body #post-cp096
Source: callback 061.

## FIGHT-ASC-0279 — The Starseizing Titan strikes Phill: full strength, then hammer and Authority
Start: TX-ASC-20261217-019 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-019/shard-001_messages-0001-0036.md msg 0013 — "I'm sure we can find a mutual interest to exchange *I turn to the tita"
End:   TX-ASC-20261217-019 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-019/shard-001_messages-0001-0036.md msg 0024 — "*The Titan considers this, folding his arms.* **Starseizing Titan:** T"
Kind: consenting combat test · Status: complete (no damage) · Who: The Starseizing Titan vs. Phill's combat manifestation (skills not used) · Watching: Valdemar, Villy, Umbra, Clara, the other Primordials
Location: A spatial isolation made by the Wyrmgod, Villy's terrace
Outcome: The Titan's full physical blow and then a hammer blow with his Authority cause no damage; Phill felt the Authority but it made no meaningful difference; the Titan concedes the durability test. Clara compares attributes (Phill Toughness 1.155 quadrillion vs the Titan's Strength 2.84 billion).
Related: EXP-ASC-0633
Tags: #starseizing-titan #durability #phill-no-skills
Source: callback 504.

## FIGHT-ASC-0280 — Phill vs. Stormild at matched attributes, no skills (free-form mana control)
Start: TX-ASC-20261217-021 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-021/shard-001_messages-0001-0026.md msg 0005 — "Good! -valdemar: get stronger battlebrother, next time I want to feel "
End:   TX-ASC-20261217-021 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-021/shard-001_messages-0001-0026.md msg 0020 — "*Stormild's feathers regain their pristine appearance as you restore h"
Kind: duel · Status: complete (Stormild yields; Phill restores her) · Who: Phill's combat manifestation (divine form, all skills restricted, free-form mana control) vs. Stormild (matched conventional and qualitative attributes, Authority unrestricted) · Watching: Umbra (holding Vex and Pip), Valdemar, Villy, Clara, Jake, Minaga and the other Primordials
Location: A large open arena made by the Wyrmgod above Villy's terrace
Outcome: Phill contains and disrupts her storm with independent ribbons, spatial vortices and frequency-cancelling mana, cuts space and mana with manually applied Desolation, attunes to her mana and drains it, reflects her charge and wraps her in his ribbons; she surrenders; he restores her health and resources. Valdemar: two Primordials, the second without skills.
Related: FIGHT-ASC-0277
Tags: #stormild #duel #no-skills #free-form-mana-control #desolation #attunement
Source: callbacks 505 and 506.

## FIGHT-ASC-0281 — Valdemar vs. the overseeing god of the forced-reproduction facility
Start: TX-ASC-20261217-027 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-027/shard-001_messages-0001-0018.md msg 0008 — "*Your three manifestations join the respective intervention teams.* *A"
End:   TX-ASC-20261217-027 canons/ASCENDANT/transcripts/sessions/2026-12-17/TX-ASC-20261217-027/shard-001_messages-0001-0018.md msg 0010 — "### **Case 001 — Research facility** *The activation loses its connect"
Kind: ambush · Status: complete (the god is incapacitated) · Who: Valdemar (with Aeon preventing temporal escape) vs. the overseeing god of Case 002 · Watching: Phill's manifestation, Umbra's teams
Location: Case 002 facility, forced Bloodline reproduction, Bloodline Accords intervention
Outcome: Valdemar breaches the outer defences; when the god gathers divine energy he is overwhelmed and incapacitated and taken into Aeon's custody (later reduced to E-grade by Phill, see EXP-ASC-0637).
Related: EXP-ASC-0637, EXP-ASC-0635
Tags: #bloodline-accords #valdemar #aeon #overseeing-god #forced-reproduction
Source: callback 512.

## FIGHT-ASC-0282 — Jake vs. Gwyndyr at equal B-grade ("WHO BOWS BETTER!?")
Start: TX-ASC-20261218-002 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-002/shard-001_messages-0001-0060.md msg 0036 — "*The observation bubble rises above the arena, entirely removed from i"
End:   TX-ASC-20261218-003 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-003/shard-001_messages-0001-0066.md msg 0038 — "*Jake begins layering his attacks more deliberately. Instead of simply"
Kind: duel · Status: complete (Gwyndyr ejected and healed by the arena) · Who: Jake Thayne vs. Gwyndyr (matching Legendary B-grade bows, no divine functions) · Watching: Phill, Clara, Artemis (adjudicating from the observation bubble)
Location: The temporary reality "WHO BOWS BETTER!?" (woodland, broken elevations, open ground), Day 115 evening
Outcome: Jake out-hunts the Crimson Flame god: peekaboo with One Step and katars, burns on both sides, then shorter One Step bursts that fold escape and attack together (lessons from his spar with Phill); his counterattack lands an otherwise fatal strike and the arena ejects Gwyndyr.
Related: EXP-ASC-0639
Tags: #jake #gwyndyr #hunter-vs-archer #one-step #katars #peekaboo #equal-grade #artemis-commentary
Source: callbacks 519 and 520.

## FIGHT-ASC-0283 — Phill (assassin) vs. Gwyndyr at B-grade, round 1
Start: TX-ASC-20261218-003 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-003/shard-001_messages-0001-0066.md msg 0062 — "*Artemis accepts control of the observation bubble, settling inside wi"
End:   TX-ASC-20261218-004 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-004/shard-001_messages-0001-0032.md msg 0014 — "*Gwyndyr catches the faint movement of leaves and responds with a dire"
Kind: spar · Status: complete (Gwyndyr concedes) · Who: Phill (B-grade restrictions, Regalia off, bow, two short swords, two knives) vs. Gwyndyr (B-grade restrictions) · Watching: Jake, Artemis, Clara (observation bubble)
Location: The arena (woodland, rocky outcrops, a clearing), Day 115 evening
Outcome: Phill suppresses every branch and leaf reaction, leaves shadow anchors, shoots into shadow portals while standing still, steps out of an arrow's shadow and out of Gwyndyr's own shadow, then waits; when Gwyndyr's flame throws new shadows he rises behind him with a dagger at his throat ("dead."). Gwyndyr concedes; the later replay and Phill's stated method (injure, disorientate, build uncertainty, wait, punish) are in callback 521.
Related: FIGHT-ASC-0282
Tags: #phill #gwyndyr #assassin #shadow-portals #stealth #arrow-shadow-step #shadow-of-the-opponent #waiting #b-grade-restricted
Source: callbacks 520 and 521.

## FIGHT-ASC-0284 — Phill (agile shadow armour) vs. Gwyndyr at B-grade, round 2
Start: TX-ASC-20261218-004 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-004/shard-001_messages-0001-0032.md msg 0031 — "*I wrap myself in shadow armour in the agile form, manifest 2 short sw"
End:   TX-ASC-20261218-005 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-005/shard-001_messages-0001-0028.md msg 0006 — "((You're right to challenge that. I've been treating the B-grade restr"
Kind: spar · Status: complete (Gwyndyr yields) · Who: Phill (agile shadow armour, two shadow short swords, physical enhancement within B-grade limits) vs. Gwyndyr (B-grade restrictions) · Watching: Jake, Artemis, Clara
Location: The same arena, a single clearing in plain sight, Day 115 evening
Outcome: A hyper-aggressive, mobile fight after the owner's correction (the restriction limits underlying power, not technique): a kick, shadow lashes, reinforced strikes, blunt forearm extensions and a palm that launches Gwyndyr; Phill ends over him with one sword at his throat and one on his bow arm. "I yield." The owner ruled the strength increase is a mix of speed and strength.
Related: FIGHT-ASC-0283, FIGHT-ASC-0285
Tags: #phill #gwyndyr #shadow-armour #agile-form #hyper-aggressive #owner-ruling
Source: callback 521 and 522.

## FIGHT-ASC-0285 — Phill (B-grade) vs. the unrestricted divine Gwyndyr
Start: TX-ASC-20261218-005 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-005/shard-001_messages-0001-0028.md msg 0018 — "*Artemis lowers her hand.* **Artemis:** Begin! *Gwyndyr draws.* *There"
End:   TX-ASC-20261218-006 canons/ASCENDANT/transcripts/sessions/2026-12-18/TX-ASC-20261218-006/shard-001_messages-0001-0036.md msg 0006 — "*Gwyndyr's grip closes around your wrist.* *The armour erupts into bar"
Kind: spar · Status: complete (Gwyndyr ejected and healed by the arena; victory by protective ejection) · Who: Phill (B-grade restrictions: full melee armour, shadow domain [Dominion of the Horizonless Hunt], shadow clones at 1,000 threads each) vs. Gwyndyr (unrestricted divine capabilities and his own equipment) · Watching: Jake, Artemis, Clara
Location: The same arena, Day 115 evening
Outcome: Phill teleports behind Gwyndyr, forms his domain and a Desolation-coated greatsword, adds an agile clone and a second heavy clone ("THREE PHILLIES!"), slopes the domain to redirect a divine eruption, switches places with the agile clone to turn Gwyndyr's committed shot into a thrust, and when Gwyndyr catches his wrist turns it into barbed Desolation spikes and throws him into both greatswords; the arena ejects Gwyndyr. Not a victory over his raw divine attributes.
Related: FIGHT-ASC-0284
Tags: #phill #gwyndyr #divine-vs-b-grade #shadow-domain #clones #desolation #grappling-hook #ejection #dominion-of-the-horizonless-hunt
Source: callbacks 522 and 523.

## FIGHT-ASC-0286 — Phill (the Unbound) vs. the Twelve Primordials, round 1: the atomised arenas
Start: TX-ASC-20261219-012 canons/ASCENDANT/transcripts/sessions/2026-12-19/TX-ASC-20261219-012/shard-001_messages-0001-0058.md msg 0058 — "*Villy's grin widens, his expression briefly carrying genuine affectio"
End:   TX-ASC-20261219-017 canons/ASCENDANT/transcripts/sessions/2026-12-19/TX-ASC-20261219-017/shard-001_messages-0001-0010.md msg 0008 — "*You store Derek and remove the spatial isolation surrounding Villy's "
Kind: battle · Status: complete (Phill wins; all twelve surrender) · Who: Phill (human manifestation, no equipment; attributes capped at the highest of each among the twelve; no skills, free-form only; Authority as conceptual weight only; adaptation allowed) vs. Valdemar, Villy, Aeon, Eversmile, Rigoria, Stormild, Inmortau, the Daofather, the Holy Mother, the Starseizing Titan, the Wyrmgod, Yggdrasil · Watching: Umbra, Jake, Clara, Minaga (and the eliminated Primordials)
Location: Minaga's isolated arena (mountains, oceans, a plain), Day 115 evening
Outcome: Phill severs expenditure from depletion, spreads inert-then-hostile Desolation, makes each clone an independent construct of 1,000,000,000 threads, and gives every Primordial a spatially severed arena; mana absorption is reversed, committed strikes are harvested (mostly Valdemar's), and a planted mana flaw with a causal trigger turns recovered mana into Desolation. Order of surrender: Valdemar, the Holy Mother, the Daofather, Aeon (atemporal dome), Rigoria, the Titan, Yggdrasil, Inmortau, the Wyrmgod, Eversmile, Stormild, Villy.
Related: FIGHT-ASC-0287, EXP-ASC-0652, EXP-ASC-0653
Tags: #phill #twelve-primordials #valdemar #villy #aeon #stormild #desolation #spatial-severance #mana-reversal #commitment-exploitation #causal-trigger #atemporal #constructs #derek
Source: callbacks 532 and 533 (debrief 534).

## FIGHT-ASC-0287 — Phill vs. the Twelve Primordials, rematch without spatial severance
Start: TX-ASC-20261219-021 canons/ASCENDANT/transcripts/sessions/2026-12-19/TX-ASC-20261219-021/shard-001_messages-0001-0042.md msg 0002 — "**Minaga:** BEGIN! *Valdemar surges forward, weapon drawn, whilst the "
End:   TX-ASC-20261219-023 canons/ASCENDANT/transcripts/sessions/2026-12-19/TX-ASC-20261219-023/shard-001_messages-0001-0048.md msg 0038 — "*Rigoria surveys the battlefield, then looks at her remaining defensiv"
Kind: battle · Status: complete (Phill wins; all twelve concede) · Who: Phill (human manifestation; same restrictions as round 1 except he may not isolate opponents by spatial severance; mana now finite) vs. the Twelve Primordials (preparing in a 1:1000 hour as a formation) · Watching: Umbra (with Vex), Clara, Jake (moustache), Minaga
Location: The same arena, Day 115 evening
Outcome: The twelve fight as a team; Phill removes the healers first by causal relocation (the Holy Mother, Yggdrasil), then Stormild (a concussive blast tuned to her mana flow), the Wyrmgod, Eversmile and Valdemar (his own committed conceptual attacks redirected), the Daofather, Aeon, Inmortau, Villy and the Titan, and Rigoria concedes last. He spent about 40% of his capped mana, just under 10% on Stormild.
Related: FIGHT-ASC-0286, EXP-ASC-0653
Tags: #phill #twelve-primordials #rematch #causal-relocation #healers-first #non-euclidean #villy-poison #valdemar
Source: callback 535.
