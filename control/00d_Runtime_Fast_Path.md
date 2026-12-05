# Pathweave — Runtime Fast Path

**Purpose:** reduce GitHub retrieval latency and continuity drift without weakening canon authority. This is an execution aid under `00b_Project_Instructions_and_Session_Rules.md`; if anything here conflicts with `00b`, `00b` wins.

## 1. One-SHA read transaction

For startup, refresh, callback grounding, and canon maintenance, resolve `main` once and pin that commit as the read transaction SHA. Read all mutable routing/state material from that exact SHA. Do not repeatedly resolve `main` between reads.

A normal ASCENDANT startup therefore uses one pinned SHA for:

1. `control/branch_registry.yaml`
2. `canons/ASCENDANT/00_CURRENT_STATE.md`
3. `canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md`
4. `canons/ASCENDANT/07_Rules_and_System_Mechanics.md`
5. `canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md`
6. the `canons/ASCENDANT/character_sheets/00_VOICE_BLOCKS.md` block of everyone on the `**Present:**` line (`07a` §26; `control/tools/startup_check.py` lists them under `voices` and emits them with `--emit-content`)
7. only the relevant authority/mirror files needed by the opening scene, including `canons/ASCENDANT/07b_Mechanics_Reference.md` when a specific mechanic matters

`control/00_README_INDEX.md` remains the entrypoint, but once its routing rules are known it does not need to be repeatedly reopened during the same pinned transaction.

## 2. Targeted retrieval instead of archive scanning

Do not scan large transcript files, chapter archives, or whole character/reference directories when a stable index can route directly to the needed evidence.

### First-class callback route

For callbacks, old interactions, established opinions, promises, jokes, recurring objects/nicknames, relationship moments, older named events, or knowledge claims, use this route before broad searching:

1. current authority/PENDING ledger for present truth;
2. `reference/00_REVERSE_PROVENANCE_MAP.md` when the query is phrased as a canon topic/fact;
3. `reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md` for semantic/event routing; for a fight, first the repo-root `reference/FIGHT_INDEX.md`, whose entry gives the exact start/end locators (`00i`);
4. `reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md` when the callback involves privacy, identity, consent, relationship status, hidden mechanics, protected access, or restricted disclosure;
5. stable `TX-*` package ID in `transcripts/packages.yaml`;
6. that package's `manifest.yaml`;
7. the smallest listed shard or adjacent shard set containing the callback;
8. legacy archive paths only when the package/index cannot answer the provenance question.

Do **not** search a giant transcript first when the reverse/callback maps already identify the package and shard.

For current characters, use the relevant dedicated sheet as a fast locator, then check higher-authority files only for facts that matter to the reply. A mirror never overrides authority.

## 3. Read only what the scene can use

Fresh-session startup still obeys `00b`, but “relevant canon” is intentionally targeted. Do not eagerly load unrelated characters, historical chapters, corporate dossiers, old transcript packages, or resolved threads merely because they exist.

Expand retrieval when the scene introduces a callback, named entity, mechanical claim, relationship fact, hidden-knowledge question, or other continuity-sensitive detail.

This keeps startup small while preserving aggressive re-grounding exactly where it matters.

## 4. Immutable transcript packages are cache-safe

A transcript package marked `status: immutable` may be treated as content-addressed evidence for the life of the pinned commit. Use its manifest shard map and recorded blob/SHA-256 metadata instead of reopening every shard to rediscover boundaries.

Do not trust a filename alone. Stable identity is the package ID plus manifest entry. If package metadata and repository bytes disagree, stop and report the integrity conflict rather than silently using either version.

## 5. Callback/provenance indexes are routers, never evidence authority

The callback index and reverse provenance map exist to make retrieval fast. They may answer **where to look**, but never replace the cited transcript or current canon for a continuity-sensitive claim.

For ordinary low-risk banter, a routed callback plus current state may be enough to decide that a source check is unnecessary. Before exact quotes, promises, consent/boundary callbacks, hidden-knowledge claims, relationship changes, mechanics, equipment, or retcons, reopen the cited source/authority.

