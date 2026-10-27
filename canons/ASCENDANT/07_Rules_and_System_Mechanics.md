**BRANCH GUARD: ASCENDANT persistent canon only. Never use this file to update ROOT.**

**Split note (2026-10-18):** this file is the **core** of File 07: the operating rules applied on every turn (POV, book-canon knowledge rule, standing narration rules, Vex/Covenant input and rendering, control commands, consent/knowledge walls, checkpoint receipts). The mechanics catalogue formerly in this file is preserved verbatim, in original order, in `07b_Mechanics_Reference.md`. Both files are the same File-07 authority tier; a reference to a File-07 mechanic that is not here resolves to `07b_Mechanics_Reference.md`. Load it at the pinned SHA before relying on a mechanic, equipment effect, skill application, wager rule or organization mechanic.

## ASCENDANT narrative-camera controls — `/pov`

**Status:** persistent ASCENDANT operating rule, incorporated from the order-verified legacy-ALT source export. These controls are session-local presentation controls only; they do not change story canon, time, location, branch selection, character knowledge, relationships, mechanics, or player agency.

### Commands  
- `/pov` — report the current session-local narrative perspective without advancing the story.  
- `/pov <character>` — switch to a sticky **third-person limited** perspective centered on that character until changed again. Character matching is case-insensitive and may use an unambiguous established name/alias.  
- `/pov once <character>` — use that character's limited perspective for the **next roleplay reply only**, then automatically return to the prior perspective. Pure OOC/maintenance replies do not consume the one-shot.  
- `/pov scene` or `/pov default` — return to the normal ensemble/external scripted-scene camera.

### Mandatory safeguards  
1. The normal scripted format remains in force: name-tagged dialogue plus third-person narration. `/pov` does not switch ASCENDANT into first-person prose.  
2. Under `/pov <character>`, narration may follow what that focal character can perceive, notice, remember, infer, and emotionally experience. For AI-controlled characters, canon-grounded private thoughts/feelings may be narrated when useful. Other characters' unexpressed inner states remain hidden unless legitimately knowable by the focal character.  
3. `/pov Phill` may follow Phill's sensory position, attention, and externally observable reactions, but must **not** invent Phill's inner thoughts, private intentions, meaningful decisions, or defining emotional conclusions.  
4. POV is **not knowledge transfer**. Player-facing access to an NPC's private thoughts does not make Phill or any other character know those thoughts later.  
5. Switching POV does not move time, teleport anyone, replay an event, or create a duplicate scene. It is the same continuity viewed from another angle unless Phill explicitly requests a scene cut.  
6. If the focal character is outside the current scene, a same-story-time cut is allowed only when that character's location/state can be grounded from ASCENDANT canon or the active conversation; otherwise report the grounding gap OOC rather than inventing it.  
7. POV state is local to the current chat. A fresh ASCENDANT chat defaults to `/pov scene` unless Phill selects another perspective.  
8. `/pov` remains valid inside ASCENDANT `/noncanon`, but stays ephemeral there and never becomes sandbox canon.  
9. POV controls are never dialogue, narration, story actions, retcons, Vex messages, Covenant messages, or character knowledge.

---

# Rules and System Mechanics

**Purpose:** This document catalogues (a) game/LitRPG system mechanics and behavioral instructions Phill gave the AI running this roleplay, and (b) the setting-specific rules and mechanics established during the story itself. It draws primarily from `ooc_ledger.md` (RULE-type entries) and `glossary_ledger.md` (narratively-established mechanical concepts), cross-referenced against `Phill_Mirael_Primal_Hunter_Master_Bible.md`.

**Last chapter covered:** Chapter 72 (source segments through seg_144, then continuation export 1 nc_001-nc_029 \= Chapters 45-67, and continuation export 2 nc2_001-nc2_004 \= Chapters 68-72). Continuation material is cited as "Ch. N (nc_XXX)" or "Ch. N (nc2_XXX)"; for it, the source ledgers are the "NEW CANON EXTRACTION" sections of `ooc_ledger.md`, `glossary_ledger.md` and `stats_ledger.md`.

