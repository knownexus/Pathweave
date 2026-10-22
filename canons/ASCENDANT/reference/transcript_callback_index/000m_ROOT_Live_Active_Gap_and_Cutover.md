# Transcript Callback Index — ROOT Chunk 000m

**Sealed package (2026-10-22):** `TX-ROOT-20261020-004` holds this spool byte-for-byte; open its shards in `transcripts/sessions/` for retrieval. Content coverage below is unchanged.
**Transcript route:** `TX-ROOT-LIVE-001`  
**Source:** `canons/ROOT/transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT.md`  
**Coverage:** current ROOT live-spool contents at indexing time.  
**Status:** retrieval reference; not canon authority.

## Explicit uncaptured OOC gap is preserved
The active ROOT spool opens with an explicit gap marker for several visible OOC instruction-editing turns between the prior cutover message and the new active segment. The source explicitly says **do not reconstruct them from memory** and to preserve the gap unless exact source text is later imported.

This gap is intentionally indexed as a gap rather than converted into inferred content.

## GitHub-authority cutover confirmation
The first captured user message after the gap is `i've now updated my instructions`. The following assistant messages confirm the storage cutover: GitHub `knownexus/Pathweave` on `main` is treated as live authority, with Drive as rollback/archive, and future `[[start]]`, `[[refresh]]`, checkpoint, sync, branch and transcript operations routed through GitHub.

The visible exchange also records transient GitHub errors during housekeeping and the explicit policy of checking branch head/retrying rather than claiming the append succeeded before verification.

**Project-history value:** compact endpoint for the authority-cutover conversation and another concrete example of verify-before-success reporting.

## Search-key rollup
ROOT live spool; migration boundary; OOC gap; instruction editing; do not reconstruct; GitHub authority; Drive rollback; cutover; verification; transient GitHub error.

## Continuity cautions
- The gap contains no recoverable callback content in this source. Do not infer what happened inside it.
- This is OOC/project-history evidence, not character knowledge.
- Current project instructions and control files supersede migration-era wording where operations have since changed.