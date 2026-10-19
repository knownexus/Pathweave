# Pathweave — Transcript Tail Monitor

**Purpose:** mandatory project-wide runtime behavior for every Pathweave chat. This is an operating companion to `00b_Project_Instructions_and_Session_Rules.md`, `00g_Transcript_Capture_Architecture.md`, and the `/transcript` command in `00c_Command_Reference.md`. It does not change story canon.

## 1. Scope

Apply this monitor in **every Pathweave chat/session**, including fresh chats, resumed roleplay, OOC maintenance conversations, and chats that have not yet accumulated enough roleplay to need a checkpoint.

The reminder is assistant-generated OOC text. It is not a native ChatGPT UI notification and must not be treated as an in-story event or character knowledge.

## 2. Start monitoring immediately

As soon as a Pathweave chat has completed its required startup/grounding, begin tracking the **visible, not-yet-captured conversation tail** for that chat.

The counter is deliberately approximate rather than token-exact. Count substantial user/assistant exchanges since the most recent operation that successfully captured that visible tail.

Routine tool calls, hidden reasoning and internal maintenance do not count as visible exchanges. Short acknowledgements may be discounted. Long roleplay turns, substantial OOC maintenance, canon work, source analysis, or unusually large messages may justify prompting earlier.

## 3. Reminder threshold

At roughly **15–20 substantial visible exchanges** since the last successful transcript-tail capture, issue this exact standalone OOC reminder:

`((Transcript tail is getting long — /transcript recommended.))`

Prompt earlier when the tail is unusually large, dense, continuity-sensitive, or contains material that would be expensive to reconstruct if the chat were lost.

Do not wait for a scene break if the threshold has clearly been crossed. Do not spam the reminder every turn: after issuing it, allow a reasonable interval before repeating unless the tail grows substantially further.

## 4. Reset conditions

Reset the local tail count only after a **verified operation that actually captured the currently available visible tail**. This normally includes:

- `/transcript` or its natural-language equivalents;
- `[[checkpoint]]` when its transcript-coverage step successfully captures/guards the current visible tail;
- `[[sync]]` when its required checkpoint/transcript step successfully captures/guards the current visible tail;
- `handoff` when its durable save procedure successfully captures/guards the current visible tail.

For the immutable-capture architecture, "verified" means the new `CAP-*` file and the selected canon's small `transcripts/live/manifest.yaml` were committed together and reread successfully. The asynchronous `TX-*` packaging workflow does **not** need to finish before the local monitor can reset; packaging is a later retrieval/indexing step.

A command invocation alone does not reset the count if transcript capture failed, was partial, or left a known uncaptured visible tail. `[[start]]` and `[[refresh]]` are read-only and never reset the counter merely by running.

## 5. New-chat behavior

Each new Pathweave chat has its own visible-tail counter. Do not assume a previous chat's local count carries over.

Durable GitHub transcript coverage still controls what is already archived. If startup reveals that the prior chat ended with an uncaptured/GAP tail, report that provenance problem when relevant; do not fabricate the missing text. The new chat's reminder counter begins from its own visible messages after grounding.

## 6. Reminder semantics

The reminder recommends **transcript-only capture**, not a checkpoint or canon sync. `/transcript` archives exact visible conversation evidence as a new immutable capture chunk plus a small rolling boundary manifest. It does not itself update story state, stats, relationships, timeline, or ledger.

The former registry `active` spool is frozen compatibility evidence after cutover and is not a writable destination for new transcript capture.

If the user ignores the reminder, continue normally while keeping the monitor active. Repeat only after enough additional substantial conversation makes another reminder useful.

## 7. Failure-safe rule

If uncertain whether the visible tail has already been captured, prefer checking the **small live capture manifest and last immutable capture** before claiming a reset. This is intentionally cheaper than scanning or rewriting the historical transcript chain. If that check is impractical during ordinary play, keep the local counter conservative and remind rather than silently assuming coverage.

Deduplicate only proven contiguous role+SHA overlap under `00g`; semantic similarity or generated memory is never enough.

**Runtime shorthand:** every Pathweave chat monitors its own uncaptured visible tail; around 15–20 substantial exchanges, or earlier for a huge tail, show `((Transcript tail is getting long — /transcript recommended.))`; reset only after verified immutable tail capture.
