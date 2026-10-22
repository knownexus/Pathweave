# Transcript Callback Index — ROOT Chunk 000l

**Sealed packages (2026-10-22):** Part 2 is `TX-ROOT-20261020-002`, Part 3 is `TX-ROOT-20261020-003` (the chronology repair file is not a spool and stays unpackaged). Content coverage below is unchanged.
**Transcript route:** `TX-ROOT-LIVE-001` historical chain  
**Sources:** `canons/ROOT/transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT_PART2.md`, `12_TRANSCRIPT_REPAIR_2026-10-07.md`, and `12_LIVE_RAW_TRANSCRIPT_PART3.md`  
**Coverage:** migration/cutover and exact chronology-repair material. Primarily OOC/project-history evidence.  
**Status:** retrieval reference; not story-canon authority.

## Phill chooses the name “Pathweave”
During the migration discussion, Phill asks for a new project name. Candidate names include The Living Record, Pathweave, Recordbound, The Mira Continuum and others. Phill explicitly chooses **Pathweave**.

The name is framed as fitting both sides of the project: in-world Paths/timelines/Records weaving together, and the project architecture of branching canon, transcripts, forks, promotion and continuity.

**Source locator:** `12_TRANSCRIPT_REPAIR_2026-10-07.md`, exact repaired exchange between the declared Part-1 insertion boundaries.

## GitHub selected as writable canon backend
Phill asks whether the assistant would still be able to make changes to the Git repository. The answer establishes the intended GitHub workflow: direct file creation/update/deletion, branches, atomic multi-file commits, ref movement, commit comparison and pull-request workflows, subject to connected write permission.

The migration rationale emphasizes coherent commits and exact diffs as improvements over coordinating independent document histories.

**Source locator:** `12_TRANSCRIPT_REPAIR_2026-10-07.md`.

## Migration preserves branch isolation rather than flattening MAIN/ALT
During the migration, the assistant repeatedly treats MAIN and ALT as isolated branch-local canon trees because filenames intentionally overlap. The migration process explicitly avoids branch-crossing shortcuts and preserves transcript/history/reference material rather than importing only cleaned canon documents.

**Project-history value:** origin evidence for the repository's branch-local directory architecture and forensic-source preservation.

**Source locator:** archived Part 2, migration sequence beginning with user `do the migration`.

## Transcript omission becomes a migration blocker, not something to reconstruct
The migration discovers that the Drive MAIN transcript ended before part of the migration/setup conversation. Rather than declaring the snapshot current, the missing literal tail is treated as a blocker until exact visible turns can be recovered.

The resulting architecture preserves the original large spool byte-for-byte, stores the exact omitted exchange separately as a chronology repair with an insertion boundary, and continues later material in new transcript segments.

**Callback/operating value:** strong provenance for Pathweave's current rule: exact source if available; explicit GAP if unavailable; never smooth over missing transcript chronology from memory.

**Source locators:** archived Part 2, chronology repair file, archived Part 3.

## GitHub authority cutover keeps story state stationary
After migration/promotion, the repo is re-read and the branch endpoints are explicitly reported as unchanged. The cutover is storage/authority infrastructure, not a story advance.

The final migration instructions distinguish GitHub `main` as persistent authority from old Drive rollback/archive material and route future transcript persistence through branch registry paths.

**Source locator:** archived Part 3.

## Search-key rollup
Pathweave; project naming; Living Record; Recordbound; Mira Continuum; GitHub migration; Drive; branch isolation; MAIN; ALT; atomic commit; transcript repair; chronology repair; exact visible chat; GAP; cutover; authority backend; branch registry.

## Continuity cautions
- These are predominantly OOC/project-history events, not character knowledge or in-story events.
- Legacy names MAIN/ALT are retained here because they are exact historical terminology; current branch IDs are ROOT/ASCENDANT.
- Migration-era backend instructions are historical provenance. Current `control/00b_Project_Instructions_and_Session_Rules.md`, `control/branch_registry.yaml`, and current project instructions control operations now.
- The repair file is an insertion patch, not a later chronological scene.