### Selective provenance rule

Do not mechanically backlink every canon sentence. Add compact provenance only where the underlying scene materially matters: major relationship developments, promises/boundaries, unusual mechanics, private disclosures, identity reveals, disputed/retconnable facts, recurring named objects, and consequential firsts.

Prefer adding/maintaining the route in `reference/00_REVERSE_PROVENANCE_MAP.md`; add inline `Evidence:` notes to high-authority canon only when having the pointer beside the fact materially reduces ambiguity. This avoids citation sludge and stale cross-links while preserving fast traceability.

## 6. Knowledge-boundary check

A historically correct callback can still be wrong roleplay if assigned to the wrong character. Before using a callback involving private Vex/Covenant traffic, private media, secret disclosures, Bloodline/Transcendence information, identity concealment/reveal, consent, intimacy, relationship-status discussion, protected-space access, security tests, memory/sensory access, or narrow mechanics:

1. check `reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md`;
2. check current Character Bible/Relationship Map/`07a` as applicable;
3. retrieve the exact local source if participant scope or consent is material;
4. default unknown characters to **not knowing** unless later evidence establishes disclosure.

Relationship ≠ communication ≠ perception ≠ knowledge ≠ permission ≠ authority ≠ location access.

## 7. Write fast path with lease safety

Every persistent write still follows `00b` transaction rules:

1. resolve current `main` as `WRITE_BASE_SHA`;
2. if it differs from the last grounding/write base, reread every mutable target that will be changed;
3. prepare all independent file contents against that one base;
4. land all files of one logical operation as one Git tree/commit (or one squash-merge of a temporary branch), titled per `00c` §12;
5. update `main` with an expected-head/lease check rather than force-moving it;
6. reread the changed routing/state/authority files after the commit and verify the intended content;
7. if the lease fails, do not retry blindly — fetch the new head, reconcile, rebuild, and verify.

Do not land one operation as several sequential contents-API commits on `main`: it leaves half-written states on `main` and makes history unreadable. The only single-call write is the one-file visible-tail capture in `00g`.

**One commit for many files (Git data API):**

1. create one blob per changed file (one call each, so no single call carries every file);
2. create one tree with `base_tree` = the tree of `WRITE_BASE_SHA` and one entry per changed path pointing at its blob SHA (`sha: null` deletes a path; an archive copy reuses the existing blob SHA, so nothing is retyped);
3. create one commit with that tree and parent `WRITE_BASE_SHA`;
4. update `heads/main` to the new commit with `force: false`: a rejection is the lease failing.

If the lease fails and the new commits on `main` touched only transcript files (`transcripts/`, `12_TRANSCRIPT_INDEX.md`, e.g. the import bot after your own capture), re-read those files, reapply your edits to them and rebuild the tree on the new head; never reuse the old tree SHA and never capture again.

## 8. Verification tiers

Use the lightest verification that is still safe:

- **Reference-only/index write:** reread the changed file and confirm route/coverage markers.
- **Transcript package import:** verify manifest, package registry/index routing, shard presence, and supplied/derived integrity metadata; preserve source bytes and gaps exactly.
- **Checkpoint:** verify current state, ledger PENDING entry, and transcript coverage/receipt.
- **Sync/authority merge:** verify every changed authority target before marking the corresponding ledger item MERGED; then verify affected mirrors.
- **Router/control change:** verify `branch_registry.yaml` or the changed control file and confirm `main` points at the resulting commit.

Never substitute a successful API response for content verification when `00b` requires rereading.

## 9. Gap repair and audit behavior

Use `reference/TRANSCRIPT_GAP_AUDIT.md` as the quick human-readable status map; structured `transcripts/gaps/GAP-*.yaml` records remain the machine/source records.

When an exact source later repairs a GAP:

1. import it as immutable `TX-*` evidence;
2. mark the structured GAP record resolved with the repairing package ID and exact repaired scope;
3. update transcript routing, callback routing, reverse provenance and gap audit;
4. preserve the old GAP/receipt as historical provenance rather than deleting it;
5. do **not** automatically mark old PENDING canon work MERGED — reconciliation into authority files remains a separate sync step.

