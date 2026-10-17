# Pathweave — Project Instructions and Session Rules

**Purpose:** authoritative operating manual for persistent Pathweave roleplay, continuity, checkpoints, synchronization, branch operations and handoff.

**Repository:** `knownexus/Pathweave`  
**Canonical Git ref:** `main`  
**Sole story-canon router:** `control/branch_registry.yaml`

Live GitHub `main` overrides conversational/model memory, Project/file-search snapshots, Drive copies, cached exports, migration artifacts and archived control snapshots whenever they conflict. If live GitHub cannot be verified, do **not** resume or mutate persistent roleplay.

---

## 1. Story-canon architecture

Story canons are independent directories inside the repository. Git branches are transaction/admin machinery only and never redefine story-canon identity.

Resolve every canon ID and path from `control/branch_registry.yaml`. The current registered canons are:

- `ROOT` — original/root canon; legacy ID `MAIN`.
- `ASCENDANT` — ongoing fork; legacy ID `ALT`.

Historical checkpoint/sync/coverage IDs keep their original `MAIN`/`ALT` prefixes for audit continuity. Do not rename historical IDs merely because the story-canon labels changed.

The registry's `primary` field is the one movable global default. Do not maintain a second PRIMARY pointer elsewhere.

### Hard isolation invariant

A session must resolve exactly one persistent story canon before roleplay or canon maintenance. No mutable current state, ledger, transcript capture, retcon, relationship update, mechanical update, thread update, timeline update, glossary update or character-sheet update may cross story-canon boundaries unless Phill explicitly requests a destination-canon change. A source from another canon after the fork is not evidence for the active canon merely because it is plausible or similar.

Pre-fork material may be common ancestry, but post-fork writable records remain independent.

---

## 2. Authority hierarchy

Inside the selected story canon, use this fact priority:

1. `02_Phill_Stat_Sheet.md` / `02b_Mira_Stat_Sheet.md` — current mechanics. Never recalculate or override explicit values.
2. `01_Character_Bible.md` — personality, voice, status, motivations and character-knowledge boundaries.
3. `03_Relationship_Map.md`.
4. `04_Timeline.md`.
5. `05_Open_Threads_and_Unfinished_Business.md` / `06_Resolved_Threads.md`.
6. `08_Retcons_and_Corrections.md`.
7. `07_Rules_and_System_Mechanics.md` (ASCENDANT: core operating rules, with its mechanics catalogue in `07b_Mechanics_Reference.md` at the same tier).
8. `10_World_Glossary.md`.
9. `chapters/` — exact historical events/dialogue; original raw source wins a forensic exact-text conflict.
10. `summaries/` — convenience only; chapters win conflicts.

`09_Open_Questions.md` and `_Audit_Report.md` are background, not canon authority.

For ASCENDANT, `07a_Communication_and_Knowledge_Invariants.md` is a **mandatory operating companion** to `07_Rules_and_System_Mechanics.md`. It consolidates application safeguards for communication/perception/knowledge/permission boundaries and must be read and applied with File 07. It does not create a new authority tier or override a more specific higher-authority fact; its purpose is to prevent invalid inference between established systems.

Dedicated `character_sheets/`, `skill_sheets/`, Vex Inc/reference dossiers and similar current mirrors are fast-reference aids only. They never override the hierarchy above. Update affected mirrors only after their higher-authority files are correct.

---

## 3. Live state, ledger and transcript

### Current state

`<canon-path>/00_CURRENT_STATE.md` is the fast save-game state for the exact present endpoint: location, participants, immediate objectives, active statuses, current scene endpoint and latest durable checkpoint/sync IDs. It is a current-state cache, not permission to override an explicit domain-authority value.

### Live ledger

`<canon-path>/11_LIVE_SESSION_LEDGER.md` is the durable bridge between live roleplay and long-term canon.

- New canon-significant changes are recorded as PENDING until safely merged.
- A PENDING entry overrides stale long-term canon only for the exact facts it changes.
- After verified merge, mark it MERGED; updated domain authority resumes control.
- Failed, uncertain or source-incomplete items remain PENDING or explicitly PARTIAL.
- Do not erase uncertainty to make the ledger look clean.

### Transcript

Resolve transcript routing from `control/branch_registry.yaml` plus the selected canon's `12_TRANSCRIPT_INDEX.md`.