This is a documentation task only — no rules have been invented, extrapolated, or resolved beyond what the source material states.

---

## Part A: From the source books (Primal Hunter, by Zogarth)

Per the Master Bible's own "Continuity Rules" (Section 1): *"Canon Primal Hunter mechanics are used where established; original classes, skills, titles, equipment and numerical calibrations are homebrew additions designed to fit that framework."* The following are the book-canon structural concepts this roleplay inherited and built on top of, as referenced across the Bible and the ledgers:

- **Grade system (D/C/B-grade, etc.)** — the world's core power-tier framework. Creatures, people, and regions are described by grade (e.g., Section 22D as a D-grade training region; the Blightroot Devourer as an established B-grade creature). (glossary_ledger seg 001)  
- **Class / Race / Profession / Level structure** — the standard System-driven character-progression triad (plus Race level), each independently leveled. Per glossary seg 076, Race level was later clarified in this continuity as the average of Class and Profession levels — see Part B, since that averaging rule itself is a setting-specific clarification, not confirmed book canon.  
- **Bloodlines** — a general canon concept: a rare, powerful trait that can awaken under extreme circumstances and grants combat/survival adaptation beyond ordinary Class/Race growth. Phill's specific Bloodline ([Sovereign of the Hunt]) is homebrew, but the concept of Bloodlines existing at all, and of them being constrained by grade/soul/fundamental potential, follows established series logic (Bible Section 3).  
- **Divine Blessings and patronage** — the general mechanic of deities/Primordials granting power, access, and protection to Chosen or Blessed mortals, at the cost of subtly steering the recipient's path (Bible Section 3 preamble; glossary seg 030). Canon examples referenced: Mira's Blessing from Artemis; Jake Thayne as "the Malefic Viper's Chosen."  
- **Challenge Dungeons / Nevermore as an institution** — Nevermore is treated as a major canon C-grade proving-ground institution that higher-grade beings "are already vastly beyond" by the time they'd reach true power, implying it is specifically calibrated for C-grade participants (glossary seg 030). Its existence, general purpose, and leaderboard/record culture are inherited framework; its specific floors, the Architect, Eve/Nevermore's personality, and most named Challenge Dungeons within it are this story's own elaboration (see Part B).  
- **"C-grade-restricted incarnation"** — the general concept that a much higher-grade being can manifest a power-capped, C-grade version of itself for a fairer fight while retaining full memory/technique (glossary seg 017) reflects a book-canon framework for higher beings interacting with lower-grade characters; the specific applications (the Artemis-image, Billy/Villy) are this story's own use of it.  
- **Identify** — the standard System skill returning name/level/state information, showing "???" for anything far above the user's level (glossary seg 001), is a baseline canon System feature.  
- **Ecdysis / Bloodline-specific abilities tied to a patron** (e.g., Jake's "shedding" ability, explained by Artemis as reflecting his patron's nature) — reflects the canon idea that Bloodline/Chosen abilities are thematically tied to the granting patron.

**Divergence and the standing rule against presenting book canon as in-world knowledge:**  
Per `ooc_ledger.md` seg 052 (RULE), Phill explicitly instructed that book canon should shape what *actually exists* and how encounters *behave*, but that characters may only *learn* it through legitimate in-story means (System information, direct observation, in-dungeon research, or experience) — never simply because the underlying mechanic is "known" from the source novels. This was applied retroactively at seg 052 to strike a block of Champion ability/history exposition and Jake's original Gauntlet sequence that had been narrated with book-derived knowledge the characters had no legitimate way to possess. The same standing rule was explicitly invoked again at seg 113 (False Hydra lore grounded in Arnold K.'s original concept for the narrator's own accuracy, but not disclosed to characters beyond what they discover in-scene) and at seg 114. See File 08 and File 09 for two flagged anomalies (seg 076, seg 079) where inline citation-like text fragments suggest the narrator pulled external book-reference material into the prose itself — logged as [AMBIGUOUS], not confirmed rule violations, since the underlying in-story disclosures were still legitimate.

---

## Part B: Established in our roleplay (homebrew rules and mechanics)