Classify unresolved gaps explicitly as boundary ambiguity, partially supported, genuinely missing, or superseded/repaired rather than treating every historical receipt as equally missing.

## 10. Single-pass turn grounding and session-local reuse

Within one pinned grounding transaction, reuse already-read immutable manifests, rules, indexes and unchanged authority passages instead of fetching them again.

For an ordinary roleplay turn, perform at most one grounding pass before drafting. Once the current scene, relevant mechanic, character state, relationship state, knowledge boundary or other needed fact has been successfully grounded at the active `GROUNDING_SHA`, treat that result as valid for the remainder of the turn and subsequent ordinary scene-continuation turns until a re-ground trigger below occurs.

The active visible conversation is authoritative for unsaved events that just occurred in this chat. Do not query GitHub, transcript packages or callback infrastructure merely to rediscover actions, dialogue, outcomes, equipment changes or scene developments already visible in the current conversation. Persistent GitHub canon remains authoritative when it conflicts with conversational/model memory; this rule only prevents redundant retrieval of the immediately available live scene.

Transcript infrastructure is not a prerequisite for ordinary immediately-following narration. Use transcript evidence when exact historical wording, an older callback, disputed provenance, replay, or another continuity-sensitive historical fact actually requires it.

After enough evidence exists to resolve the current turn safely, stop retrieving and draft the response. Do not reopen a source within the same turn merely to reconfirm an already-established fact.

Re-read or re-ground when:

- `main` deliberately changes for a write, `[[refresh]]`, `/reload`, or other explicit maintenance operation;
- a concrete needed fact was not previously grounded or the relevant mutable file may have changed;
- a contradiction, ambiguity or integrity problem appears;
- the scene crosses a major location, cast, character, relationship or continuity boundary;
- a character with a voice block joins the scene and their block hasn't been read this session (`07a` §26);
- an older callback, exact quote, hidden-knowledge issue, consent/boundary issue, mechanic/equipment claim or other continuity-sensitive fact requires fresh evidence;
- the normal 15–20-exchange re-grounding cadence calls for it. Re-read the voice blocks of the main speakers at the same cadence: voices drift over a long chat even when facts don't.

A speculative “maybe I should check again” is not a re-ground trigger. Retrieval must answer a concrete unresolved question.

The goal is fewer redundant calls, not weaker grounding.

## 11. Failure defaults

If a fast route fails, fall back safely:

- missing reverse-map hit → callback index;
- missing callback hit → search the stable package/index layer;
- missing package route → inspect transcript index/legacy compatibility path;
- ambiguous source boundary → preserve uncertainty;
- moved `main` during write → reconcile from new head;
- integrity mismatch → stop and report it;
- unavailable live GitHub → do not resume or mutate persistent roleplay.

**Shorthand:** authority first, reverse-map/callback route second, smallest exact source third; check knowledge before speaking; pin once, write with a lease, verify what changed.

## Fact-targeted pre-dialogue lookup

For a reply involving established knowledge, preference, relationship or prior event, search the smallest relevant passage at the pinned `GROUNDING_SHA` before drafting. Check current conversation and PENDING ledger changes first; use character/relationship authority and dedicated sheets, then callback index and exact source when necessary. Avoid rereading whole giant files when a targeted excerpt resolves the question. A recent refresh or file fetch alone does not establish that the specific fact was examined.

Before sending, reject drafts that unknowingly re-ask answered questions, borrow someone else's defining preference, erase a shared event, flatten a character to a trope, or give them inaccessible knowledge. Preserve unknowns rather than inventing a canonical answer. Do not add repetitive dialogue explaining checks. Test with Phill's fox association, the four Academy identities, Umbra's established relationship knowledge, Novi's independence, and Jake/Caleb's distinct voices. Check each speaker's line against their voice block's `never` lines; in particular, a character reacts only to what they have been told on page, and not everyone present needs a line.
