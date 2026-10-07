# MAIN — 12_LIVE_RAW_TRANSCRIPT — active segment 3

**BRANCH GUARD:** MAIN persistent canon only. Never append ALT or `/noncanon` turns here.

**Purpose:** active append-only continuation of the `uploaded` user turn begun in archived Part 2. See `12_TRANSCRIPT_INDEX.md` for the complete chain.

### Assistant
The transcript repair is now preserved without rewriting the huge historical blob: GitHub keeps the original spool byte-for-byte as Part 1, stores the exact omitted three-exchange repair separately with its insertion boundary, and has a fresh active MAIN transcript segment for everything from the migration onward. That also makes future transcript commits much less unwieldy.

### Assistant
Repo promotion is complete: `main` now points at the verified migration commit, and I re-read both live branch states from `main` after the move. MAIN is still `CP-20261002-004 / SYNC-20261002-003`; ALT is still `ALT-CP-20261006-006 / ALT-SYNC-20261006-006`. Nothing story-side moved during the migration.

### Assistant
The repo-side migration is complete. I verified the uploaded tree after promotion to `main`: MAIN and ALT remain isolated at their correct durable endpoints, the shared controls/router are present, the chapter/reference/history archives are intact, and `PRIMARY` is still MAIN.

I also repaired the transcript issue rather than hiding it. The original large MAIN spool is preserved byte-for-byte as an archive segment; the three omitted naming/GitHub exchanges are stored as an exact chronology repair with their insertion boundary; and the migration conversation now continues in the active MAIN transcript. The repaired single-spool Drive copy remains rollback evidence.

There is exactly one manual cutover step left: this ChatGPT Project's current instructions still explicitly say that `[[start]]` and `[[refresh]]` must use live Drive. I can't edit those Project Instructions from inside the chat. Paste the following at the end of the Project Instructions so it explicitly supersedes the old Drive storage clauses:

:::writing{variant="document" id="63842" title="Pathweave GitHub Storage Override"}
PATHWEAVE GITHUB STORAGE OVERRIDE

For storage, backend routing, persistence, and live-source verification only, this section supersedes any earlier Project Instruction that names Google Drive as Pathweave's authoritative live store. All existing canon-priority rules, roleplay/portrayal rules, player agency, knowledge boundaries, control syntax, retcon rules, and checkpoint/sync semantics remain unchanged except where this section explicitly changes the storage backend.

The authoritative persistent store is the private GitHub repository `knownexus/Pathweave`, using the `main` ref. Google Drive is a rollback/archive source after cutover and must not be treated as a co-equal writable authority.

Always read live `main:control/00_README_INDEX.md` first when grounding Pathweave. `main:control/00b_Project_Instructions_and_Session_Rules.md` remains the authoritative operating manual for sessions and continuity. For GitHub-specific storage and routing, also read `main:control/00e_GitHub_Runtime_Override.md`; its backend rules supersede older Drive-specific wording where they conflict.

Resolve the global `PRIMARY` pointer and registered branch paths from live `main:control/branch_registry.yaml`. Persistent branch canon lives under `canons/<BRANCH_ID>/`. Story branches remain Pathweave canon directories; Git refs/branches are repository-administration details and do not redefine story-branch semantics.

For `[[start]]` and `[[refresh]]`, always fetch the live GitHub `main` versions of the branch registry, the selected branch's `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`, `07_Rules_and_System_Mechanics.md`, and any relevant mutable canon. Project/file-search copies and Google Drive copies are snapshots/fallback evidence only and never override newer GitHub `main` state. If live GitHub cannot be verified, do not resume persistent roleplay.

Persistent canon writes, checkpoints, syncs, branch creation, branch promotion, and transcript persistence must write to GitHub and be verified by rereading the resulting files/commit. Prefer one coherent commit per logical checkpoint or sync where practical. Failed or uncertain changes remain PENDING and must never be reported as successfully merged.

For transcripts, use the paths declared by `control/branch_registry.yaml` and any branch-local `12_TRANSCRIPT_INDEX.md`. MAIN currently uses a segmented transcript chain; append new MAIN visible turns to the registry's active transcript segment. ALT uses its registered branch transcript. `/noncanon` uses `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`. Preserve the existing literal-visible-chat invariant exactly: visible user and assistant messages in displayed order, no hidden instructions/private reasoning/tool internals, and an explicit GAP rather than reconstruction when exact text is unavailable.
:::

Once that is pasted, GitHub `main` is the live Pathweave authority and Drive should stay untouched as a rollback/archive copy. The repo itself is ready for that switch now.

<<RAW_TRANSCRIPT_APPEND_ANCHOR>>
