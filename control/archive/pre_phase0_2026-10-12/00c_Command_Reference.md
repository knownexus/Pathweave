\# Pathweave — Command Reference

\*\*Purpose:\*\* shared, copy/paste-ready command cheat sheet for any Pathweave project chat.

\*\*Authority:\*\* convenience reference only. \`00b\_Project\_Instructions\_and\_Session\_Rules.md\`, \`00\_CANON\_BRANCHES.md\`, and \`07\_Rules\_and\_System\_Mechanics.md\` remain authoritative if wording ever conflicts.

\*\*Important:\*\* every registered persistent branch is a separate canon. \`PRIMARY\` is a movable global default pointer; the active branch and POV remain local to the current chat.

\---

\#\# 1\. Start / branch commands

\#\#\# Start or resume the default branch (current PRIMARY in a fresh chat)

\`\`\`  
\[\[start\]\]  
\`\`\`

Loads the live Drive state for the active branch and resumes from its exact durable endpoint. In a fresh chat with no prior branch selection, it first resolves the current \`PRIMARY\` pointer from live \`00\_CANON\_BRANCHES.md\`. It does not create a checkpoint or sync.

\#\#\# Start or switch to the current PRIMARY

\`\`\`  
/canon primary  
\`\`\`

Resolves the current \`PRIMARY\` pointer, selects that branch for this chat, and performs startup/grounding from its live Drive files.

\#\#\# Start or switch to any named branch

\`\`\`  
/canon alt  
\# or: /canon main  
\# or: /canon \<BRANCH\_ID\>  
\`\`\`

Selects that exact registered branch for this chat and performs startup/grounding from its own independent file map. You do not need to send \`\[\[start\]\]\` first.

\#\#\# Check which persistent branch this chat is using

\`\`\`  
/canonstatus  
\`\`\`

Reports the session-local active branch, whether it is PRIMARY, and its durable checkpoint/sync status. Read-only; it does not change canon.

\#\#\# List persistent branches  
\`\`\`  
/branch list  
\`\`\`  
Lists every registered branch and identifies the current PRIMARY. Read-only.

\#\#\# Create a new persistent branch from the active branch  
\`\`\`  
/branch create DARK  
\`\`\`  
Forks a new independent branch from the active branch's verified durable endpoint, copies the complete mutable canon and \*\*verbatim transcript ancestry\*\* through the fork, registers the new file map, verifies it, then selects the new branch.

\#\#\# Create from another named branch  
\`\`\`  
/branch create TEST from ALT  
\`\`\`  
Forks from the named source branch's latest verified durable Drive endpoint. It never silently borrows unsaved events from a different chat or branch.

\#\#\# Promote a branch to PRIMARY  
\`\`\`  
/branch promote ALT  
\`\`\`  
Moves the global \`PRIMARY\` pointer to that registered branch and selects it in the current chat after verification. This is a pointer move only: no merge, rename, rebase, copy, or deletion occurs, and the former primary remains accessible by its own branch ID.

\---

\#\# 2\. Save / maintenance commands

\#\#\# Quick durable save

\`\`\`  
\[\[checkpoint\]\]  
\`\`\`

Saves the exact current endpoint to the active branch current-state file and appends a PENDING checkpoint to that branch's live ledger. It does not perform a full long-term canon merge.

\#\#\# Full canon sync

\`\`\`  
\[\[sync\]\]  
\`\`\`

Checkpoints unsaved live changes if needed, merges every safe PENDING change into the active branch's long-term canon, updates affected character mirrors, and verifies each write before marking it merged. Uncertain items remain PENDING.

\#\#\# Reload newer Drive state without writing

\`\`\`  
\[\[refresh\]\]  
\`\`\`

Re-reads the active branch's live Drive state, ledger, rules, and relevant canon. Useful when another chat has checkpointed or synced newer material. Read-only; it does not advance the story.

\#\#\# Full handoff before leaving a long chat

\`\`\`  
handoff  
\`\`\`

Performs a checkpoint, syncs all safe pending changes, verifies the exact scene endpoint, and returns the checkpoint/sync IDs plus any unresolved pending items.

\#\#\# Produce a human-readable canon audit

\`\`\`  
changelog  
\`\`\`

Produces a change report showing affected canon files, old → new values where applicable, thread changes, checkpoint range, and uncertainties. It does not itself change canon.

Equivalent wording:

\`\`\`  
give me updates  
\`\`\`

\---

\#\# 3\. Non-canon sandbox

\#\#\# Enter temporary non-canon mode

\`\`\`  
/noncanon  
\`\`\`

Branches temporarily from the currently selected persistent canon. Sandbox events are not written to any persistent branch's current state, ledger, raw transcript, stat sheets, relationship files, timeline, or other canon file. The \*\*literal visible sandbox conversation is still archived\*\* in shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`; that archive is never canon authority.