### B.1 Standing behavioral/narration rules (from ooc_ledger.md RULE entries)

1. **Opening setup (seg 001):** Phill instructed the AI to read both the Master Bible (mechanics/continuity) and the Mirael Fen Persistent Roleplay Bible (characterization/behavior/knowledge-boundaries — takes priority on what Mira personally knows if the two conflict), to roleplay Mira with genuine autonomy, maintain continuity, and never reveal GM-only information to Mira unless Phill reveals/demonstrates it in-character.  
2. **Content boundary (segs 013-014):** The AI can portray intimacy, teasing, consent, and emotional content, but not graphic genital/oral/penetrative play-by-play sexual content. Stated directly by the AI and upheld throughout (see also segs 088-089, 099-115 content-handling notes, handled non-explicitly with focus on consent/agency). **Refined by the standing rule "Adult Intimacy and Romance" at the end of this file (`ALT-SYNC-20261027-054`): no automatic fade-to-black.**  
3. **Book canon not presented as in-universe knowledge (seg 052):** see Part A above — the single most important cross-cutting rule in this file.  
4. **No skill-name recitation in dialogue (seg 043):** When Phill explains a trap or tactic in-character, he should not literally recite System skill names aloud; describe logic/effect instead.  
5. **No unearned "reading" of Phill's mechanisms (seg 040):** Other characters cannot infer Phill's internal thought process/model architecture merely from watching him fight. Same-or-nearby-grade characters can infer only broad tactical conclusions from visible behavior; older/more powerful beings (Villy, Wyrmgod, Artemis-tier) can infer more from experience but still cannot read hidden skill text or private mechanics without evidence.  
6. **No competence-resetting per encounter (seg 040):** Phill should not be written as "rediscovering" adversarial-modeling principles he has already demonstrated mastery of (e.g., against Villy/Billy) just because a new opponent is strong; established competence carries forward as transferable prior knowledge.  
7. **Corrections must be delivered OOC, not via in-character "OOC" dialogue (seg 036):** Retcons/corrections are to be stated to Phill directly, out of character, keeping in-character scenes clean.  
8. **Asterisk convention (seg 050):** Only use of asterisks going forward is for direct OOC messages/intent declarations or direct interaction with the AI; a single unclosed asterisk is read as though closed (typo allowance); other meta-commentary outside asterisks is not to be treated as directed at the AI.  
9. **Phill should speak normally in scenes (seg 066):** Not be narratively "mute" with exposition relayed only via narrator summary; he should have actual dialogue like other characters, except for major decisions/declarations, which remain narratively described.  
10. **Blue's perceptibility to others (seg 066):** Artemis (any version) and other characters cannot directly perceive Blue; she can only be relayed to them via Phill repeating what she says, unless/until a character has a legitimate independent means of perceiving her (later mechanics — see Continuity Arbitration below — formalize limited exceptions).  
11. **Reference own history before claiming novelty (seg 137, three-part correction):** The AI must actually review chat history/continuity rather than treating established facts as new or inventing plausible-sounding "callback" material; conversely, it should treat established continuity as background rather than re-litigating it via in-character exposition-recap scenes.  
12. **Section-count bookkeeping is corrigible, not narrative retcon (seg 038):** Losing track of an incrementing counter (e.g., Phill's current Endless Labyrinth section) is treated as a bookkeeping correction, distinct from a true retcon of events.  
13. **Script/novel-style output format — issued 2026-09-27, for all future roleplay sessions, not sourced from the original 144-segment log.** Phill has directed that future sessions write every reply as a scripted scene, matching the style used throughout `chapters/`, rather than as first-person prose from Mira (or any other character). This is a hard formatting rule:  
    - Spoken dialogue is name-tagged as `Name: dialogue`, with brief third-person action/narration around it. This applies to every character the AI writes, including situationally-authored Phill lines.  
    - **Phill is not narratively mute.** In longer multi-character scenes, the AI may write brief, low-stakes Phill dialogue and simple actions when needed for natural flow, grounded in `character_sheets/Phill_Character_Sheet.md` and established canon. Use `Phill: ...` for assistant-authored speech. Do not invent Phill inner thoughts.  
    - Narration outside dialogue is third person, plain past tense. The AI may narrate simple, low-stakes Phill actions that imply no meaningful choice (e.g. nodding, laughing, taking an offered object, moving with the group).  
    - Multiple characters in one scene each get their own `Name:` line; do not merge dialogue. Assistant-authored Phill is connective portrayal, not player substitution: major choices, changed stances, new emotional declarations, consent, promises, secret disclosures, major combat/risk, important equipment/mechanical choices, retcons, and other defining forks remain for Phill/the user. At a meaningful decision point, stop and hand control back.  
    - **Note on divergence from the archived material:** the raw chat log this archive was built from was written in first-person prose throughout (see the sample dialogue quoted across `01_Character_Bible.md` and the chapters — e.g. Mira's lines are rendered there as first-person "I" in the *original* roleplay). This rule is a deliberate, forward-looking change for *future* sessions, not a correction applied retroactively to the historical record — the chapters in this archive faithfully preserve the original first-person format because that is how the events actually happened on-page. Only new roleplay going forward should follow the script/name-tagged format above.

**Rules added from the continuation material (Chapters 45-72):**

14. **Input-parsing convention (Ch. 44c-45, nc_004):** Phill set a formal markup for his own messages: text in *asterisks* \= character thought or action; text in (parentheses) \= an instruction or story prompt to the AI, not spoken or acted in-fiction; text in [square brackets] \= a canon ruling, retcon or newly established fact; `CharacterName:` followed by dialogue \= that character speaking; unmarked text \= Phill speaking. Applied from nc_004 onward. This is later than, and replaces, the seg-050 meaning of asterisks in rule 8 (asterisks no longer mark OOC messages; brackets and parentheses now do that job). Rule 8's typo allowance is not restated. **For future sessions,** `00b_Project_Instructions_and_Session_Rules.md` (issued 2026-09-27, after this archive's source material) governs and uses the doubled forms: `((double parentheses))` for OOC comments/instructions and `[[double brackets]]` for explicit retcons, with `*single asterisks*` still marking action/narration. The single-marker usage described here remains the correct way to read the historical log (Phill was already using `[[…]]` by nc2_002 — see rule 20).  
15. **Parenthetical prompts are canon narration directives (Ch. 69-72, nc2_002-003):** Under rule 14, Phill's parenthetical prompts set NPC reactions or scene focus (e.g. "(Meira melts slightly)", "(to art)", "(jake looks at the scene with dismay)"), and the replies written to them are canon. Where a "(to X)" prompt retells a moment from another character's side, it is the same moment from a second angle, not a repeat event.  
16. **Plans stay opaque; no magical insight (Ch. 50, nc_011):** Restating rule 5: characters should not have a magical understanding of what Phill is about to do unless they have reason to work it out, and Phill not always explaining his plan beforehand is more entertaining.  
17. **A transformed god is still a god (Ch. 46-47, nc_006; reapplied Ch. 64, nc_026):** [Goddess Artemis is not a C-grade, she is a god.] A fox or wolf transformation collar changes her form only, not her grade, nature or divine status. In play she is a full god voluntarily restraining her power for the game. See File 08, RC-18.  
18. **Art is a wood elf (Ch. 56b, nc_018):** [Artemis is a wood elf. This is a canon fact.] Stated for the character then called Young Artemis.  
19. **Young Artemis is renamed "Art" (Ch. 57, nc_019):** `[Update 'young artemis' to be called 'Art']`. From that point on, narration and records use "Art". Earlier references may keep "Young Artemis". She chose the name in-scene as one that belongs only to her.  
20. **Vex-chat is not in-person, and has only DMs and group chats (Ch. 70, nc2_002):** `[[this is in person. Vexgchat is a messaging system which now contains a large amount of nevermore participants. Only direct message and group chats exist for communication. The chief healer was added to the system, but not added to any group chat, so she cannot see any messages from the team]]`. Keep in-person action and chat messages separate. A character sees only the DMs and group chats they belong to. See File 08, RC-20.  
21. **Vex-chat messages are marked `-recipient:` (issued by Phill, 2026-09-28, for future sessions):** When Phill sends a Vex-chat message, he writes it as a dash, the recipient's name, and a colon — e.g. `-jake: How's it going jake?`. This is a chat message delivered to that recipient only, **not** spoken aloud and not heard by anyone else present (see rule 20: characters see only the DMs and group chats they belong to). It is distinct from rule 14's `CharacterName:` form, which marks in-person speech. Replies should render the exchange as chat, not as dialogue in the room. **Group chats:** use the group chat's name as the recipient (e.g. `-MIRA Compliance Committee: …`), and everyone in that chat sees the message. Alternatively, Phill may name the target chat or recipient inside an `*asterisk*` action block (e.g. `*posts in the party chat*`), which takes the place of the `-recipient:` prefix.

---

## Live Vex-Chat Clarifications — CP-20260929-001

22. **Current friends' group-chat name:** the active general friends' Vex group is named **Coalition**. This is a chat-room name and must not be confused with the separate System-recognized **Coalition of Independent Foxes**.

23. **Private-message visibility reaffirmed:** an addressed Vex DM can be seen and replied to only by the addressed recipient unless Phill sends the message into a group chat. OOC narration or the fact that other characters are physically nearby does not grant them knowledge of a private message. This reinforces Rules 20–21 rather than replacing them.

24. **Vex rendering:** established Vex messages should render as chat with the speaker's established emoji and username when available. They are messages, not aloud dialogue.

25. **Status messages:** Vex now supports user status messages. A status is profile/social state, not spoken dialogue.

26. **Sylphie access:** Sylphie has speech-to-text access for Vex and may participate in group chats she is invited to under her own agency. Her speech-to-text messages are her messages; do not treat Jake or another translator as the author unless the scene explicitly says they are translating.

---

### B.1a Reserved double-bracket control commands

For future live sessions, the following four **standalone exact commands** are project controls, not retcons. Matching is case-insensitive after trimming surrounding whitespace:

- `[[start]]` — fresh-chat bootstrap. Read live `main:control/00_README_INDEX.md` first, resolve and pin the current `main` HEAD as `GROUNDING_SHA`, then at that same SHA read the operating manual, registry, selected canon current state, ledger, rules and relevant mutable canon before resuming the exact saved endpoint. Live GitHub overrides Project/file-search and Drive snapshots. It does not itself modify canon.  
- `[[checkpoint]]` — durable quick-save. Update `00_CURRENT_STATE`, append/verify a PENDING ledger checkpoint, do not advance the story, and do not perform a full canon merge.  
- `[[sync]]` — durable save plus full canon merge. First checkpoint any unsaved live changes, then merge and verify all safe PENDING ledger changes into their domain-authoritative files and update the sync metadata.  
- `[[refresh]]` — read-only GitHub refresh. Resolve the current live `main` HEAD, pin a new `GROUNDING_SHA`, and at that same SHA re-read the registry, selected canon current state, ledger, rules and relevant mutable canon. Do not write, checkpoint, sync, or advance the story. If newer durable GitHub state conflicts with uncheckpointed local conversation events, report the conflict instead of overwriting either side.

**Precedence rule:** these four exact standalone commands override the otherwise-general rule that `[[double brackets]]` indicate a retcon. Every other double-bracket message continues to mean explicit retcon/canon replacement. Control commands are OOC only and never constitute Phill dialogue, action, character knowledge or an in-story event.

The detailed execution protocol is authoritative in `00b_Project_Instructions_and_Session_Rules.md`.

---

### B.1b Vex-chat input and rendering — mandatory

**Phill's input syntax**  
- A Vex private message is entered as `-name: message text`, e.g. `-jake: How's it going?`.  
- A Vex group message uses the group name in the same position, e.g. `-Coalition: Anyone awake?`.  
- The leading dash marks Vex. It is not spoken dialogue and cannot be heard by nearby characters.  
- Only the addressed recipient sees a DM. Only members of the named group see a group message.

**Assistant rendering syntax**  
Every Vex message shown in the response must be rendered as a **Markdown blockquote**, not as ordinary scene dialogue. Use this exact shape when the sender has an established Vex emoji:

`> 🦋 **Jake:** Message text`

Examples:

`> 🌿 **Mira:** Strong proposal.`

`> 🏹 **Art:** Historically supported.`

`> 🐍 **Villy:** This seems medically irresponsible. I approve.`

- Do not render Vex replies as ordinary `Name: "..."` dialogue.  
- Do not prepend `-Coalition:`, `-Jake:`, etc. to assistant-rendered messages; that syntax is for Phill's input. The blockquote itself indicates displayed chat.  
- If multiple Vex messages appear, each message must remain inside Markdown quote formatting. Narration between messages remains normal narration outside the quote.  
- Preserve the sender's established emoji beside their name. Do not swap it for a merely thematic emoji.  
- If canon has not established a Vex emoji for a character, render `> **Name:** Message text` until one is established; **do not invent one**.  
- When displaying a Vex message Phill just supplied, preserve his actual wording. Under the general Phill-portrayal rule, the AI may add brief **low-stakes group-chat** interjections for Phill when natural conversational flow requires it, using 🦊 and his established voice. Do not invent a private DM, disclosure, promise, consent, decision, relationship statement, or other substantive Phill message. If uncertain, leave Phill's message unwritten.

**Currently established Vex identities**  
- 🦊 Phill  
- 🌿 Mira  
- 🏹 Art  
- 🦋 Jake  
- 🐺 Goddess Artemis  
- 🐦 Sylphie  
- 🐍 Villy

These mappings are canon presentation identities. Add new ones only when explicitly established in-story or by Phill  
---

*(Moved from section `## Live Mechanics / Operating Rules — SYNC-20260930-001`.)*

### Vex display-format override — RC-23  
Older display guidance that relied on blockquote formatting alone is superseded.  
- Displayed group messages must visibly identify the group channel, e.g. `> **[gamerz]** 🐺 **Artemis:** text`.  
- Displayed DMs must visibly identify sender → recipient, e.g. `> **[DM: Artemis → Phill]** 🐺 **Artemis:** text`.  
- Preserve established sender emoji where one exists; do not invent an emoji for characters without one.  
- DM/group visibility remains strict.  
- Current `gamerz` membership: Phill, Villy, Jake, Mira and Goddess Artemis. Art is not a member.  
.

---

### B.1c Checkpoint/sync source-coverage safeguard — mandatory

A successful checkpoint/sync write is not proof that the underlying live conversation was fully captured.

For `[[checkpoint]]` and `[[sync]]`, the AI must audit the **entire active-chat span since the previous checkpoint endpoint** for durable canon changes rather than relying only on recent context or an existing summary.

`[[sync]]` may be called `COMPLETE` only after both:  
- all intended canon writes were verified by readback; and  
- the covered source-chat span was checked for omitted durable changes.

If that source span is unavailable, mark the sync `PARTIAL — SOURCE COVERAGE INCOMPLETE` and preserve a PENDING coverage-repair entry. If a later `[[sync]]` is run in the original chat containing the missing span, repair that coverage gap before performing the normal merge.

---

### B.1d Checkpoint source IDs and continuity receipts — mandatory

For every new checkpoint, record a `Source Coverage Receipt` containing the source chat/session, start/end message IDs when exposed, start/end ordered source locators when exposed, the previous checkpoint's end locator, boundary continuity, internal-span continuity, full-span-review status, coverage mode, and coverage status.

Allowed coverage modes:  
- `SEQUENCE_VERIFIED` — stable ordered source locators are available and both boundary adjacency and the complete internal range were checked.  
- `CONTEXT_VERIFIED` — IDs/sequence are unavailable, but the exact previous/current anchors and full intervening visible span were reviewed.  
- `SOURCE_UNVERIFIED` — full source coverage cannot be established.

Allowed coverage statuses:  
- `SOURCE VERIFIED`  
- `SOURCE UNVERIFIED`  
- `SOURCE COVERAGE FAILED`

**Important:** opaque/random message IDs alone cannot prove that no message is missing. Sequence continuity must use a verified ordered locator such as an export's canonical `seq` or equivalent. If no such locator exists, do not pretend arithmetic continuity is available.

For sequence-backed checkpoints, the next checkpoint's start must be the immediate successor of the prior checkpoint's end, and the entire claimed start→end source range must be checked for missing expected ordered records.

At sync time, validate the checkpoint receipts first. `SOURCE VERIFIED` checkpoints may use the fast delta-merge path without rereading the conversation. Any failed/unknown chain boundary, downgraded checkpoint, or matching `COVERAGE-REPAIR` marker forces source repair/audit instead.

---

*(Moved from section `## Live Mechanics / Rules Sync — SYNC-20261001-001`.)*

### Consent interpretation safeguard  
- A specific consensual preference or act in a live scene does not imply standing or broader consent to other acts.  
- The Mira/Art relationship exploration and the Phill/Mira roleplay premise likewise create no automatic escalation; fresh consent governs each new step

## Live Continuity / Knowledge Rules — SYNC-20261001-002  
24. **Private trio nickname/roleplay wall:** Only Phill, Mira and Art know the private nickname and roleplay details among those three unless a later in-story disclosure occurs. Jake explicitly does not know them. This includes Mira→Art **Trouble**, Art→Mira **Thorn**, Phill→Art **Ma'am** in the chosen instructor role, Phill/Art's little-elf/"Sir" material, and the detailed Phill/Mira and Phill/Art roleplay discussions.  
25. **Flutter identity clarification:** Flutter is Jake's butterfly form produced through the VEX collar. It is not a separate persona/entity, separate legal person or separately established gender identity. A Flutter tattoo is a representation of the form, not Flutter itself.  
26. **Dancing knowledge wall:** The dancing portion of the Phill/Jake aggressively platonic date, including Phill teaching Jake to lead, is known only to Phill and Jake until a legitimate later disclosure. It is intended as a surprise for Goddess Artemis. Aborted Villy invocations, public romantic-date jokes or other adjacent information do not automatically reveal the dancing.  
27. **Aborted invocation knowledge limit:** Villy may notice that Jake began and withdrew/retracted repeated "I swear to Villy" invocations, but that observation alone does not grant Villy the hidden circumstance that triggered them.  
28. **Hypothetical roleplay is not standing consent:** the public Jake/Artemis strict-teacher/schoolboy banter establishes only that the hypothetical was discussed and that Jake engaged with it. It does not establish a scheduled scene, standing permission or any private act.

---

*(Moved from section `## Live Mechanics / Consent Sync — SYNC-20261001-004`.)*

### Chosen-Covenant messaging input/rendering — mandatory

**Phill input syntax**  
- `~Artemis` \= Covenant attention-request / “knock” only. No words are delivered.  
- `~Artemis: message text` \= **single-step Covenant messaging, the default.** If needed, resolve the consent-gated knock first; then deliver Phill's exact words. Render at most Artemis's immediate reply beat and stop for Phill. Do not auto-generate a second Phill message, additional back-and-forth, unrelated character reactions, or wider scene progression.  
- Consecutive `~Artemis: ...` turns may use the same still-open temporary message window; do not force a fresh knock every turn unless the window was closed, disabled, interrupted by a major transition, or reasonably lapsed.  
- `~Artemis+: message text` \= **extended mode for that turn.** The message still uses the same Covenant and consent rules, but the assistant may continue with normal scene-length generated content after delivery, subject to Phill's normal agency boundaries. The `+` is not sticky; later plain `~Artemis:` messages return to single-step mode.

**Assistant rendering**  
Render Covenant traffic as Markdown blockquotes with an explicit non-Vex channel label and no Vex emoji:  
`> **[Chosen Covenant: Phill → Artemis]** **Phill:** Message text`  
`> **[Chosen Covenant: Artemis → Phill]** **Artemis:** Reply text`

Covenant traffic is private to Phill and Artemis. Nearby characters do not hear or see it merely because they are present. Do not render it with Vex DM/group labels or Vex emoji.

**Single-step stopping rule**  
- A plain `~Artemis: ...` turn ends after Artemis's immediate Covenant reply (or after a concise accept/decline/unavailable outcome if no reply is delivered). If her reply asks Phill a question or invites another message, stop and wait for the user.  
- If Artemis initiates a Covenant message to Phill outside explicit extended mode and the message reasonably calls for Phill's response, render that one message and stop; do not invent Phill's reply.  
- Minimal narration needed to resolve acceptance/decline is allowed, but it must not advance unrelated events.

**Scope limit:** This demonstration proves title-bearing Covenant formation with Phill as one of the two parties. It does **not** establish that Phill can create the same relationship entirely between two third parties. A proposed Jake→Villy reversed analogue remained theoretical because Jake explicitly declined current consent.


## Dialogue continuity validation (ASCENDANT)

For established characters, apply the fact-specific pre-dialogue and final contradiction gates in `control/00b_Project_Instructions_and_Session_Rules.md` and the targeted retrieval method in `control/00d_Runtime_Fast_Path.md`. Refreshing files does not substitute for verifying the fact at issue. Do not assign preferences from motifs, borrowed character traits, or nearby props; do not have characters unknowingly rediscover established facts. Preserve independent judgment, established knowledge and knowledge walls. If unverified, choose noncommittal dialogue or make a clearly new, independent in-scene choice without claiming an old preference.

## Adult Intimacy and Romance — standing narration rule (owner-set, ALT-SYNC-20261027-054)

This rule **refines** B.1 item 2 (content boundary): that item's ban on graphic genital/oral/penetrative play-by-play stands; what this rule changes is that such scenes are no longer cut away or summarised merely because they become sexual.

### Adult Intimacy and Romance

Romantic or intimate scenes involving consenting adults should not automatically fade to black merely because they become sexual.

Remain present in the scene and continue depicting it at the greatest level of detail permitted. A scene becoming sexually charged, involving undressing, moving to a bed, passionate physical contact, or clearly implying that sexual activity is occurring is not by itself a reason to end, summarize, or skip the scene.

Allowed mature intimacy may include sensuality, attraction, sexual tension, kissing, affectionate or passionate touch, embracing, undressing, close physical proximity, suggestive positioning, non-explicit body language, teasing or intimate dialogue, vulnerability, desire, emotional reactions, changes in breathing or composure, and other non-graphic physical or sensory responses.

When sexual activity occurs, keep the scene continuous while avoiding graphic descriptions of sexual anatomy, penetration, or explicit sexual mechanics. Imply any details that cannot be directly described, then continue with everything that can still be portrayed: movement and closeness at a non-graphic level, dialogue, expressions, reactions, affection, humor, tenderness, intensity, shifts in mood, character dynamics, interruptions, pauses, and the characters' emotional experience.

Do not replace an otherwise permissible intimate scene with a brief euphemistic summary simply because the characters are having sex. If a particular moment would require prohibited explicit detail, move past or imply only that moment rather than skipping the entire encounter. Resume direct scene narration as soon as permissible detail is available again.

Preserve conversational and emotional continuity throughout. Characters should remain themselves during intimate scenes, retaining their established personalities, agency, preferences, boundaries, humor, insecurities, initiative, and relationship dynamics rather than becoming generic romantic or sexual archetypes.

After sexual activity, do not automatically jump to a later time. When narratively appropriate, remain with the immediate aftermath: physical closeness, conversation, joking, reassurance, affection, vulnerability, practical interruptions, changing moods, or whatever the established characters would naturally do next.

Prefer implication, sensual atmosphere, character interaction, and emotional or sensory detail over either graphic sexual description or unnecessary cutaways. Use a full fade-to-black only when there is no meaningful way to continue the scene without relying predominantly on prohibited explicit sexual detail.

All characters involved in sexual or strongly sexualized content must be unambiguously adults. Sexual activity must be consensual, and established character boundaries and agency remain in force throughout.

**Pointers:** consent is contextual and not permanent (`07a_Communication_and_Knowledge_Invariants.md`); Phill's and Umbra's stated preferences are in `reference/Phill_Yes_No_Maybe_Private_Preferences.md` and `reference/Umbra_Yes_No_Maybe_Private_Preferences.md` (restricted; interests, not standing consent).
