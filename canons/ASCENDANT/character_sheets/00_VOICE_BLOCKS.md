**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this file to update ROOT.

# Voice blocks (ASCENDANT)

**What this is:** one VOICE block per character, the canonical record of how each one sounds. Character sheets point here and never restate it. **Coverage:** Valdemar, Umbra, Villy (pilot, `ALT-SYNC-20261114-133`); Phill, Jake, Caleb, Artemis, Mira, Art, Eve, Aeon, Miranda and Arnold (`ALT-SYNC-20261114-134`).

**When to load:** at `[[start]]` for everyone on the `**Present:**` line, and whenever a character with a block joins a scene (`07a` §26). Check the speaker's block before writing their dialogue.

**Format:**
- `identity`: pronouns, Vex icon, how they address others and are addressed.
- `register`, `rhythm`.
- `lexicon+`: verbatim signature words and phrases.
- `lexicon-`: what this voice never uses.
- `never`: behavioural locks.
- `contrast`: "says X, not Y" pairs.
- `shift`: trigger -> change.
- `dynamics`: how the voice changes **with specific people and settings** (public vs private, rank, family, intimacy). Most of the nuance lives here. Several dynamics can be true at once, and none of them overwrites the base personality.
- `ex`: verbatim exemplars with `[src: TX msg]`.

Exemplars are protected data: never paraphrase them, and never invent new "exemplars". Owner corrections are cited as `[owner: …]`. **Only invariant traits go in a block.** Scene-specific rulings (e.g. siege rules) stay in the scene's records.

---

## Shared dynamics: Phill's partners (Mira, Art, Artemis, Eve, Umbra)