\#\#\# End and discard the sandbox

\`\`\`  
/endnoncanon  
\`\`\`

Discards the sandbox continuity and returns to the durable endpoint of the same persistent branch it came from. The \`/endnoncanon\` exchange closes the dedicated non-canon transcript; subsequent turns resume in the persistent branch transcript.

\---

\#\#\# Transcript retention  
Every visible user message and every visible assistant message is preserved verbatim in exactly one transcript destination: persistent-branch chat → that branch's own \`12\_LIVE\_RAW\_TRANSCRIPT.md\`; active \`/noncanon\` → shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`. New branches inherit an exact copy of their parent's transcript through the fork, then append independently. This includes OOC/maintenance messages and visible assistant progress updates, not just roleplay. Hidden instructions, private reasoning, and tool internals are excluded.

\#\# 4\. Narrative POV controls

\#\#\# Report the current POV setting

\`\`\`  
/pov  
\`\`\`

Read-only presentation control; it does not advance the scene.

\#\#\# Use Jake as the sticky third-person-limited POV

\`\`\`  
/pov Jake  
\`\`\`

Replace \`Jake\` with another unambiguous established character name or alias when desired. The chosen POV remains active until changed.

Example:

\`\`\`  
/pov Artemis  
\`\`\`

\#\#\# Use a POV for one roleplay reply only

\`\`\`  
/pov once Jake  
\`\`\`

The next actual roleplay reply uses Jake's limited perspective, then automatically returns to the prior POV.

Example:

\`\`\`  
/pov once Mira  
\`\`\`

\#\#\# Return to normal ensemble/external camera

\`\`\`  
/pov scene  
\`\`\`

Equivalent:

\`\`\`  
/pov default  
\`\`\`

\*\*POV does not transfer knowledge.\*\* NPC private thoughts shown to the player remain private unless disclosed in-story. \`/pov Phill\` may follow Phill's senses/attention and observable reactions, but never invents his private thoughts, meaningful choices, or defining conclusions.

\#\#\# Plain text \= followed character speaking  
\`\`\`  
You have got to be kidding me.  
\`\`\`  
Plain, unprefixed roleplay text is spoken by the currently followed character. With \`/pov scene\`, \`/pov default\`, or \`/pov Phill\`, that is Phill. With \`/pov Jake\`, the line is Jake's; with \`/pov once Mira\`, the line is Mira's for that one roleplay turn. Explicit prefixes/controls (\`\*...\*\`, \`((...))\`, \`\[\[...\]\]\`, \`-Name:\`, \`\~Artemis:\` etc.) keep their own meanings and take precedence.  
\---

\#\# 5\. Vex messaging

\#\#\# Send Phill → Jake Vex DM

\`\`\`  
\-Jake: Message text here  
\`\`\`

This is a private Vex message, not spoken dialogue. Replace the message text as needed.

Example:

\`\`\`  
\-Jake: You free?  
\`\`\`

\#\#\# Send a Vex group message

\`\`\`  
\-gamerz: Message text here  
\`\`\`

This sends to the established \`gamerz\` group. Group visibility remains limited to group members.

Example:

\`\`\`  
\-gamerz: Anyone want food?  
\`\`\`

General form is \`-Name: message\` for a DM or \`-GroupName: message\` for a group chat.

\---

\#\# 6\. Chosen-Covenant messaging with Artemis

\#\#\# Knock / request Artemis's attention only

\`\`\`  
\~Artemis  
\`\`\`

No message content is sent; this is only the private Covenant attention request.

\#\#\# Send one private Covenant message and stop after Artemis's immediate reply

\`\`\`  
\~Artemis: Message text here  
\`\`\`

Single-step mode. Phill's exact deliberate words are delivered after the consent-gated channel opens; at most Artemis's immediate reply is rendered, then the scene stops for Phill.

Example:

\`\`\`  
\~Artemis: Are you busy?  
\`\`\`

\#\#\# Send a Covenant message with extended scene generation for that turn

\`\`\`  
\~Artemis+: Message text here  
\`\`\`

The same private Covenant rules apply, but normal longer roleplay generation may continue after the exchange for that turn only.

Example:

\`\`\`  
\~Artemis+: Come find me when you're free.  
\`\`\`

\---

\#\# 7\. OOC, actions, and retcons

\#\#\# OOC instruction/comment

\`\`\`  
((OOC instruction here))  
\`\`\`

Never becomes an in-story event or character knowledge.

Example:

\`\`\`  
((Keep this scene light and domestic.))  
\`\`\`

\#\#\# Phill action / narration

\`\`\`  
\*I walk over to Jake.\*  
\`\`\`

Single asterisks indicate Phill's in-character action/narration.

\#\#\# Explicit canon retcon / replacement

\`\`\`  
\[\[Replacement canon text here\]\]  
\`\`\`

Any double-bracket content other than the four exact reserved controls (\`\[\[start\]\]\`, \`\[\[checkpoint\]\]\`, \`\[\[sync\]\]\`, \`\[\[refresh\]\]\`) is an explicit canon retcon/replacement.

Example:

\`\`\`  
\[\[Jake did not hear that conversation.\]\]  
\`\`\`

\*\*Warning:\*\* the reserved controls must be sent exactly. For example, this is NOT a checkpoint command:

\`\`\`  
\[\[checkpoint this relationship change\]\]  
\`\`\`

Because it is not the exact reserved command, it is parsed as a retcon instead.

\---

\#\# 8\. Natural-language maintenance triggers

These are accepted convenience phrases, but the exact bracket controls above are preferred when you want zero ambiguity.

\#\#\# Checkpoint

\`\`\`  
checkpoint  
\`\`\`

or

\`\`\`  
save state  
\`\`\`

\#\#\# Full sync

\`\`\`  
sync canon  
\`\`\`

or

\`\`\`  
merge canon  
\`\`\`

\#\#\# Handoff

\`\`\`  
handoff  
\`\`\`

\#\#\# Changelog

\`\`\`  
changelog  
\`\`\`

or

\`\`\`  
give me updates  
\`\`\`

\---

\#\# 9\. Fast-start recipes

\#\#\# Fresh chat — resume current PRIMARY

\`\`\`  
\[\[start\]\]  
\`\`\`

\#\#\# Fresh chat — resume a named branch directly

\`\`\`  
/canon alt  
\# or: /canon main  
\# or: /canon \<BRANCH\_ID\>  
\`\`\`

\#\#\# Check active/PRIMARY status without changing anything

\`\`\`  
/canonstatus  
\`\`\`

\#\#\# Save now but keep playing

\`\`\`  
\[\[checkpoint\]\]  
\`\`\`

\#\#\# Fully merge everything before moving to another chat

\`\`\`  
\[\[sync\]\]  
\`\`\`

or, for a complete end-of-chat handoff:

\`\`\`  
handoff  
\`\`\`

\---

\#\# 10\. Scope / safety notes

\- Branch selection is session-local. A fresh chat defaults to the branch currently named by \`PRIMARY\`; use \`/canon \<BRANCH\_ID\>\` to select a specific registered branch.  
\- Persistent branches never automatically merge or inherit post-fork changes from each other.  
\- \`\[\[checkpoint\]\]\`, \`\[\[sync\]\]\`, and \`\[\[refresh\]\]\` operate only on the active persistent branch.  
\- \`/noncanon\` never writes sandbox material into any persistent branch's canon or transcript. Its exact visible conversation is retained only in shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`.  
\- POV controls affect presentation only, not canon or knowledge.  
\- Vex and Covenant messages are messaging channels, not spoken dialogue.  
\- If this cheat sheet ever conflicts with the live operating manual, the live operating manual wins.  
