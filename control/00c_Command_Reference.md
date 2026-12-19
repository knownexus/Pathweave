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

### Pick up rule/tooling changes only

```text
/reload
```

Light, read-only version of `[[refresh]]` for when only the operating rules or tooling changed (for example after merging a pull request to `control/`). It lists the paths changed between the chat's `GROUNDING_SHA` and current `main` (one compare request), ignoring commits this chat made itself. If the selected canon changed outside its `transcripts/` folder and `12_TRANSCRIPT_INDEX.md` (state, ledger, authority files, mirrors), it stops and asks for a full `[[refresh]]`. Otherwise it re-reads only the changed `control/` files (plus any other changed file the chat already used) and moves the pin. It never changes the selected canon, does not re-read story state and gives no recap.

`[[checkpoint]]` and `[[sync]]` also re-read changed `control/` files automatically before writing. `/transcript` stays lean and does not, so use `/reload` after merging a rule change. A chat grounded before `/reload` existed does not know it yet: use `[[refresh]]` once.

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

Lightweight archival command. Writes the currently available, not-yet-archived **exact visible user/assistant conversation tail** as one new immutable `CAP-*` file under the selected canon's registered `transcript.capture_root`, with a single create-file call. It preserves source order and the transcript rules in `00b`/`00g`. The text is typed once: no hashing, counting, staging or manifest write happens in chat. CI derives hashes, removes only proven contiguous role+SHA overlap, rebuilds the small `transcript.capture_manifest`, and packages the capture.

`/transcript` is deliberately **not** a checkpoint or sync: it does not update `00_CURRENT_STATE.md`, append or merge the live canon ledger, alter stats/relationships/timeline/glossary/character sheets, or advance the story. If exact visible text is unavailable, it records/retains a GAP/receipt rather than reconstructing it.

Fast path: verify the coverage-start boundary (this chat's last verified capture, or the manifest's role plus `last_message` markers), create the file, reread it, then report its coverage status in one line. A manifest text match is not enough when it is ambiguous or unavailable: **still save all exact recoverable visible turns** starting at the earliest retained message, report `PARTIAL` or `UNKNOWN` coverage and the required GAP/receipt, and do not call that a complete tail capture. Creating an existing path fails; that is the lock, so take the next sequence number. The new capture must be reread before reporting its result. See `control/00g_Transcript_Capture_Architecture.md`.

The legacy `transcript.active` spool remains a frozen compatibility source after the immutable-capture cutover and is never the destination for new `/transcript` writes.

Because double-bracket controls other than the four reserved controls are retcons, this command intentionally uses slash syntax rather than `[[transcript]]`.

### Complete transcript import (no command needed)

Upload the chat export to `canons/<CANON>/transcripts/inbox/`. The import workflow packages it on `main` automatically, and the next `[[sync]]` indexes it and promotes its facts. The same workflow asynchronously packages new immutable `CAP-*` live captures as stable `TX-*` retrieval packages without rewriting the source capture. `/transcript` remains useful mid-chat as a safety net, but only an export can recover turns ChatGPT has already compacted if those turns were never captured.

### Quick save

```text
[[checkpoint]]
```

Captures the visible tail first (its own commit), then updates selected-canon current state and appends a PENDING ledger entry (plus any GAP record) in **one** commit (`<CANON> checkpoint CPnnn: <scene>`), verifies the writes and does **not** perform a full long-term canon merge.

### Index transcript packages

```text
/index-transcripts
```

Maintenance only (may run in a separate chat): semantically indexes the oldest `semantic_index: pending` transcript packages, about 40 KB of transcript per run, and records any newly found canon-significant facts as PENDING ledger entries for a later `[[sync]]`. Every run commits what it finished. See `control/00h_Transcript_Semantic_Indexing_and_Resumable_Sync.md`.

### Full canon synchronization

```text
[[sync]]
```

Captures the visible tail first (its own commit). Then, in **one** commit (`<CANON> sync SYNCnnn: [CPnnn] <summary>`): the checkpoint for any unsaved live changes, indexing of pending transcript packages, every safe PENDING delta merged into its authority files, mirrors after their higher-authority sources, and sync metadata (a complete sync also names its SYNC ID at the top of both stat sheets). Marks only verified items MERGED and keeps uncertain/failed items PENDING/PARTIAL. Never rotate the ledger by hand: when the startup set passes 135 KB, the `rotate_ledger.yml` bot commits the rotation about five minutes after the last push (`control/tools/rotate_ledger.py`; 00b §12). The import bot adds its own packaging commit a few minutes later.

**Scene registry and time (before the sync commit).** When a sync or checkpoint changes the active scene (the `**Current checkpoint:**` line, Saved endpoint, Location, `**Present:**` or Exact endpoint), the scene registry must change with it, or the Pathweave plugin refuses to load the scene (CP091 reached `main` this way):

1. In `canons/<CANON>/registry/bodies.yaml`, move the focus body (`location`, `last_message`, `with`). A place not yet registered goes into `locations.yaml` first, as `status: inferred`, using the story's own name.
2. Run `python3 control/tools/scene_registry.py --write`, then `--check` (0 errors), and `python3 control/tools/mst_date.py --check`. The state's `**Time:**` line needs `93rd era, Year N, Day N, HH:MM MST`; ask Phill for the clock time rather than writing "lunchtime".
3. Put the regenerated `registry.json`, `LOCATION_LOOKUP.md` and Scene IDs block in the same commit.