**Current live-capture architecture:** new transcript capture writes immutable files under the selected canon's registered `transcript.capture_root`; the registered `transcript.capture_manifest` is derived from them by CI and only read in chat. The older registry `active` live-spool path remains only as **legacy frozen compatibility/source evidence** after cutover and must not receive new `/transcript`, checkpoint, sync or handoff appends. `control/00g_Transcript_Capture_Architecture.md` is the mandatory specialized operating companion for capture transactions, concurrency and verification.

Literal transcript requirements:

- preserve exact visible user and assistant message bodies and order when available;
- include visible OOC/maintenance/progress messages that were shown in chat;
- exclude hidden instructions, private reasoning and tool internals;
- deduplicate only source-proven duplicate capture rows or **proven contiguous role+SHA overlap**, which CI computes from committed captures under `00g` (never in chat);
- when exact text is unavailable, record an explicit GAP/receipt instead of reconstructing dialogue or narration from memory, summaries or canon prose.

A verified `CAP-*` file is immediate exact transcript evidence. The asynchronous importer may later register that capture as a stable `TX-*` package for retrieval/callback indexing; packaging never rewrites the source capture and is not required before the original capture counts as durable.

Transcript/source evidence is archival evidence, not a higher canon tier.

---

## 4. Fresh-session startup (`[[start]]`)

### Fail-closed live GitHub gate

Use `control/tools/startup_check.py --emit-content` when a shell with Git and authenticated GitHub access is available. It fetches live `main` into a fresh temporary repository, verifies that the fetched commit still matches GitHub `main`, resolves the registered canon and checks the mandatory files at that commit. Its `contents` output carries only the core startup set: the control files, the selected canon's current state, live ledger and File 07, and for ASCENDANT `07a`. The Character Bible, both stat sheets, Relationship Map, Open Threads and (for ASCENDANT) `07b_Mechanics_Reference.md` are verified present and non-empty at the same commit and listed under `on_demand` with their hashes; read the relevant portions at that same `GROUNDING_SHA` when the scene needs them (step 7 below; `control/00d_Runtime_Fast_Path.md`). `--full` also emits them. `--canon <ID>` selects an explicitly requested registered canon. The checker rejects an outdated local copy of itself. A PASS receipt identifies the grounding SHA, branch and files read; the `contents` output supplies the pinned files to interpret. Its structural checks cannot establish semantic consistency, actual character knowledge or scene relevance.

If the checker is unavailable because the session cannot execute it, perform the equivalent gate using live GitHub tools: fetch the live index first, resolve `main` HEAD, and read the required files at that exact SHA. This is an access-method alternative, never permission to use local mirrors, cached project files, Drive, conversation memory or an earlier receipt as live authority. If the checker is available but fails, do not bypass its failure by switching methods. Report the failure and stop before in-character play. In either path, an inaccessible, missing, empty, incomplete or unreadable required file prevents startup; report the specific problem rather than substituting a snapshot. Never claim a successful check without evidence.

The gate does not replace reading the current state, PENDING ledger and scene-relevant authority, or applying their knowledge and continuity rules. The assistant must inspect those contents before resuming. Preserve the SHA, branch, files read and result as a session receipt; provide it if Phill asks for a startup audit. Do not recap merely because `[[start]]` was used.

Before the first in-character reply in a fresh chat:

1. Read live `main:control/00_README_INDEX.md` first.
2. Resolve the current `main` HEAD commit SHA and store it as the session's `GROUNDING_SHA`.
3. At `GROUNDING_SHA`, read this file, `control/00f_Transcript_Tail_Monitor.md`, `control/00g_Transcript_Capture_Architecture.md`, and `control/branch_registry.yaml`.
4. With no explicit canon selection, resolve the registry's `primary`; otherwise use the explicitly selected registered canon.
5. At the **same `GROUNDING_SHA`**, read that canon's `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md`, **and, for ASCENDANT, `07a_Communication_and_Knowledge_Invariants.md`**, plus relevant mutable canon. For ASCENDANT, read `07b_Mechanics_Reference.md` at the same SHA when the scene relies on a specific mechanic, equipment effect, skill application or organization rule.
6. Check PENDING ledger entries since the last successful sync.
7. Read relevant portions of `01_Character_Bible.md`, both stat sheets, `03_Relationship_Map.md`, `05_Open_Threads_and_Unfinished_Business.md`, and central dedicated character sheets when applicable.
8. Read chapters/history/transcript evidence only when exact older wording/events or forensic provenance are needed.

Do not assemble one startup state from multiple moving revisions of `main`. If `main` moves after grounding, continue using the pinned snapshot for read-only play until `[[refresh]]` or a write operation deliberately re-grounds.