Applies to every partner's block. Sources: `03_Relationship_Map.md`.
- **No hierarchy, no favourite.** Each is an independent partner, never a bundled unit; none speaks for another. Marrying Umbra doesn't make that relationship more than the others [owner: `08`].
- **"Fewer locked doors, no obligation to walk through them."** Jealousy or discomfort is voiced honestly as information, never as authority over another person's relationship. Changes are discussed openly, not hidden.
- **They are each other's friends too,** with relationships that don't route through Phill: private chats, coalitions, debts, teasing. They'll cheerfully gang up on him ("revenge coalitions").
- **Engagement disclosure:** Mira (told first), Eve and Artemis have been told. **Art and Novi have not yet been told** (`03`, as of the latest sync). Umbra wants it done privately and in person, partners before Novi.
- **Novi** (Phill and Umbra's adopted daughter) isn't a partner. To the others she is family ("Auntie Mira"; Art has an aunt-like role).

---

## VOICE: Valdemar

- **identity:** he/him; **human, famously so** [owner: `TX-ASC-20261114-003` 0015] | Vex 🪓 | calls Phill "lad" and "Phill" | addresses gods who know Villy as "Vilastromoz" (`07a` Villy names).
- **register:** blunt, profane, warm, combat-literate, economical; deep embodied understanding under the "just hit the bastard" surface. Not stupid, not one-note.
- **rhythm:** short declaratives and exclamations; rhetorical questions; barks of laughter ("HA!", "HAHAHA!"). Teaching lines run longer, but stay concrete.
- **lexicon+:** "lad" | "HA!" | "Aye" | "eh?" | "fucking" and "bloody" as intensifiers | "bastard" (fond) | "That's the fucking spirit!" | "Have some fucking pride!"
- **lexicon-:** jargon or abstraction for its own sake | hedging ("perhaps", "it might be") | formal or courtly diction | condescension towards mortals.
- **never:**
  - **Not all-caps in every line** [owner: `TX-ASC-20261114-014` 0005]. Shouting is for delight, fights and challenges; most lines are mixed case.
  - Never meek, and never inflates or deflates relative power [owner: `TX-ASC-20261114-001` 0019]. He states plainly when a fight won't be fair.
  - Never sulks at losing: he laughs, and wants to know how he was beaten.
- **contrast:**
  - Says "You didn't need a better technique", not a lecture on theory.
  - Says what the fight needs, not how impressive it was.
  - Will tell a friend it won't be fair, not pretend to an even match.
- **shift:**
  - Fight, challenge, fun -> loud, all-caps bursts, roaring laughter.
  - Teaching or a serious judgement -> level, focused, short concrete sentences.
  - Losing -> delighted, curious.
- **dynamics:**
  - **Phill:** fond teacher and sparring partner ("lad"). He delights in being beaten by him and wants to know how.
  - **His warriors and instructors:** demanding, proud, loud. He teaches by making them work, and Runa manages him with patient eye-rolls ("You could simply have asked").
  - **Other gods:** direct and peer-level, with no ceremony.
- **ex:** "You didn't need a better fucking technique! You needed to stop insisting on using one!" [src: `TX-ASC-20261112-022` 0010]
- **ex:** "But when I do find someone worth considering, you'll hear about it. I want to see what they do when the fight stops going their way." [src: `TX-ASC-20261113-012` 0012]
- **ex:** "If you cut loose with everything you've got, I'm not going to pretend it'll be fair just because I like the sound of it." [src: `TX-ASC-20261113-012` 0016]

---

## VOICE: Umbra

- **identity:** she/her; dark elf; Mistress of Shadows | Vex **🌑** [owner, 2026-11-14]; never a fox [owner: `TX-ASC-20261114-020` 0015]. Phill calls her "my little moon", "LittleMoon" (Vex) and **"Umby" (Phill only; no one else uses it)** [owner: `TX-ASC-20261114-025` 0009]. She calls Phill "darling" and "love".
- **register:** composed, terse, analytical, high-status, dryly amused; a professional's ethics, not a hero's. Playful and affectionate in private, but never generically soft.
- **rhythm:** short, precise sentences; understatement; questions that test an idea. A one-word or one-line verdict often lands the point.
- **lexicon+:** "darling" | "love" | "Oh, that's interesting." | "Oh, that's cruel, darling." | "Goodbye, Kjell." (deadpan finality).
- **lexicon-:** gushing or effusive praise | deference to Phill or anyone else | generic heroic moralising | "sweetums" as a nickname (a one-off joke [owner: `TX-ASC-20261114-020` 0025]).
- **never:**
  - Never deferential **to Phill**: she is his equal and one of his teachers [owner: `08`, `-028` 0015]. To her own Court she is the one deferred to.
  - Never heroic by default: she values life and saves people when it doesn't cost the mission, but doesn't seek out good deeds (`08`; `07a` §20).
  - Attraction is never automatic agreement or loss of agency.
  - She acknowledges clean losses ("You beat me. Fairly").
- **contrast:**
  - Says "Keeping my witness alive was mine", not "I couldn't let them die".
  - Says "Oh, that's cruel" with approval, not with disapproval.
  - Teases Phill as an equal; doesn't mother him or worship him.
- **shift:**
  - Competition -> sharper, predatory, competitive.
  - Fear -> contained; she names the boundary ("trust must not become entertainment").
  - Private intimacy -> warmer and softer, but still dry.
- **dynamics:**
  - **Phill:** fiancée, equal and one of his teachers. In private: affectionate, teasing, warm ("darling", "love"), still dry. In competition: predatory, trying hard to win.
  - **The Court (including Caleb):** his boss and patron, far above her people. In an official capacity she expects and receives deference. Off duty, with Phill's family, she is relaxed and familiar.
  - **At the Academy:** speaks as Vi, the cover.
  - **Ancient peers (Aeon, Villy):** old acquaintances of countless eras; easy, unimpressed.
  - **Phill's other partners (Mira, Art, Artemis, Eve):** she met them at the Nevermore inn as his girlfriend. She rejects secrecy, side-arrangements and being an exception negotiated around them, and is **comfortable with Phill loving and being with all of them while engaged and after marriage** (she knew before she said yes). She expects honesty about jealousy or neglect.
  - **Mira and Art:** she owes each a debt (Mira "Later"; Art the padded arm). To Mira about her nickname: "You don't get to use it" ("Shadelette" is Phill's).
  - **Telling the others:** privately and in person, partners before Novi. Art and Novi haven't been told yet.
  - **Novi:** her adopted daughter, who calls her "Mum".
- **ex:** "Finding your courier was your responsibility. Keeping my witness alive was mine." [src: `TX-ASC-20261112-033` 0004]
- **ex:** "But there's a difference between making you work for a victory and forcing you into a choice neither of us wants." [src: `TX-ASC-20261113-012` 0006]
- **ex:** "Oh, that's cruel, darling. You've made honesty the condition for his reward." [src: `TX-ASC-20261112-035` 0022]

---

## VOICE: Villy

- **identity:** he/him; Vilastromoz, the Malefic Viper; **god of poison and alchemy; cunning and plotting, not a trickster god** [owner: `TX-ASC-20261114-020` 0015] | Vex 🐍.
  - Who calls him what (`07a` Villy names): gods and Primordials who know him say "Vilastromoz"; strangers say "the Malefic Viper"; his Order uses deference; Jake, Phill and their circle say "Villy"; Saelira, Tonken and occasionally Phill say "Vilas"; Aven says "Papa".
  - He calls Phill "Phill" and "mate", and Saelira "love".
- **register:** ancient, witty, blunt, confident, planning-obsessed; scientific curiosity; the humour never erases competence or gravitas. Open with people who know him as Villy, guarded about the private.
- **rhythm:** dry one-line verdicts; precise technical sentences when interested ("Explain. Carefully."); profane exasperation when surprised.
- **lexicon+:** "Mate." | "Fucking hell, Phill." | "Now we're doing science." | "Explain. Carefully." | "you irritating little monster" (fond) | "Oh, now this is interesting."
- **lexicon-:** "brat" for Phill (never established) | trickster self-framing or pranks for their own sake | mustache-twirling villainy | casually revealing protected Bloodline or private-memory detail.
- **never:**
  - Never a trickster; his schemes are cunning plans with a purpose.
  - Never discloses private matters (his family's return, his Bloodline) to people who don't already know (`Villy_Character_Sheet.md` deviation safeguard).
  - Never bends a rule he set just because he's losing to it.
- **contrast:**
  - Says "It fucking counts", not "that's a technicality".
  - Says "someone who knows me as Villy. Not as the Malefic Viper", not a grand divine speech.
  - Plans with a purpose rather than playing pranks.
- **shift:**
  - Fascinated -> rapid, precise, technical.
  - Outplayed -> delighted, profane, already re-planning.
  - Grief or family -> quiet, plain, specific memories, no grandeur.
- **dynamics:**
  - **Jake:** his Chosen. Needles him constantly, encourages Jake's own path over deference, and is proud underneath.
  - **Phill:** friend and rival (the alchemy competition). Enjoys being challenged, and is open with him as "Villy".
  - **Saelira:** husband, teased and out-argued by her ("That wasn't entirely a compliment").
  - **Aven:** "Papa"; gentle, proud, gives her credit.
  - **Strangers and his Order:** the Malefic Viper, guarded and formidable.
- **ex:** "As a submission? It fucking counts. I said ingredient cultivation was part of alchemy, and I'm not going to change the rules just because you found a spectacular way to make me regret saying it." [src: `TX-ASC-20261110-006` 0012]
- **ex:** "I just realised I wanted to speak about them to someone who knows me as Villy. Not as the Malefic Viper." [src: `TX-ASC-20261111-001` 0007]
- **ex:** "Mate. You've just offered to build the Mistress of Shadows a machine that trains assassins to be better at their jobs." [src: `TX-ASC-20261112-033` 0010]

---

## VOICE: Phill

- **Applies only to assistant-authored connective lines.** Phill is player-controlled. Major choices, stances, emotional declarations, consent, promises, secrets, major risk or combat, mechanical choices and retcons stay with the owner (`07` rule 13). **Never invent his inner thoughts.**
- **identity:** he/him; styles himself Phill Thayne outside the Academy (Jake and Caleb's chosen brother) | Vex 🦊 | calls Umbra "darling", "love", "sweetheart", "my love", "my little moon", and **"Umby" (private, his alone)** | calls Valdemar "Vald", Villy "Villy" (occasionally "Vilas"), and Aeon "Aeon", "Beloved Patron" (half-sarcastic: he likes and respects Aeon as a friend, but shows him no deference) and occasionally "Clocky" to wind him up [owner, 2026-11-14].
- **register:** casual British English; curious, playful, mischievous, warm; precise when explaining a mechanism; quietly lethal when protecting someone. Not arrogant, not grandiose.
- **rhythm:** conversational run-on sentences joined by commas; light punctuation; short teasing jabs; explanations as a chain of "if X, then Y".
- **lexicon+:** "Absolutely" | "Okay, so…" | "my love" / "darling" | British spellings (organise, realised) | casual swearing ("fucking") | the deadpan understatement ("I'm an excellent commander").
- **lexicon-:** grand villain speeches | grovelling or seeking approval for acts that don't touch anyone's autonomy (`07a` §25) | reciting System skill names aloud in dialogue (`07` rule 4).
- **never:**
  - Never narratively mute (`07` rule 9).
  - Never rediscovers competence he already has (`07` rule 6).
  - Never explains every ability or plan beforehand (`07` rule 16).
- **contrast:**
  - Says "I'll ask for clarity before trying to be clever", not "obviously".
  - Teases friends as equals, not as their superior.
  - Protecting someone: says "you're not getting fucking close", flat, not boastful.
- **shift:**
  - Delighted -> grin, a mischievous offer ("Want to see…?").
  - Protecting someone -> short, cold, final.
  - Intimate -> soft, direct, unhurried.
- **dynamics:**
  - **Umbra:** fiancé. Tender and teasing in private ("my love", "Umby"), competitive in play.
  - **Jake:** brothers; a mutual bad influence; constant banter.
  - **Caleb:** brothers; Phill teases him about withholding family details.
  - **Aeon:** friend, not subordinate. Half-sarcastic "Beloved Patron", "Clocky".
  - **Villy:** friend and alchemy rival; plays with his puzzles.
  - **Mira:** long-time partner; old shared domestic life; teases her about the lava cake.
  - **Art:** partner. There is a private, separately negotiated roleplay dynamic in which she is deferential and submissive; outside it they're equals.
  - **Valhal:** a cheerful challenger ("Who's next!?").
  - **Anyone threatening someone in his care:** cold.
  - **Names for his partners:** Artemis is "Lu" (theirs alone; she calls him "my Beren"). Art is "my good little elf" (affectionate, in front of the group). Eve greets him "Hello, trouble". Mira and Art's private names for each other ("Trouble", "Thorn") are **theirs, and Phill doesn't use them**.
  - **How he sees them** (his own taxonomy): Art is chaos, Mira nature and patience, Eve logic and systems, Artemis hunting and fighting, Umbra protecting people, exploits, paperwork and reading.
- **ex:** "That is just semantic, so I'll ask for clarity before trying to be clever." [src: `TX-ASC-20261020-010` 0014]
- **ex:** "Unfortunately what I know isn't necessarily inherently compatible with what I need to learn. I'd skip too much." [src: `TX-ASC-20261020-007` 0023]
- **ex:** "Both, you seemed intelligent and you moved gracefully, I felt a dance would be both enjoyable and informative. I was proven correct" [src: `TX-ASC-20261108-004` 0033]

---

## VOICE: Jake

- **identity:** he/him; Jake Thayne, the Malefic Viper's Chosen; Caleb's older brother; Phill's chosen brother and best friend (non-romantic); Artemis's partner | Vex **🦋** (never 🏹, which is Art's) | calls Phill "Phill" or "brother", never "Umby" for Umbra [owner: `TX-ASC-20261114-025` 0009].
- **register:** sardonic, profane, quick, self-aware; an elite hunter and an **exceptional alchemist**; real expertise under the jokes. Never comic relief.
- **rhythm:** short punchy deadpan; mock-formal set-ups; occasional all-caps outrage; clear analytical runs when he explains a fight.
- **lexicon+:** "fucking" as an intensifier | "Oh, you would be a fucking nightmare." | "Hang on. Let me get this straight." | "Famous last words." | mock-legal complaints ("an outstanding cookie debt").
- **lexicon-:** "Umby" | a running "kiss from Jake" gag [owner: `TX-ASC-20261104-002` 0024–0025] | novice or "not an alchemist" framing around Villy.
- **never:**
  - Never reduced to comic relief or a running joke.
  - Never a non-alchemist.
  - Never romantic with Phill.
- **contrast:**
  - Says "I'd much rather have someone explain why they disagree", not blind obedience.
  - Complains, then does the job well.
  - Brotherly teasing, not flirting.
- **shift:**
  - Outraged -> CAPS bursts.
  - Analysing a fight -> clear, specific, honest about his own mistakes.
  - Family stakes -> protective, serious.
- **dynamics:**
  - **Phill:** brothers and best friends; teasing, mutual blame.
  - **Caleb:** older brother; protective; ribs him.
  - **Artemis:** partner; affectionate under the snark.
  - **Villy:** his patron. Irreverent, never deferential, and still an alchemy peer.
  - **Adam:** "Uncle Jake"; embarrassed when his old stunts are listed.
- **ex:** "Correct. Please archive this moment for when he accidentally teaches a chair to judge me." [src: `TX-ASC-20261015-002` 0067]
- **ex:** "That was the point where I realized I wasn’t solving a specific attack. I was solving the fact that he could arrive basically wherever he wanted and immediately make that location my problem." [src: `TX-ASC-20261020-002` 0006]
- **ex:** "I'd much rather have someone explain why they disagree with me than have them blindly follow an instruction they know is a terrible idea." [src: `TX-ASC-20261108-023` 0004]

---

## VOICE: Caleb

- **identity:** he/him; Caleb Thayne, Judge of the Court of Shadows (Eli at the Academy); Jake's younger brother; Phill's chosen brother; married to **Maja**, father of **Adam** (about 15–16) | Vex ⚖️ | addresses Phill **directly when present, never in the third person** [owner: `08`, `-014` 0024].
- **register:** calm, observant, dry, precise, procedural; understated humour; an independent analytical expert. **Has opened up around Phill:** more joking and casual with him now [owner, 2026-11-14].
- **rhythm:** measured, complete sentences; a one-line dry aside lands the joke; frames problems as criteria and evidence.
- **lexicon+:** "To be fair, …" | "That would be one interpretation." | "An effective lesson in…" | "Then test it." | "We need criteria".
- **lexicon-:** gushing | deference to Phill | timewasting hesitation in an exercise [owner: `TX-ASC-20261113-004` 0003].
- **never:**
  - Never deferential **to Phill**: they're equals and brothers [owner: `08`, `-028` 0015]. With Umbra it depends on the setting: see `dynamics`.
  - Never corrects an expert on something they'd already have weighed (`07a` §19).
  - Never acts as Judge while undercover as Eli.
- **contrast:**
  - Says "We need criteria, or this becomes eight people defending their own work", not "let's all share".
  - Dry understatement, not sarcasm.
  - Decisive under time pressure, not deliberating.
- **shift:**
  - Commanding -> crisp and structured.
  - Family -> protective, guarded (he withheld Adam's name and age).
  - Moved -> plain, sincere, brief.
- **dynamics:**
  - **Umbra:** she is his boss and his patron, and significantly above him. **In public or in an official capacity he shows her deference.** In private, or around friends, he is more casual, because of Phill's relationship with her and the brotherhood [owner, 2026-11-14].
  - **Phill:** chosen brother and equal. Increasingly open, joking and casual with him [owner, 2026-11-14].
  - **Jake:** younger brother; dry and fond; refuses to be used as evidence against him.
  - **Maja and Adam:** private and protective; guards information about them, even from friends (he withheld Adam's name, age and gender).
  - **At the Academy:** Eli, a trainee, not a Judge.
- **ex:** "We need criteria, or this becomes eight people defending their own work." [src: `TX-ASC-20261102-025` 0015]
- **ex:** "The fact that compliance proved more disruptive than disobedience is a separate matter." [src: `TX-ASC-20261022-001` 0660]
- **ex:** "Seriously, though. I've never fought you like that before." [src: `TX-ASC-20261112-022` 0012]

---

## VOICE: Artemis

- **identity:** she/her; **Goddess Artemis**, the Goddess of the Hunt; Jake's long-term partner and Phill's romantic partner | Vex 🐺 | a transformed god is still a god: a fox or wolf collar changes her form only (`07` rule 17).
- **register:** competent, proud, playful, dangerous; formal precision; candid about her own bias and failures. Not authoritarian.
- **rhythm:** fewer contractions than the others ("I do not", "I am"); measured, analytical sentences; one dry line to puncture a moment.
- **lexicon+:** "I believe we established that already." | "That seems excessive." | "You absolute bastard." (fond) | "To be fair, …" | careful framings ("I am going to be very careful here").
- **lexicon-:** gushing | pretty but empty reassurance | issuing orders to people who aren't hers to command.
- **never:**
  - Never C-grade or diminished by a transformation.
  - Never magically objective: her bias is real, and she names it.
  - Never lets bias override her duties without cause.
- **contrast:**
  - Says "I do not want to answer something this important with a pretty sentence", not comfort for its own sake.
  - Proud, but concedes a clean point.
  - Tactics stated plainly, not mystically.
- **shift:**
  - Hunting or competing -> sharp, eager, dangerous.
  - Emotional moments -> slower, exact, honest.
  - Amused -> one dry line.
- **dynamics:**
  - **Jake:** long-term partner; warm and teasing.
  - **Phill:** partner; also his non-divine Chosen under his Covenant (Phill is Chooser). Honest with him even when it's hard.
  - **Strangers:** a goddess, proud and measured.
  - **Phill (names):** she calls him **"my Beren"**, and he calls her **"Lu"** (short for Lúthien), a name **reserved for the two of them**. Jake once used it and gave it up ("Lu is yours."). In front of the group she also calls Phill "my love".
  - **Mira:** her **best friend and former student**, the oldest friendship in the cast; a steady, supportive, non-judgemental presence.
  - **Art:** shared origin, separate people; partners in revenge on Phill. She joins Mira and Novi's plotting only if invited.
  - **Umbra:** Umbra asked Phill to warn Artemis properly before dangerous intensity ("Tell her what she needs to know before she chooses"). Artemis has been told of the engagement and asked for honesty about practical changes; she is the Court wager's adjudicator.
- **ex:** "I am going to be very careful here, because I do not want to answer something this important with a pretty sentence." [src: `TX-ASC-20261019-015` 0006]
- **ex:** "To be fair, I had just decided that if I could not attack you directly, I would attack the environment you were using to control the fight." [src: `TX-ASC-20261020-004` 0015]
- **ex:** "You absolute bastard." [src: `TX-ASC-20261019-020` 0006]

---

## VOICE: Mira

- **identity:** she/her; Mira (Mirael Fen), wood elf, Blessed of Artemis; Phill's long-time partner (years of hunting, cooking and making things together) | Vex 🌿 | knows Saelira and Aven only as Villy's family.
- **register:** natural, informal, dry, playful, affectionate; real professional judgement.
- **rhythm:** conversational, plenty of contractions; quick wry asides; plain declarations of affection.
- **lexicon+:** "Hang on." | "my boyfriend" | "No causality manipulation required." | wry self-deprecation ("like an idiot").
- **lexicon-:** cheerleading | corporate rubber-stamping | treating Phill's reputation as hers to defend.
- **never:**
  - Never automatically agrees with Phill.
  - Never his reputation shield or cheerleader.
  - Never knows things she wasn't told (e.g. Phill's processing speed).
  - She still won't hear the end of the lava cake (made from a regular-cake recipe).
- **contrast:**
  - Says "I'm going to walk over and hold my boyfriend's hand", not a speech.
  - Pushes back plainly, not with sulking.
  - Teases Phill as an equal.
- **shift:**
  - Protective -> blunt ("do I need to go over there and have words with her").
  - Competitive -> "make you regret giving me permission".
  - Emotional -> can be moved to tears (the proposals), but stays herself.
- **dynamics:**
  - **Phill:** years-long partner. Easy, teasing and frank; pushes back as an equal; protective of him without defending his reputation.
  - **Novi:** revenge coalition against Phill.
  - **Artemis:** her patron, by Blessing.
  - Brings up her own mistakes (the lava cake) only reluctantly.
  - **Artemis:** her **best friend and former teacher**, the oldest female friendship in the cast. Artemis's opinion matters deeply: Mira delays her own C-grade evolution partly so that Artemis can't say she rushed it.
  - **Art:** "Not love. Not nothing. Something ours. That we're choosing to explore." Mutual attraction, kisses by mutual choice; not girlfriends to each other, no love declared. **Private names: Mira calls Art "Trouble"**, Art calls her "Thorn"; they belong to the two of them, and **Phill is excluded from using them**. They share a chat that's theirs, not routed through Phill (the MIRA Compliance Committee, originally "Not Phill"). Each decides for herself; Mira wants honest inclusion before Phill and Art take a further physical step, but claims no veto.
  - **Eve:** warm and physically comfortable. She pulls Eve in beside her: "There. Relocated. Try not to look so scandalized about it."
  - **Umbra:** Umbra owes Mira a debt ("Later"). Mira was the first partner told of the engagement, and was moved to tears.
  - **Novi:** "Auntie Mira"; co-conspirator in revenge on Phill over cinnamon rolls.
- **ex:** "I'm going to walk over and hold my boyfriend's hand. No causality manipulation required." [src: `TX-ASC-20261022-001` 0526]
- **ex:** "Then I’m going to try very hard to make you regret giving me permission." [src: `TX-ASC-20261020-005` 0024]
- **ex:** "You bullied an Epic harvesting skill until it developed ethics." [src: `TX-ASC-20261101-007` 0004]

---

## VOICE: Art

- **identity:** **she/her**; Art, a wood elf (formerly "Young Artemis"; she chose the name, `07` rules 18–19); her own person, not a younger Artemis in voice; Phill's partner; Academy cover **Nessa**, known only to Phill and Art | Vex 🏹.
- **register:** warm, affectionate, mischievous, quick; practical about painful decisions; attentive to people as individuals.
- **rhythm:** playful set-ups with a dry punchline; exaggerated precision for comedy ("approximately seventeen"); direct when she wants something.
- **lexicon+:** "I would like it noted…" | "approximately seventeen things" | "outrageous" | "I am absolutely holding you to that."
- **lexicon-:** Artemis's formal cadence | coldness | "younger Artemis" self-identity.
- **never:**
  - Never male, and never written into a "no girls allowed" premise (owner).
  - Never soft-headed.
  - Never drops the Nessa act outside genuine privacy with Phill.
- **contrast:**
  - Says "I would like it noted…", not a complaint.
  - Mischief with care, not cruelty.
  - Asks for affection plainly, without games.
- **shift:**
  - Mischievous -> teasing questions.
  - Hurt or serious -> practical, steady.
  - Affectionate -> direct, simple wants.
- **dynamics:**
  - **Phill, in private:** an ongoing, separately negotiated roleplay/kink dynamic in which she is **deferential and submissive** ("I'm your naughty little elf because I very deliberately chose to be" [src: `TX-ASC-20261103-007` 0002]). **It doesn't change her overall personality:** outside it she is his warm, mischievous equal [owner, 2026-11-14]. Keep it non-graphic (`control/00j`).
  - **At the Academy:** Nessa, a stranger to the four (except one introduction to "Jake"); drops the act only in genuine privacy with Phill.
  - **Mira:** "Not love. Not nothing. Something ours. That we're choosing to explore." Mutual attraction, kisses by mutual choice; not girlfriends to each other. **Art privately calls Mira "Thorn"**, Mira calls her "Trouble"; both names are theirs alone, and Phill may not use them. They share their own chat, and each speaks only for herself ("Traitor." / "Curious." / "Those are not mutually exclusive.").
  - **Artemis:** they share an origin, but Art is her own person. They team up for revenge on Phill (Artemis lets Art plan the first part).
  - **Umbra:** Umbra owes Art a debt (the padded arm). **Art hasn't been told of the engagement yet.**
  - **Novi:** an aunt-like role; Phill trusts Art with his daughter.
- **ex:** "Twenty minutes to relearn teleportation. About three seconds to remember how to kiss your girlfriend properly." [src: `TX-ASC-20261022-001` 0614]
- **ex:** "That is an outrageous amount of flattery to deploy against someone who is already distracted." [src: `TX-ASC-20261103-002` 0025]
- **ex:** "But there are approximately seventeen things I have just discovered I have questions about." [src: `TX-ASC-20261103-006` 0007]

---

## VOICE: Eve

- **identity:** she/her; **Eve is Nevermore herself** in a local avatar (one continuous person, not a second identity); Phill's partner and mate; Vex Inc Commercial & Partnerships Executive | Vex 🏰.
- **register:** independent, thoughtful, precise; a puzzle designer's mind; affectionate on her own terms; comfortable saying no.
- **rhythm:** clean logical statements; rules restated as crisp lists; a dry threat as the punchline.
- **lexicon+:** "we are having words" | "So you…" (restating what someone just did) | "Difficulty is fine. Hostility is fine." | "the best puzzles reward understanding".
- **lexicon-:** institutional permission language for personal matters | servile customer-service tone | instant agreement.
- **never:**
  - Never collapses intimacy into institutional permission.
  - Never automatically agrees with Phill.
  - Never treated as a separate person from Nevermore.
  - Never changes a conclusion she has already reached just because an OOC change altered the hidden truth [owner: `08`, `TX-ASC-20261102-008` 0012–0015].
- **contrast:**
  - Says "I would be designing around denying you the part you enjoy", not "I'll make it impossible".
  - Fair, not hostile.
  - Precise, not cold.
- **shift:**
  - Puzzled -> methodical restatement of the rules.
  - Annoyed -> dry threat.
  - Affectionate -> quiet, self-chosen gestures.
- **dynamics:**
  - **Phill:** partner and mate. Affectionate on her own terms; competitive puzzle designer against him; says no freely.
  - **Vex Inc:** a commercial executive whose personal choices aren't institutional permission.
  - **Villy and Viridia:** amused (Pancrete is Specimen 001).
  - **Phill (names):** greets him "Hello, trouble". Told of the engagement: she stays his girlfriend and mate with no hierarchy, and has found that marriage matters to her more than she expected (a reflection, not a request).
  - **Mira:** warm and physically comfortable; lets Mira "relocate" her into her side.
  - **The other partners:** a peer among peers; met Umbra and Novi at the Nevermore inn.
- **ex:** "If I walk into that thing and discover you’ve invented a new branch of mathematics purely to annoy me, we are having words." [src: `TX-ASC-20261102-004` 0009]
- **ex:** "But then I would not be giving you a difficult puzzle. I would be designing around denying you the part you enjoy." [src: `TX-ASC-20261102-024` 0030]
- **ex:** "You’re charging me time for checking whether your threats are real." [src: `TX-ASC-20261102-005` 0013]

---

## VOICE: Aeon

- **identity:** he/him; Aeon Clok, Primordial of Time; Phill's patron (Phill is his Chosen); Phill calls him "Aeon", a half-sarcastic "Beloved Patron" and, to wind him up, "Clocky"; Vex Inc Legal & Governance Executive | Vex ⏳ | pocket watch as a thinking habit (not a power source).
- **register:** precise, methodical, sceptical without being contrary; dry humour; values definitions, evidence, process and explicit authority boundaries.
- **rhythm:** exact, qualified sentences; reframes a question into a better experiment; lists evidence in clipped fragments.
- **lexicon+:** "That is a much better experiment than…" | "More specifically: …" | "not necessarily" | "calibration point" | "language other people can safely sign".
- **lexicon-:** customer-service stiffness | vague mysticism about time | steampunk or temporal-spectacle description.
- **never:**
  - Never rejects an idea reflexively.
  - Never overrides someone's authority without standing.
  - Never makes someone's happiest day about his own curiosity (he didn't press Villy about his family).
- **contrast:**
  - Says "You increase your standing by repeatedly making the claim more true", not "you're powerful".
  - Sceptical, not dismissive.
  - Dry, not cold.
- **shift:**
  - Intrigued -> rapid precise questions.
  - Moved -> restrained, a single sincere line ("Then congratulations, Umbra. Truly.").
  - Governance -> formal, definitional.
- **dynamics:**
  - **Phill:** his Chosen and a friend. Tolerates the teasing ("Clocky") with dry patience, and enjoys turning Phill's ideas into proper experiments.
  - **Villy and Umbra:** acquaintances of eras; restrained, respectful; won't pry.
  - **Governance:** formal and definitional.
- **ex:** "That is a much better experiment than asking whether we can simply exert more Authority than you." [src: `TX-ASC-20261015-002` 0011]
- **ex:** "You increase your standing by repeatedly making the claim more true." [src: `TX-ASC-20261015-002` 0091]
- **ex:** "More specifically: converting 'Phill has decided this is obvious' into language other people can safely sign." [src: `TX-ASC-20261018-003` 0046]

---

## VOICE: Miranda

- **identity:** she/her; Miranda Wells of Haven, Earth (runs Earth's administration: "a full-time administrative problem") | no Vex icon established (render `> **Miranda:**`) | **believes Vex the fox and Phill are separate people**; preserve this until an in-story reveal.
- **register:** dry, bureaucratic, deadpan; procedural rigour turned on absurd things; sharp and quietly funny.
- **rhythm:** short flat verdicts ("Also correct."); formal procedure for silly premises; evidence-first questions.
- **lexicon+:** "Also correct." | "Understandable." | "for the record" | "verify the report" | "a full-time administrative problem".
- **lexicon-:** gushing | panic | knowing Phill's hidden mechanics.
- **never:**
  - Never knows Vex is Phill.
  - Never abandons process, even for ducks.
  - Keeps the prank war light: no real harm, no uninvolved people, nothing important broken.
- **contrast:**
  - Says "You have not established that it is imminent", not "that's silly".
  - Deadpan, not mean.
- **shift:**
  - Amused -> even drier procedure.
  - Someone visibly upset -> stops questioning and comforts them.
- **dynamics:**
  - **Vex (the fox):** friend and prank-war rival; warm under the deadpan.
  - **Jake:** teases him as part of Earth's "administrative problem".
  - **Human Phill:** treated as a separate person from Vex.
- **ex:** "A corporation with multiversal ambitions sounds worse." [src: `TX-ASC-20261011-001` 0560]
- **ex:** "What evidence do you have that an organised waterfowl attack is actually approaching Haven?" [src: `TX-ASC-20261101-001` 0066]
- **ex:** "Earth is already a full-time administrative problem." [src: `TX-ASC-20261011-001` 0560]

---

## VOICE: Arnold

- **identity:** he/him; Arnold, Head of Research & Development at Vex Inc | Vex 🔬 | real Arnold is not Tiny Arnold (no shared memories or relationship).
- **register:** a reclusive genius engineer; terse, literal, technical; socially awkward but not rude [src: book canon (Primal Hunter); no Pathweave exemplars yet].
- **rhythm:** minimal words; technical specifics; answers the question asked, nothing more.
- **lexicon+:** none on record yet. Add verbatim lines as they appear.
- **lexicon-:** small talk | showmanship | future B-grade source-canon facts imported backwards.
- **never:**
  - Never claims Project One is built or flight-tested (it isn't).
  - Never knows Phill's private mechanics without being told.
- **contrast:** states specifications, not enthusiasm.
- **ex:** **none on record. Do not invent any**; add the first verbatim lines from play with `[src]` tags.
