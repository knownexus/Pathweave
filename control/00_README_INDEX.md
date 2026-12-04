# Pathweave — README / Runtime Index

**Purpose:** entrypoint for any Pathweave session. This file tells a future session where live authority lives and what to read next. The older long-form archive guide is preserved verbatim at `control/archive/pre_phase0_2026-10-12/00_README_INDEX.md`.

- Commit IDs from before the 2026-10-19 history squash resolve through tag `archive/pre-squash-20261019`; see `history/PRE_SQUASH_COMMIT_MAP.md`.

## 1. Live authority

- Repository: `knownexus/Pathweave`
- Canonical Git ref: `main`
- Sole story-canon router: `control/branch_registry.yaml`
- Persistent story canons: registry-controlled paths under `canons/`
- Current canon IDs: `ROOT` (legacy `MAIN`) and `ASCENDANT` (legacy `ALT`)
- Current default: resolve the registry's live `primary` field; never cache PRIMARY in another control file.

Live GitHub `main` overrides Drive copies, Project/file-search snapshots, cached exports, migration artifacts, and archived control snapshots when they conflict. Drive is rollback/archive evidence only unless Phill explicitly reactivates it. If live GitHub cannot be verified, do not resume persistent roleplay.

## 2. Fresh-session reading order

Before the first in-character reply:

1. Resolve `main` HEAD and pin a `GROUNDING_SHA`.
2. At that same SHA, read `control/00b_Project_Instructions_and_Session_Rules.md`, `control/00f_Transcript_Tail_Monitor.md`, and `control/branch_registry.yaml`.
3. Resolve the selected canon from the registry (`primary` unless Phill explicitly selected another canon).
4. At the same SHA, read the selected canon's `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md`, and relevant authority/reference files.
5. Check PENDING ledger entries before trusting stale long-term prose for the exact facts those entries changed.
6. Start the chat-local transcript-tail monitor immediately after grounding. It applies in every Pathweave chat, including RP and OOC/maintenance chats.

Run the fail-closed startup gate in `00b`: use `control/tools/startup_check.py --emit-content` when executable with authenticated GitHub access, or the documented equivalent live GitHub reads when script execution is unavailable. Its emitted contents are the core startup set; the larger authority files are verified and listed as `on_demand` for scene-relevant reads at the same SHA. A failed available checker cannot be bypassed; no local mirror or earlier receipt substitutes for live reads. A passing structural receipt does not replace interpreting PENDING entries or scene-relevant canon.

Do not assemble startup state from multiple moving revisions of `main`.

For speed without weakening grounding, apply `control/00d_Runtime_Fast_Path.md`: reuse the pinned SHA, load only scene-relevant authority beyond the mandatory startup set, route older callbacks through the callback/package manifests, and fetch the smallest source shard that can answer the continuity question.

The transcript-tail monitor is mandatory project-wide runtime behavior. At roughly 8–10 substantial visible exchanges since the last verified tail capture, or once the tail passes ~20 KB, emit `((Transcript tail is getting long — /transcript recommended.))`; if the local count or capture boundary is uncertain, remind conservatively earlier. Reset that local count only after an operation actually and verifiably captures/guards the available visible tail. A successful `CAP-*` write by itself does not prove complete tail coverage; partial/unknown coverage must be reported with its GAP/receipt. See `control/00f_Transcript_Tail_Monitor.md` and `control/00g_Transcript_Capture_Architecture.md`.

## 3. Canon authority inside a selected story canon

1. `02_Phill_Stat_Sheet.md` / Mira's `character_sheets/system_profiles/Mira_System_Profile.md` — current mechanics; explicit values win and are never recalculated away.
2. `01_Character_Bible.md` — personality, voice, status, motivations, character-knowledge boundaries.
3. `03_Relationship_Map.md`.
4. `04_Timeline.md`.
5. `05_Open_Threads_and_Unfinished_Business.md` / `06_Resolved_Threads.md`.
6. `08_Retcons_and_Corrections.md`.
7. `07_Rules_and_System_Mechanics.md` (ASCENDANT: core operating rules, with its mechanics catalogue in `07b_Mechanics_Reference.md` at the same tier).
8. `10_World_Glossary.md`.
9. `chapters/` — exact historical events/dialogue; original raw source wins for forensic exactness.
10. `summaries/` — convenience only; chapters win conflicts.

`09_Open_Questions.md` and `_Audit_Report.md` are background, not canon authority.