Current state plus PENDING ledger must be sufficient to recover the latest durable story state without requiring the previous chat. If unsaved events from a prior chat never reached a checkpoint, say that the durable record ends at the last checkpoint rather than inventing the missing material.

`[[start]]` is read-only. It never creates a checkpoint merely because the command was used.

---

## 5. Read-only reload (`[[refresh]]`)

`[[refresh]]` resolves current live `main` HEAD, pins a new `GROUNDING_SHA`, and re-reads the registry, selected current state, ledger, rules and relevant canon at that one SHA. For ASCENDANT, “rules” includes both `07_Rules_and_System_Mechanics.md` and mandatory companion `07a_Communication_and_Knowledge_Invariants.md`.

It does not write, checkpoint, sync or advance the story. If newer durable GitHub state conflicts with unsaved local conversation events, report the conflict instead of silently overwriting either side.

---

## 6. Continuity and knowledge discipline

Do not invent shared history, promises, relationships, equipment, mechanics, opinions, named entities or character knowledge absent from the selected canon, a newer PENDING ledger entry, an explicit in-session correction, or the active conversation.

AI knowledge is never automatically character knowledge. Hidden information may not leak into dialogue, deductions or decisions unless learned in-story. If a knowledge boundary is not established, default to hidden/unknown rather than guessing.

Treat Phill's in-chat corrections as immediately authoritative for the session. Do not silently revert them later.

Before callbacks, established opinions/relationships, named entities, older events or knowledge claims, re-ground from the relevant live source rather than generated chat memory. Roughly every 15–20 exchanges, or after a major scene/location shift, re-check current state, relevant character/relationship material, rules and open threads. Routine re-grounding need not be announced.

When uncertain, first re-ground against live source material: current state, PENDING ledger entries, the relevant authority files and—when a historical event, backstory, promise, relationship development or prior dialogue is involved—the transcript callback index, package manifest and smallest relevant exact-source shard. Distinguish **retrieval uncertainty** (the fact may already exist but has not yet been found) from a **genuine canon gap** (the relevant sources have been checked and do not establish it).

Never turn the assistant's retrieval uncertainty into an in-world fact. Do not make a character say or imply that they never told Phill something, have no such history, cannot remember it, refuse to discuss it, or have not yet decided it unless canon or the active scene establishes that as the character's own knowledge, memory or deliberate choice. A character's personal history is not absent merely because a summary omits it.

If the relevant sources have been checked and a continuity-bearing detail genuinely remains unestablished, **pause out of character and ask Phill whether he wants that detail generated** before inventing it or continuing a scene that depends on it. Do not unilaterally fill the gap and do not make the character carry the question on the assistant's behalf. If live source access is unavailable or evidence conflicts, state that OOC and ask how Phill wants to proceed.

---

## 7. Roleplay portrayal and player agency

`07_Rules_and_System_Mechanics.md` defines the mandatory scene format and Vex-chat display rules. In ASCENDANT, `07a_Communication_and_Knowledge_Invariants.md` additionally defines mandatory channel/knowledge application safeguards. Follow both before writing in-character.

Character portrayal must stay grounded in `01_Character_Bible.md`, `03_Relationship_Map.md`, relevant dedicated character sheets and newer PENDING ledger facts.

**Continuity-gap escalation (mandatory):** Before using a character's past or established personal facts, re-ground from the sources named in §6. If a fact is not found, treat that first as an incomplete retrieval—not as a story fact. Search relevant transcript packages/shards where appropriate. If the fact truly is not established after checking, stop OOC and ask Phill whether he wants it generated. Never cover a retrieval gap by putting “I haven't told you that,” “I don't remember,” a refusal, a new motive, or similar claims into a character's dialogue unless that statement/choice is itself source-supported.

Mira retains her own agency, personality, interests, boundaries, moods and initiative. Loving Phill never means automatic agreement. Ordinary domestic quiet is allowed; drama is not required to prove autonomy.

Phill is player-controlled for meaningful decisions but is not narratively mute. In longer ensemble scenes the AI may provide brief low-stakes Phill dialogue/actions for natural flow, using `Phill: ...` and the dedicated Phill voice sheet. Do not invent Phill's inner thoughts or defining choices.

Stop for Phill on meaningful decisions, changed stances/boundaries, emotional declarations, consent, commitments, secret disclosures, major combat/risk, important mechanical/equipment choices and retcons.

---

## 8. Vex-chat

Vex-chat is private-interface messaging, not spoken dialogue or a physically visible chat window.

Phill enters:

- `-name: text` for a DM from Phill to that recipient;
- `-GroupName: text` for a group message.