Where Python cannot run (a chat without a shell), save the scene change with the plugin's `prepare_checkpoint` / `save_checkpoint` first (they keep the registry in step and refuse a missing clock time), then sync without touching the active-scene lines.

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

### Replay a past scene exactly

```text
/replay Phill vs. Jake, Chapter 8
/replay Phill's second fight with Umbra, from the domain trap
/replay FIGHT-ASC-0012
/replay FIGHT-ASC-0176 with Jake commentating
/replay EXP-ASC-0069
```

Plays back a past event beat by beat from the exact transcript (`00i`), not from summaries. A fight can be named by its ID from the repo-root `reference/FIGHT_INDEX.md` (browse the one-line-per-fight `reference/FIGHT_LIST.md`); an experiment, ability test, demonstration, simulation, assessment or proposed experiment by its `EXP-*` ID from `reference/EXPERIMENT_INDEX.md` (browse `reference/EXPERIMENT_LIST.md`). With `with <character> commentating`, that character leads the breakdown; everyone else watching can still react, ask questions and add input (`00i` §5). No command is needed in-story: watching a recording, a play-by-play or a fight review applies the same rule automatically. Pause, rewind and slow motion re-show the same beats; anything the source does not describe is "not visible on the recording".

## 7b. Multiple bodies of Phill (ASCENDANT)

### Show the roster

```text
[[bodies]]
```

Prints the Body roster from `00_CURRENT_STATE.md` (labels, threads, places, time rates, modes, last messages) and the thread total against the comfortable count (at least 120 octillion since 5 Dec 2026; 491,520 before), with the pending digests. Read-only; no story advancement.

### Speak and act as a body

```text
Phill – Umbra: That sounds lovely. *I take her hand*
Phill – training hall: Again, Jake.
```

General form: `Phill – <person or place>: …`. Several bodies may act in one message. Not Vex (`-Name:` remains Vex).

### Direct the bodies

```text
((focus Phill – Art))
((automate Phill – builders))
((pause Phill – Mira))
((continue Phill – Aeon for a while without me))
```

Rules (labels, threads, buffered digests across time rates, focus, knowledge, checkpoints): `canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md` §27.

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

Picked up a merged rule/tooling change mid-chat:

```text
/reload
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

- One checkpoint/sync/maintenance operation lands on `main` as **one** commit titled per §12 (after its own capture commit); never a run of one-file commits or temporary workflows.

- Never route from `00_CANON_BRANCHES.md`; it is a deprecated compatibility note.
- Never let Drive/Project snapshots override live GitHub.
- Never mix ROOT and ASCENDANT mutable state.
- `/transcript` writes only literal transcript evidence to one new immutable capture file; it does not update story state, ledger or the CI-owned live manifest.
- Legacy `transcript.active` spool files are frozen compatibility evidence after cutover; never append new captures to them.
- `[[checkpoint]]`, `[[sync]]`, and `[[refresh]]` operate only on the active persistent canon.
- `/noncanon` never promotes sandbox events automatically.
- POV changes presentation only, not canon or knowledge.
- Vex and Covenant messages are messaging channels, not spoken dialogue.
- Vex interfaces are first-person/private; never expose another user's interface without deliberate sharing or a specific established mechanic.
- Relationships/connections do not silently grant communication, perception, knowledge, permission, authority or location access.
- Never reconstruct missing transcript text.
- Never claim a write succeeded without rereading/verifying the resulting GitHub state.

## 12. Commit message convention

Every commit on `main` is one logical operation. Title (≤ 72 characters):

```text
<SCOPE> <type> [ID]: <what happened, in story or maintenance terms>
```

- `SCOPE`: `ASCENDANT`, `ROOT` or `repo` (shared control/tooling, or more than one canon).
- `type`: `checkpoint`, `sync`, `transcript`, `canon` (retcon or fact edit), `reference`, `rules` (control docs), `tooling` (scripts/CI), `migration`.
- `ID`: optional short operation ID such as `CP024` or `SYNC022`.

Body: an `IDs:` line with every checkpoint/sync/TX/CAP/GAP ID the operation created or changed (omit when none), then `Changes:` with one `A`/`M`/`D` line per file.

```text
ASCENDANT checkpoint CP024: B-grade breakthrough and sushi lunch

IDs: ALT-CP-20261019-024

Changes:
  M canons/ASCENDANT/00_CURRENT_STATE.md
  M canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md
```

The visible-tail capture is not in this commit: it lands just before as its own `ASCENDANT transcript: capture CAP <NNNNNN> <scene>` commit.

`/transcript` uses `<CANON> transcript: capture CAP <NNNNNN> <scene, few words>`; the import bot then commits `<CANON> transcript: package CAP <NNNNNN>[-<NNNNNN>]` once per burst. History before 2026-10-19 was squashed into this format; original commit IDs quoted in older receipts resolve through tag `archive/pre-squash-20261019` and `history/PRE_SQUASH_COMMIT_MAP.md`.
