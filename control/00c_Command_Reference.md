# Pathweave — Command Reference

**Purpose:** copy/paste-ready controls for Pathweave sessions. Convenience reference only; `control/00b_Project_Instructions_and_Session_Rules.md`, `control/00g_Transcript_Capture_Architecture.md`, `control/branch_registry.yaml`, the selected canon's `07_Rules_and_System_Mechanics.md`, and for ASCENDANT the mandatory companion `07a_Communication_and_Knowledge_Invariants.md` are authoritative.

**Backend:** live GitHub `knownexus/Pathweave` on `main`. Current story-canon IDs are `ROOT` (legacy `MAIN`) and `ASCENDANT` (legacy `ALT`). Resolve `primary` and paths from `control/branch_registry.yaml`.

## 1. Start / reload

### Resume the default PRIMARY canon

```text
[[start]]
```

Read-only bootstrap. Pins one `main` HEAD SHA, resolves `primary`, loads current state/ledger/rules/relevant canon at that same SHA, then resumes from the exact durable endpoint. Does not checkpoint or sync.

### Reload current live GitHub state

```text
[[refresh]]
```

Read-only. Re-pins current `main`, reloads selected-canon state/ledger/rules/relevant canon, and reports conflicts with unsaved local events instead of overwriting them.

## 2. Canon selection / branch operations

```text
/canon primary
/canon root
/canon ascendant
/canonstatus
/branch list
```

`MAIN` and `ALT` may appear in historical IDs and older records; current canonical story-canon names are `ROOT` and `ASCENDANT`.

Create/promote examples:

```text
/branch create DARK
/branch create TEST from ASCENDANT
/branch promote ASCENDANT
```

Creation forks from a verified durable endpoint into an independent `canons/<ID>/` path and registers it. Promotion moves only `branch_registry.yaml:primary`; it does not merge, rename, rebase, copy or delete story canons.

## 3. Durable save / maintenance

### Transcript-only quick capture

```text
/transcript
```

Lightweight archival command. Captures the currently available, not-yet-archived **exact visible user/assistant conversation tail** as a new immutable `CAP-*` file under the selected canon's registered `transcript.capture_root`, and advances only the small registered `transcript.capture_manifest` boundary. It preserves source order and the transcript rules in `00b`/`00g`; deduplication is limited to provable contiguous role+SHA overlap against the manifest's bounded recent-message suffix.

`/transcript` is deliberately **not** a checkpoint or sync: it does not update `00_CURRENT_STATE.md`, append or merge the live canon ledger, alter stats/relationships/timeline/glossary/character sheets, or advance the story. If exact visible text is unavailable, it records/retains a GAP/receipt rather than reconstructing it.

For speed, independent routing reads, hashing, Git-blob creation and post-commit verification may run in parallel. The repository state transition remains one serial atomic commit/ref move using an expected-head lease. A moved `main` requires rereading the new manifest and recomputing overlap; never blind-retry an old manifest. The capture and manifest must be reread/verified before reporting success. See `control/00g_Transcript_Capture_Architecture.md`.

The legacy `transcript.active` spool remains a frozen compatibility source after the immutable-capture cutover and is never the destination for new `/transcript` writes.

Because double-bracket controls other than the four reserved controls are retcons, this command intentionally uses slash syntax rather than `[[transcript]]`.

### Complete transcript import (no command needed)

Upload the chat export to `canons/<CANON>/transcripts/inbox/`. The import workflow packages it on `main` automatically, and the next `[[sync]]` indexes it and promotes its facts. The same workflow asynchronously packages new immutable `CAP-*` live captures as stable `TX-*` retrieval packages without rewriting the source capture. `/transcript` remains useful mid-chat as a safety net, but only an export can recover turns ChatGPT has already compacted if those turns were never captured.

### Quick save

```text
[[checkpoint]]
```

Updates selected-canon current state, appends a PENDING ledger entry, records/guards transcript coverage using the immutable live-capture path, verifies the writes and does **not** perform a full long-term canon merge.

