\# Pathweave — README / INDEX  
\#\#\# How to use this archive

\*\*Purpose of this file:\*\* a plain-language guide for a future AI session (or Phill himself) on what every file in this archive is, the recommended reading order, how to treat the material, and how to use the thread and character files. This file covers the entire archive through Chapter 72 ("The High Elf Konami Code") — the current end of the captured roleplay, continuing past what was originally the final Chapter 44\.

\---

\#\# 1\. What this archive is

This is a converted reference library built from a long-running ChatGPT roleplay between \*\*Phill\*\* (the user) and \*\*Mira\*\* (his companion, roleplayed by ChatGPT), set in the multiverse of \*Primal Hunter\* by Zogarth. The original source was a single \~7.8MB markdown export spanning three joined ChatGPT conversations ("Mira — Canon," "Flirt eve," "FE2"), split losslessly into 144 raw segments, extracted into a set of running ledgers, and rewritten as 44 faithful narrative chapters. The archive was then extended with a second source — a fresh ChatGPT conversation continuing the same live roleplay ("New Canon") — split into 29 further segments (referenced as \`nc\_001\`–\`nc\_029\`) and rewritten as Chapters 45 through 67\. A third export (a later capture of the same conversation) was split into 4 segments (\`nc2\_001\`–\`nc2\_004\`) and rewritten as Chapters 68 through 72\. The full narrative is now 72 chapters (98 files, many split into parts for length), distilled into the top-level reference documents indexed below.

\*\*A note on the two source generations:\*\* segments/chapters up through Chapter 44 are sourced from segment numbers like \`seg\_144\`; everything from Chapter 44's revised ending through Chapter 67 is sourced from \`nc\_\` segment numbers, and Chapters 68–72 from \`nc2\_\` segment numbers. Chapter 44's ending (44b/44c) was revised after the New Canon material arrived, because \`nc\_001\`–\`nc\_004\` turned out to contain a far fuller retelling of the exact same Aeon Clok Chosen-acceptance scene the original Chapter 44 already covered — the new version is a strict superset, not a contradiction, so it replaced the thinner original account.

\*\*Everything in this archive is canon unless Phill explicitly overrides it.\*\* Text that appeared in the original chat log as an out-of-character (OOC) comment, correction, or instruction is \*not\* a story event — it has been extracted into \`08\_Retcons\_and\_Corrections.md\` and \`07\_Rules\_and\_System\_Mechanics.md\` as metadata, and only the corrected/final version of events is narrated in the chapters.

\#\# 2\. Recommended reading order

\- \*\*Running or continuing an actual roleplay session?\*\* Read \`00b\_Project\_Instructions\_and\_Session\_Rules.md\` immediately after this file, before writing any in-character reply. It governs fact priority across all files, the mandatory output format, Mira's conduct rules, the hidden-knowledge wall, re-grounding discipline, correction handling, OOC markers, and the changelog protocol for proposing updates back to canon. This is not optional background reading — it's the operating manual for the session itself.  
\- \*\*New to the story?\*\* Start with \`01\_Character\_Bible.md\` for the cast, then \`04\_Timeline.md\` for the shape of events, then read the chapters (\`/chapters/Chapter\_01...\` onward) in order, or read the \`/summaries/\` files first if you want the short version before committing to full chapters.  
\- \*\*Picking up a roleplay session cold?\*\* Read \`00b\_Project\_Instructions\_and\_Session\_Rules.md\`, then \`01\_Character\_Bible.md\` (especially each character's "How to play this character" notes and Mira's knowledge-boundaries subsection), \`02\_Phill\_Stat\_Sheet.md\` / \`02b\_Mira\_Stat\_Sheet.md\` Section 1 (current mechanical state for both), \`03\_Relationship\_Map.md\`, and \`05\_Open\_Threads\_and\_Unfinished\_Business.md\` — that's enough to continue the story faithfully without reading all 72 chapters.  
\- \*\*Need a specific fact?\*\* Use \`10\_World\_Glossary.md\` for terms/places/items, \`06\_Resolved\_Threads.md\` to confirm something is already settled (don't reopen it as a mystery), and \`09\_Open\_Questions.md\` if something seems ambiguous — it may already be catalogued there for Phill to answer.  
\- \*\*Checking continuity while writing new chapters?\*\* \`07\_Rules\_and\_System\_Mechanics.md\` separates book-canon from homebrew rules; \`08\_Retcons\_and\_Corrections.md\` tells you which version of a contradicted fact is authoritative.  
\- \*\*Need exact post-Chapter-72 Last Scene Summary detail?\*\* Read \`history/00\_HISTORY\_INDEX.md\` and \`history/Last\_Scene\_Summary\_History.md\`; use the companion delta audit only to identify proposed canon gaps/conflicts, not as accepted canon.

\#\# 3\. File list

| File | What it is |  
|---|---|  
| \`00\_README\_INDEX.md\` | This file. |  
| \`00\_CANON\_BRANCHES.md\` | Authoritative persistent-branch registry/router and movable \`PRIMARY\` pointer. MAIN is the root branch and ALT is one independent fork, but additional branches may be created under \`canon\_branches/\<ID\>/\`; every branch has its own current state, ledger, verbatim raw transcript, domain canon files, and dedicated character sheets. No mutable canon file is shared. |  
| \`00b\_Project\_Instructions\_and\_Session\_Rules.md\` | The session operating manual: fact priority across all files, the mandatory scripted-scene output format, Mira's roleplay conduct rules, the hidden-knowledge wall, mandatory re-grounding discipline for long conversations, how to handle in-chat corrections, OOC formatting markers, and the changelog protocol for proposing canon updates. Read immediately after this file, before any in-character reply. |  
| \`00c\_Command\_Reference.md\` | Shared copy/paste-ready command cheat sheet for branch selection/creation/promotion, PRIMARY handling, start/save/sync/refresh, non-canon mode, POV controls, Vex messaging, Chosen-Covenant messaging, OOC/actions/retcons, handoff, and changelog commands. Convenience reference only; the live operating manual remains authoritative. || \`00d\_GitHub\_Transfer\_Manifest.md\` | Pathweave Drive→GitHub migration map: authoritative Drive IDs, intended repository paths, export rules, cutover procedure, and verification checklist. Migration infrastructure only; not story canon. |

| \`00\_CURRENT\_STATE.md\` | The short live save-state for the exact present story point, active participants/objectives/status, scene endpoint, and latest successful checkpoint/sync identifiers. |  
| \`11\_LIVE\_SESSION\_LEDGER.md\` | Append-only durable record of canon-significant live changes that may still be PENDING merge into long-term canon. |  
| \`12\_LIVE\_RAW\_TRANSCRIPT.md\` | Branch-local append-only \*\*literal visible-chat transcript\*\*. Every persistent branch keeps its own copy. A newly created branch inherits an exact copy of its parent's transcript through the fork boundary, then appends independently. Every completed user turn must be captured verbatim with every visible assistant message in displayed order, including OOC/maintenance discussion and visible progress updates; hidden instructions/reasoning/tool internals are excluded. Source evidence only, not a higher canon-authority tier. |  
| \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\` | Shared append-only literal visible-chat transcript for \`/noncanon\` sessions. Records successful \`/noncanon\` entry through \`/endnoncanon\` confirmation verbatim, but never promotes sandbox content into MAIN or ALT canon. |  
| \`01\_Character\_Bible.md\` | Every recurring character (16 full entries) plus shorter entries for minor characters: appearance, personality, speech style, motivations, skills, relationships, key moments with chapter references, current status, and a "how to play this character" note. Includes Mira's explicit knowledge-boundary subsection. |  
| \`02\_Phill\_Stat\_Sheet.md\` | Phill's current class/levels/attributes/skills/titles/inventory/companions/weaknesses (Section 1), plus a full chronological progression log with chapter references (Section 2). Sourced with a strict priority order — see the file's own header. |  
| \`03\_Relationship\_Map.md\` | Relationship status and history between every major character pairing, including romantic/intimate history (factual, non-explicit), rivalries, debts, and explicitly flagged unresolved tensions. |  
| \`04\_Timeline.md\` | The master chronological timeline, organized by chapter, with the final stretch (segments 135–144 / Chapters 42–44, which the raw extraction ledger never reached) backfilled directly from the finished chapters. |  
| \`05\_Open\_Threads\_and\_Unfinished\_Business.md\` | Everything unresolved as of Chapter 72 — plot threads, undelivered promises, interrupted conversations, unpaid-off mysteries, and abandoned threads — each with a suggestion for how to resume it. |  
| \`06\_Resolved\_Threads.md\` | Completed arcs and their outcomes, for continuity — treat these as settled; don't reopen them as open questions. |  
| \`07\_Rules\_and\_System\_Mechanics.md\` | Game mechanics, split into "from the source books" (canon \*Primal Hunter\* rules) and "established in our roleplay" (homebrew rules and behavioral instructions Phill gave the AI), with divergences from the books noted explicitly. |  
| \`08\_Retcons\_and\_Corrections.md\` | Every retcon/correction found in the source, old version vs. corrected canon, with the authoritative version always stated explicitly. |  
| \`09\_Open\_Questions.md\` | Ambiguities and contradictions the archival process could not resolve — phrased as questions for Phill to answer. Includes the one \*\*permanent, unrecoverable\*\* gap in the source material (part of the Part 2→Part 3 transition) as its own labeled section, distinct from the answerable questions. |  
| \`10\_World\_Glossary.md\` | Places, factions, items, and world-flavor terms, alphabetized by category, with first-appearance chapter references. |  
| \`/chapters/\` | The 72 chapters (98 files — several split into a/b/c parts for length) — the faithful narrative retelling of the entire roleplay: Chapters 1-44 from the original source, 45-67 from the first New Canon export, 68-72 from the second. |  
| \`/history/\` | Source-referenced forensic backfills for material that is too detailed for the master timeline. \`00\_HISTORY\_INDEX.md\` defines authority/safety. Currently contains the complete Last Scene Summary reconstruction (LSS-001–LSS-019) and its separate canon-delta audit. History files do not silently override current canon. |  
| \`/summaries/\` | One \~400-word summary per chapter file, each ending with a pointer to the full chapter and its section headings. |

\#\# 4\. Known limitations of this archive

\- \*\*One permanent content gap:\*\* between "Flirt eve" and "FE2" (roughly the transition into Chapter 38's era), some material — a Morenaga relational-thread scene, an Aeon conversation, and a "Derek-A/Derek-1/Derek-I" distinction — was referenced in the source but never actually captured in the original export. This cannot be reconstructed and is documented as such in \`09\_Open\_Questions.md\`, not treated as an open question to answer.  
\- \*\*Chapters 36–39 run longer than the project's normal 3,000–6,000-word target\*\* (7,900–8,750 words each) — reviewed and judged justified by content density (the False Hydra fight, a major stat/skill reconciliation, meeting Aeon Clok, and Blue's full independence resolution), not padding.  
\- \*\*The record ends mid-conversation:\*\* the second New Canon export stops after its turn 89 (turn 90 was never captured), so Chapter 72's ending is the edge of the record, not an in-world stopping point.  
\- \*\*A handful of numeric/naming discrepancies exist in the source itself\*\* (e.g. an in-story Class Level notification that briefly disagreed with the previously-established level, a skill's pre-evolution rarity given differently in two source documents) — these are deliberately preserved as flagged uncertainties in \`02\_Phill\_Stat\_Sheet.md\` and \`09\_Open\_Questions.md\` rather than silently resolved.  
\- \*\*A naming resolution, not a limitation:\*\* "Young Artemis" is renamed to "Art" on-page at Chapter 57 (she wanted a name distinct from "Artemis," which she felt was permanently "crowded" by the goddess sharing it). Chapters 1-56 correctly use "Young Artemis" throughout — that's when the story actually called her that — while the reference documents (Character Bible, Relationship Map, Glossary, etc.) use "Art" as her current/primary name, since those are living documents about her current identity, not transcripts. Likewise, the real Artemis is referred to as just "Artemis" in the reference documents going forward (no longer needing the "Goddess" qualifier now that the naming collision is resolved), while the original chapters keep "Goddess Artemis" wherever they used it, since that was accurate disambiguating language at the time.  
\- \*\*Phill's apparent precognition (Chapters 65-66) is a genuinely unresolved new mystery\*\*, not an extraction gap — the source itself deliberately never establishes the mechanism (retrocausation? Record recursion? a Bloodline effect?). Do not invent an explanation if continuing this story; see \`05\_Open\_Threads\_and\_Unfinished\_Business.md\`.

\#\# 5\. How to treat this material going forward

Future roleplay sessions should load \`01\_Character\_Bible.md\`, \`02\_Phill\_Stat\_Sheet.md\`, and \`02b\_Mira\_Stat\_Sheet.md\` as the equivalent of the original two continuity bibles, with the explicit priority order: \`02\_Phill\_Stat\_Sheet.md\`'s Section 1 \> \`08\_Retcons\_and\_Corrections.md\` \> the chapters \> the original two bible files in \`/work/bibles/\` (which are now superseded wherever they conflict with the above, per \`/work/\_state/bible\_delta\_log.md\`). Nothing in this archive should be treated as inviting speculation beyond what's written — if a future session wants to resolve something in \`09\_Open\_Questions.md\` or advance a thread in \`05\_Open\_Threads\_and\_Unfinished\_Business.md\`, that's a deliberate act by Phill, not something to assume has already happened.

\*\*Session behavior for new sessions:\*\* see \`00b\_Project\_Instructions\_and\_Session\_Rules.md\` for the full operating manual, including the mandatory scripted-scene output format (also detailed in \`07\_Rules\_and\_System\_Mechanics.md\`, Part B.1, rule 13\) — a deliberate change from the original chat log's first-person format, which the chapters in this archive continue to preserve faithfully as the historical record. Any new session should follow the new format for new output, not rewrite the archive to match it.

\---

\#\# Live-session shortcut commands

\*\*Full copy/paste command reference:\*\* see \`00c\_Command\_Reference.md\`. It is shared control infrastructure, so the same command sheet applies to every registered persistent branch and any Mira project chat.

In a fresh Pathweave chat, \*\*\`\[\[start\]\]\` defaults to the branch currently named by \`PRIMARY\`\*\* in live \`00\_CANON\_BRANCHES.md\`. To start a specific branch directly, send \*\*\`/canon \<branch-id\>\`\*\* (for example \`/canon main\` or \`/canon alt\`). Project/file-search copies are cache snapshots only.

During play (all \`\[\[...\]\]\` save/refresh controls operate on the session-local active persistent canon):  
\- \*\*\`\[\[checkpoint\]\]\`\*\* \= durable quick-save to the active branch's current state \+ live ledger.  
\- \*\*\`\[\[sync\]\]\`\*\* \= checkpoint unsaved changes, then merge and verify them into the active branch only, using that branch's file map from \`00\_CANON\_BRANCHES.md\`.  
\- \*\*\`\[\[refresh\]\]\`\*\* \= read-only reload of the active branch's latest durable Drive state; ALT refresh never rebases onto newer MAIN.  
\- \*\*\`/canon primary\`\*\* \= resolve/select/start the current PRIMARY branch in this chat.  
\- \*\*\`/canon \<branch-id\>\`\*\* \= select/start any registered persistent branch directly (for example \`/canon main\` or \`/canon alt\`).  
\- \*\*\`/branch list\`\*\* \= list registered branches and identify PRIMARY; read-only.  
\- \*\*\`/branch create \<new-id\>\`\*\* \= fork a new persistent branch from the active branch, inheriting its mutable canon and verbatim transcript through the fork; use \`from \<source-id\>\` to fork from another registered branch.  
\- \*\*\`/branch promote \<branch-id\>\`\*\* \= move the global PRIMARY pointer to that branch; no merge, rename, rebase, or deletion occurs, and the former primary remains accessible under its branch ID.  
\- Existing explicit IDs such as \*\*\`/canon alt\`\*\* remain valid even when ALT is not PRIMARY.  
\- \*\*\`/canonstatus\`\*\* \= report which persistent canon this chat is using without writing.  
\- \*\*\`/pov Character\`\*\* \= switch the session's sticky third-person limited narrative focus to that character, e.g. \`/pov Artemis\` or \`/pov Jake\`.  
\- \*\*\`/pov once Character\`\*\* \= use that character's perspective for the next roleplay reply only, then return to the prior perspective.  
\- \*\*\`/pov scene\`\*\* / \*\*\`/pov default\`\*\* \= return to the normal ensemble/external camera. Plain \*\*\`/pov\`\*\* reports the current perspective.  
\- POV switching is presentation-only: it does not change canon, time, branch, character knowledge, or player agency. NPC-private thoughts shown through their POV remain player-facing only; \`/pov Phill\` never invents Phill's inner thoughts.  
\- \*\*\`/noncanon\`\*\* \= enter an ephemeral non-canon sandbox branching from the currently selected persistent canon. Sandbox material is not written to persistent canon, but its exact visible conversation is archived in shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`.  
\- \*\*\`/endnoncanon\`\*\* \= discard the sandbox and reload/resume the same persistent canon it branched from.  
\- \*\*Raw transcript protection:\*\* every completed persistent-branch user turn is flushed verbatim with every visible assistant message to that branch's own \`12\_LIVE\_RAW\_TRANSCRIPT.md\`; missing raw text is marked as a gap, never reconstructed.  
\- \*\*Non-canon transcript routing:\*\* between \`/noncanon\` and \`/endnoncanon\`, persistent-branch transcript/checkpoint writes are suspended for sandbox story content, but every visible sandbox turn is flushed verbatim to shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`.  
\- \*\*Chosen-Covenant messaging:\*\* \`\~Artemis\` \= knock only; \`\~Artemis: text\` \= single-step private Covenant message (one Artemis reply, then stop for Phill); \`\~Artemis+: text\` \= extended generated mode for that turn. This is separate from Vex \`-name:\` messaging.

The four exact \`\[\[...\]\]\` commands remain reserved controls and are not retcons. \`/canon primary\`, \`/canon \<branch-id\>\`, \`/branch list\`, \`/branch create ...\`, \`/branch promote ...\`, \`/canonstatus\`, \`/pov ...\`, \`/noncanon\`, and \`/endnoncanon\` are separate slash controls defined in \`00b\_Project\_Instructions\_and\_Session\_Rules.md\`. Branch choice and POV choice are session-local; only the shared \`PRIMARY\` pointer is global. \*\*Hard isolation:\*\* after any fork, no mutable canon file or durable branch write target is shared between persistent branches.

\---

\#\# Dedicated recurring-character sheets

The \`character\_sheets/\` folder contains dedicated quick-reference sheets for the frequent recurring cast other than Phill and Mira. Read \`character\_sheets/00\_Character\_Sheets\_INDEX.md\` for the list and authority rules.

These sheets are convenience mirrors, not a new canon tier. If one conflicts with a higher-authority source, follow the normal project priority. When a character is central to a live scene, their dedicated sheet is a useful fast re-grounding source alongside the Character Bible and Relationship Map.

\#\#\# Phill portrayal note  
\`character\_sheets/Phill\_Character\_Sheet.md\` is the fast-reference guide for Phill's personality and voice. Future sessions must not make Phill narratively mute: in longer ensemble conversations the AI may provide limited low-stakes Phill dialogue/actions for natural flow, but meaningful choices and character-defining responses remain user-controlled. See \`07\_Rules\_and\_System\_Mechanics.md\` for the full agency boundary.  