The active canon's `00_CURRENT_STATE.md` is the current save-state. PENDING entries in `11_LIVE_SESSION_LEDGER.md` override stale long-term canon only for the exact facts they change. MERGED entries no longer override the updated authority files.

## 4. Fast-reference layers

Dedicated `character_sheets/`, `skill_sheets/`, corporate/reference dossiers and similar indexes are fast-reference mirrors. They never outrank the authority hierarchy above. When a recurring character is central, use their current dedicated sheet alongside the higher-authority sources.

The transcript callback index is likewise a retrieval router, not evidence authority: use it to locate the stable package/shard quickly, then reopen exact evidence when wording, mechanics, consent/boundaries, hidden knowledge, promises or relationship state matter.

## 5. Transcript/source evidence

Resolve transcript routing from `control/branch_registry.yaml` and the selected canon's `12_TRANSCRIPT_INDEX.md`.

Transcript infrastructure uses:

- machine package registry: `<canon-path>/transcripts/packages.yaml`;
- package manifest: `<canon-path>/transcripts/sessions/YYYY-MM-DD/TX-.../manifest.yaml`;
- explicit literal-source gaps: `<canon-path>/transcripts/gaps/GAP-...yaml`;
- live capture boundary: the registry `transcript.capture_manifest` path;
- immutable live capture chunks: the registry `transcript.capture_root` path;
- legacy live spool chain: every spool in the registry `spool_dir` (`transcript_archive/live_spools/`), each sealed as a `TX-*` package and retained as frozen compatibility/source evidence after the immutable-capture cutover.

The package ID is the stable identity for indexed imported evidence. Physical filenames may be normalized inside the package. During migration, legacy archive/source-import paths remain compatibility aliases and may point at the same Git blob bytes. A verified `CAP-*` live capture is immediate exact transcript evidence before asynchronous package registration completes.

- Exact visible user/assistant text and order are archival evidence, not a new authority tier.
- Do not reconstruct missing literal text from summaries or canon prose.
- Where exact source exists, it wins over provenance-only receipts for message wording.
- Derived semantic/callback indexes are reference layers only; they should cite stable `TX-*` package IDs and source locators rather than becoming transcript authority themselves.
- Immutable package manifests are the preferred shard-routing layer for older/indexed evidence; do not scan an entire large transcript when the manifest identifies the needed shard.
- `/transcript` writes one new immutable `CAP-*` file in a single create-file call; CI derives hashes, overlap and the boundary manifest. It never appends the frozen legacy spool. The write preserves the exact supplied span, but is complete-tail coverage only when its start boundary is verified.
- `/noncanon` transcript storage is shared at `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md` and never becomes persistent canon automatically.

## 6. Shared repository areas

- `control/` — live operating/router documents.
- `canons/ROOT/` — original/root persistent canon.
- `canons/ASCENDANT/` — current primary ongoing canon at the time of Phase-0 normalization.
- `<canon-path>/transcripts/` — stable transcript package registries, immutable live captures, manifests, payload aliases and structured gap records.
- `<canon-path>/transcript_archive/` — legacy compatibility/source-evidence paths retained for provenance and older locators.
- `chapters/` — historical narrative evidence.
- `history/` — forensic reconstructions/reference; not a separate authority tier.
- `reference/` — external/source reference corpus.
- `transcripts/` — shared non-canon transcript infrastructure.

## 7. Commands and maintenance

- Operating procedure: `control/00b_Project_Instructions_and_Session_Rules.md`
- Mandatory project-wide transcript-tail monitor: `control/00f_Transcript_Tail_Monitor.md`
- Immutable/parallel transcript-capture architecture: `control/00g_Transcript_Capture_Architecture.md`
- Runtime speed/reliability execution aid: `control/00d_Runtime_Fast_Path.md`
- Copy/paste commands: `control/00c_Command_Reference.md`
- Router: `control/branch_registry.yaml`
- `control/00_CANON_BRANCHES.md` is a deprecated compatibility note, not a router.
- `control/00e_GitHub_Runtime_Override.md` is a retired cutover note; its runtime rules are folded into `00b`.

Persistent writes use one verified write base, land each logical operation as one commit (`00b` §10), move `main` with an expected-head lease, and reread the changed targets before reporting success. A lease failure requires reconciliation from the new head, not a blind retry.

## 8. Historical archive guide

For the original long-form description of the 72-chapter archive, source generations, known archival limitations, and migration-era file descriptions, read `control/archive/pre_phase0_2026-10-12/00_README_INDEX.md`. Treat its old Drive/MAIN/ALT routing language as historical only.