### Full canon synchronization

```text
[[sync]]
```

Checkpoints unsaved live changes first, merges every safe PENDING delta into its authority files, updates mirrors after higher-authority sources, verifies targets, marks only verified items MERGED, and preserves uncertain/failed items as PENDING/PARTIAL.

### Full handoff

```text
handoff
```

Performs the durable checkpoint/sync/verification procedure before leaving a long chat and reports checkpoint/sync IDs plus unresolved PENDING/provenance items.

### Read-only audit

```text
changelog
give me updates
```

Produces a human-readable canon change report. Read-only unless Phill explicitly requests maintenance.

## 4. Non-canon sandbox

### Enter

```text
/noncanon
```

Temporarily branches presentation/continuity from the selected persistent canon. Sandbox events do not update persistent current state, ledger, stat sheets, relationships, timeline or other canon. Visible sandbox chat may still be archived in `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`.

### End and discard

```text
/endnoncanon
```

Returns to the durable endpoint of the same persistent canon. Sandbox content is not imported automatically.

## 5. Narrative POV controls

### Report current POV

```text
/pov
```

Read-only presentation control.

### Sticky character-limited POV

```text
/pov Jake
/pov Artemis
```

Replace the name with another unambiguous established character/alias. The chosen POV remains active until changed.

### One-reply POV

```text
/pov once Jake
/pov once Mira
```

The next actual roleplay reply uses that limited perspective, then returns to the previous POV.

### Return to ensemble/external camera

```text
/pov scene
/pov default
```

POV affects presentation only. It never transfers private knowledge. `/pov Phill` may follow Phill's senses/attention and observable reactions, but never invents his private thoughts, meaningful choices or defining conclusions.

Plain unprefixed roleplay text is spoken by the currently followed character. Explicit action/OOC/retcon/messaging prefixes keep their own meanings and take precedence.

## 6. Vex-chat messaging

### DM

```text
-Jake: You free?
```

General form: `-Name: message`. This is a private Phill → recipient Vex message, not spoken dialogue.

### Group

```text
-gamerz: Anyone want food?
```

General form: `-GroupName: message`. Group visibility remains limited to established group members.

Displayed Vex messages use the sender's canon-established icon when one exists. Do not invent icons. DM/group visibility is strict.

**Private-interface rule:** every Vex user sees only their **own** Vex interface by default. Receiving a DM lets the recipient read that message on their own interface; it does not expose the sender's interface. Being in a group lets each member see group traffic on their own interface; it does not let members see each other's interfaces, histories, notifications or composing state. Physical proximity, looking over someone's shoulder, being the sender/recipient, or sharing group membership does not expose another user's Vex display. Another person's Vex content must be deliberately shown/shared or exposed by a separately established canon mechanic.

**Silent-delivery rule:** Vex text messages are silent. They are not spoken and make no ambient sound; only legitimate recipient(s) receive the content through their own interface. Vex audio is likewise private to recipient(s) by default, not room audio, unless deliberately played/shared outward. Images/video likewise remain private interface content unless deliberately shared outward.

**Rendering rule:** the Markdown blockquote used in roleplay is a narrative representation of what the relevant Vex user receives/sees. It is not an in-world floating screen visible to other characters and is not spoken dialogue.

**Knowledge boundary:** Vex membership is not group membership; physical proximity does not expose messages; media payloads remain inside the addressed chat unless deliberately shared outward; infrastructure/admin status does not itself make private-message contents character knowledge.

## 7. Chosen-Covenant messaging with Artemis

These controls use the established Phill↔Artemis Covenant rules in canon. They do not expand the channel beyond what the authority files establish.

### Attention knock only

```text
~Artemis
```

Requests Artemis's attention through the consent-gated Covenant channel without sending message content.

### Single-step private message

```text
~Artemis: Are you busy?
```

Phill's deliberate words are delivered after the consent-gated channel opens; at most Artemis's immediate reply is rendered, then the scene stops for Phill.