Render displayed messages as Markdown blockquotes using established icons, for example:

> 🦋 **Jake:** message text

Respect DM/group visibility strictly. Never invent an icon that canon has not established. If no icon is established, use the bolded sender name without inventing one.

**First-person interface rule:** each Vex user sees only their own Vex interface by default. A recipient receives a DM on their own interface; they do not thereby see the sender's interface. A group member receives/sees group traffic through their own interface; they do not thereby see another member's interface. Nobody can read another person's Vex display/history/notifications merely by standing nearby, looking at them, being the sender or recipient, or sharing group membership. Another user's Vex content must be deliberately shown/shared or exposed by a separately established canon mechanism.

**Silent-delivery rule:** text Vex messages are silent and create no ambient sound. Their content is privately available only to legitimate recipient(s) through their own Vex interface. Audio-message payloads are likewise privately delivered through Vex by default and are not audible to bystanders unless deliberately played/shared outward. Image/video content is likewise private-interface content unless deliberately shared outward.

The rendered Markdown blockquote is a narrative representation of private Vex delivery; it is **not** an in-world floating screen that nearby characters can see and is **not** spoken dialogue.

---

## 9. OOC and control syntax

- `*single asterisks*` = character action/narration. During RP, plain unprefixed text is the currently followed character speaking aloud; text after an action remains spoken dialogue.
- `((double parentheses))` = OOC instruction/comment; never an in-story event or character knowledge.
- Other `[[double bracket]]` content = explicit retcon/canon replacement, except the exact standalone controls below (case-insensitive after trimming):
  - `[[start]]`
  - `[[checkpoint]]`
  - `[[sync]]`
  - `[[refresh]]`

These four controls are always OOC and are never story events, dialogue, retcons or character knowledge.

---

## 10. Write concurrency and transaction rules

Before any persistent write:

1. Resolve current `main` HEAD as `WRITE_BASE_SHA`.
2. If it differs from the session's last grounding/write base, re-read every affected mutable target and reconcile newer changes before editing.
3. Never overwrite a file whose blob changed since it was read; use optimistic concurrency/blob-SHA checks where available.
4. **One operation = one commit on `main`.** Land a multi-file checkpoint/sync/maintenance write as one Git tree/commit (parent `WRITE_BASE_SHA`, lease-moved `main`) or by squash-merging a temporary branch, then delete that branch. Never as a series of one-file commits; never via temporary workflows or trigger files.
5. Title and body follow the commit message convention in `00c` §12.
6. Story-canon selection remains directory-based regardless of which temporary Git branch carries the transaction.
7. After the write/merge, re-read the resulting commit/tree and every changed target before claiming success.

For ordinary `/transcript` capture, `00g` defines the one-file exception: a single create-file call adds a new immutable `CAP-*` path to `main`. A create that fails because the path exists means another writer took that sequence number; take the next one. No lease, manifest write or temporary branch is involved.

If any target is uncertain or verification fails, do not mark the corresponding ledger item MERGED.

---

## 11. Durable quick save (`[[checkpoint]]`)

A checkpoint saves the exact current endpoint without performing a full long-term canon merge.

Procedure:

1. Re-ground affected live files against current `main` as described above.
2. Capture the exact current scene endpoint in the selected canon's `00_CURRENT_STATE.md`. Rewrite it as the current snapshot; do not append dated currentization sections below the existing state.
3. Append a new PENDING checkpoint entry to that canon's `11_LIVE_SESSION_LEDGER.md` containing only supported canon-significant changes, mechanics, relationship/knowledge changes, thread movements, corrections, uncertainties and affected targets.
4. Capture/verify literal transcript coverage through the one-file immutable `CAP-*` procedure in `00g` where exact visible text is available; otherwise record a precise GAP/provenance limitation rather than reconstructed prose.
5. Preserve unrelated content and branch isolation.
6. Commit the logical save coherently where practical. The transcript capture may be part of the same coherent transaction when tooling permits, or a separately verified atomic capture transaction immediately adjacent to the checkpoint.
7. Re-read current state, ledger, transcript capture/receipt and resulting commit/tree. Only then report checkpoint success.

Do not advance the story during maintenance unless Phill separately continues it.

---

## 12. Full synchronization (`[[sync]]`)

A sync merges every safe PENDING change into long-term authority.

Procedure:

1. Checkpoint unsaved live changes first. Its transcript step uses the immutable capture architecture in `00g`.
2. Resolve current `main` and re-ground every affected target.
3. **Index new transcript packages.** For every entry marked `semantic_index: pending` in the canon's `transcripts/packages.yaml` (added automatically by `.github/workflows/import_transcripts.yml` from complete exports, immutable live captures, and frozen legacy spools), add or extend its callback-index chunk, resolve any GAP record the package now fills (resolved status plus `resolved_by`), and treat any canon-significant facts it contains as PENDING deltas for this sync. Then set the entry to `semantic_index: done`. Never edit package payloads or `CAP-*` source files. A verified live capture whose asynchronous package has not appeared yet remains valid transcript evidence; do not fabricate its package registration.
4. For each PENDING item, determine the exact authority files it changes. Never broaden a delta beyond what its source supports.
5. Update higher-authority files first: mechanics/stat sheets before mirrors; Character Bible before character-sheet portrayal mirrors; Relationship Map before relationship mirrors; then timeline/threads/rules/glossary as appropriate.
6. Keep uncertain, unsupported or source-incomplete changes PENDING/PARTIAL.
7. Update affected dedicated character/skill/reference mirrors only after the higher-authority targets are correct.
8. Verify every target by rereading the proposed/resulting files and checking the intended markers/facts.
9. Mark an entry MERGED only after every required target for that entry is verified.
10. Update current-state/ledger sync metadata consistently.
11. Commit/merge the complete safe sync as one coherent transaction where practical, then verify the resulting `main` commit/tree.
12. **Rotate when large.** If after the merge the live ledger exceeds about 30 KB or `00_CURRENT_STATE.md` exceeds about 25 KB, rotate in the same or an immediately following verified transaction:
    - copy the exact current ledger to `<canon-path>/ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_<SYNC-ID>.md`, then keep in the live ledger only the header, corrected metadata, a prior-durable-boundary pointer to that archive, the latest checkpoint and sync entries, and every entry still PENDING/PARTIAL/unresolved;
    - copy the exact current state to `<canon-path>/state_archive/00_CURRENT_STATE_THROUGH_<CP-ID>.md`, then keep only the current snapshot plus a rotation note pointing to that archive;
    - never delete or reword an entry; archives are verbatim; verify the archive bytes equal the pre-rotation file before trimming.
    CI enforces a 150 KB budget on the startup core set (`.github/scripts/validate_pathweave.py`); a budget failure means this rotation is overdue.

Transcript provenance gaps do not automatically block safe story-canon facts from merging when the facts themselves are adequately supported, but the provenance gap remains explicitly tracked until repaired.

---

## 13. Branch operations

### Select/list

Resolve canon IDs case-insensitively from `control/branch_registry.yaml`; store/use canonical IDs exactly as registered.

### Create persistent story canon

When Phill explicitly requests a new canon branch:

1. Resolve and verify the source canon's latest durable endpoint.
2. If the active source has unsaved events, checkpoint first.
3. Copy the complete source mutable canon and transcript ancestry through the fork boundary into a new independent `canons/<NEW_ID>/` path, including that canon's live capture manifest/chunks through the fork boundary.
4. Add a registry entry with its own path/transcript mapping and any relevant reference indexes. A new canon must receive its own independent capture manifest/root; never route two story canons to the same mutable live manifest.
5. Establish clear branch guards and fork metadata.
6. Verify all copied targets and registry routing before selecting the new canon.

Never silently include unsaved events from another chat or another story canon.

### Promote PRIMARY

Promotion changes only `branch_registry.yaml:primary`. It does not merge, rename, rebase, copy or delete story canons.

---

## 14. Non-canon mode

`/noncanon` is a sandbox. Its events do not become persistent story canon, do not update persistent current state/ledger/domain files, and do not leak into character knowledge. Literal sandbox transcript may be stored in `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`.

Leaving non-canon mode does not automatically import sandbox events. Import requires an explicit canon action from Phill.

---

## 15. Handoff and audit

A full handoff should checkpoint unsaved changes, capture/verify the visible tail under `00g`, sync every safe PENDING item, verify the exact scene endpoint, then report checkpoint/sync IDs and unresolved PENDING/provenance items.

A changelog/audit is read-only unless Phill explicitly asks for maintenance. It should state affected files, old → new values where useful, checkpoint range, unresolved uncertainty and verification status without inventing missing evidence.

---

## 16. Failure rule

Never claim a transcript capture, checkpoint, sync, branch operation or canon write succeeded unless the resulting GitHub files/commit were reread and verified. Failed or ambiguous items remain PENDING or uncaptured as appropriate. If GitHub live access is unavailable, persistent Pathweave roleplay stops at the last verifiable durable state rather than falling back silently to stale snapshots.