### Extended-scene message for that turn

```text
~Artemis+: Come find me when you're free.
```

Same private Covenant rules, but normal longer roleplay generation may continue after the exchange for that turn only.

Covenant messaging is messaging, not spoken dialogue, passive thought-reading, emotional sharing or automatic location access. The underlying Chooser/Chosen relationship is not ownership, hierarchy, blanket consent, automatic permission, partner-derived rights, ability transfer, Divine-Realm access or a permanent telepathic feed. A knock carries only the request for attention; deliberate words carry only those words.

## 7a. Cross-system communication / knowledge invariant

For ASCENDANT, `canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md` is a mandatory companion to the main mechanics file.

The governing shorthand is:

```text
relationship != communication != perception != knowledge != permission != authority != location access
```

Do not convert one into another without a canon-established mechanism that actually performs that transfer. This applies across Vex, Covenant traffic, divine/Chosen bonds, private-auditory bells, relational pathing, Directional Authority, protected-space access, Nevermore permissions, sensory routing, Blue's perceptibility, historical-message replay, POV/narration, System/GM knowledge, confidential disclosures and consent-scoped relationship mechanics.

## 8. OOC / actions / retcons

### Character action / narration

```text
*I walk over to Jake.*
```

Single asterisks indicate character action/narration. During RP, plain text after an action remains spoken dialogue by the currently followed character unless another explicit prefix/control changes that.

### OOC instruction/comment

```text
((Keep this scene light and domestic.))
```

Never becomes an in-story event or character knowledge.

### Explicit canon retcon / replacement

```text
[[Jake did not hear that conversation.]]
```

Any double-bracket content other than the four exact reserved controls below is an explicit canon replacement/retcon:

```text
[[start]]
[[checkpoint]]
[[sync]]
[[refresh]]
```

The reserved controls must stand alone (case-insensitive after trimming). For example, `[[checkpoint this relationship change]]` is **not** the checkpoint command; it is parsed as a retcon/replacement instruction.

## 9. Natural-language maintenance conveniences

Exact bracket controls are preferred when zero ambiguity matters, but ordinary requests such as these can be understood in context:

```text
checkpoint
save state
sync canon
merge canon
save transcript
archive transcript tail
handoff
changelog
give me updates
```

`save transcript` and `archive transcript tail` are natural-language equivalents of `/transcript`; they perform transcript-only immutable capture and do not checkpoint or sync canon.

## 10. Fast-start recipes

Fresh chat, current PRIMARY:

```text
[[start]]
```

Fresh chat, named canon:

```text
/canon ascendant
# or
/canon root
```

Check active/default status without changing canon:

```text
/canonstatus
```

Archive the visible conversation tail without touching canon state:

```text
/transcript
```

Save and keep playing:

```text
[[checkpoint]]
```

Fully merge safe pending canon before moving chats:

```text
[[sync]]
```

or use:

```text
handoff
```

## 11. Safety reminders

- Never route from `00_CANON_BRANCHES.md`; it is a deprecated compatibility note.
- Never let Drive/Project snapshots override live GitHub.
- Never mix ROOT and ASCENDANT mutable state.
- `/transcript` writes only literal transcript evidence to a new immutable capture plus the small live manifest; it does not update story state or ledger.
- Legacy `transcript.active` spool files are frozen compatibility evidence after cutover; never append new captures to them.
- `[[checkpoint]]`, `[[sync]]`, and `[[refresh]]` operate only on the active persistent canon.
- `/noncanon` never promotes sandbox events automatically.
- POV changes presentation only, not canon or knowledge.
- Vex and Covenant messages are messaging channels, not spoken dialogue.
- Vex interfaces are first-person/private; never expose another user's interface without deliberate sharing or a specific established mechanic.
- Relationships/connections do not silently grant communication, perception, knowledge, permission, authority or location access.
- Never reconstruct missing transcript text.
- Never claim a write succeeded without rereading/verifying the resulting GitHub state.
