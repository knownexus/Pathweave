# ALT — 12_LIVE_RAW_TRANSCRIPT — Part 2

**BRANCH GUARD:** ALT persistent canon only. Never append MAIN or `/noncanon` turns here.

**Purpose:** active ALT literal-visible-chat transcript after rotation at CP009/SYNC007. The prior active spool remains preserved unchanged at `canons/ALT/12_LIVE_RAW_TRANSCRIPT.md` and is listed as archive metadata in `control/branch_registry.yaml`.

## GAP — CP008 endpoint through current sync boundary

**Status:** `EXPLICIT GAP / DO NOT RECONSTRUCT`.

The open ChatGPT conversation continued after the exact CP008 transcript endpoint and was later context-compacted before this sync. The persistence backend does not expose the full pre-compaction visible message text or stable message IDs for that span. The safe story/canon deltas are captured conservatively in `ALT-CP-20261007-009`; missing literal user/assistant prose is **not reconstructed or paraphrased as transcript**.

Known boundary facts:
- Prior exact durable transcript endpoint: Phill hidden under Art, pretending not to hear Jake after the consensual tickle-fight setup.
- The missing span includes the Coalition photo prank, completed consensual tickle play, Phill/Jake teamwork discussion, causal-combat experiments, bell challenges, Phill's departure to Aeon, the Stride evolution, and Aeon/Phill temporal experiments.
- Exact adjacency inside that missing span is unavailable after compaction. CP009 ledger/current-state facts are maintenance records, not replacement verbatim transcript.

## Exact visible maintenance boundary

USER:
[[sync]]

ASSISTANT:
I’m running the full ALT synchronization now: first I’ll checkpoint the entire unsaved causal/time-magic sequence, then merge every safe PENDING delta into the authoritative canon files and verify each write before marking anything MERGED.

ASSISTANT:
I hit an unintended placeholder write while loading the GitHub write action. I caught it immediately; I’m removing that stray `noop` file before continuing the real sync, then I’ll verify the repository is clean apart from that correction.

ASSISTANT:
The durable boundary is clear: CP007 is source-verified, CP008’s safe story deltas can merge while its provenance repair stays PENDING, and the current continuation will become CP009 with an explicit transcript GAP for the pre-compaction turns whose literal text is no longer recoverable. I’m preserving that uncertainty rather than inventing transcript text.

ASSISTANT:
The one-shot patch commit landed, but GitHub did not start the workflow from that commit. I’m checking whether Actions execution is unavailable for this connection/repository; if it is, I’ll keep the canon entries PENDING rather than falsely marking a merge complete.

ASSISTANT:
I found the failure: the one-shot workflow was syntactically invalid because multiline transcript text escaped the YAML block indentation. No canon files were touched by that failed run. I’m moving the patch logic into a standalone Python file and keeping the workflow itself minimal, then I’ll rerun and verify the resulting commit/file contents.

ASSISTANT:
The valid workflow ran and stopped exactly where intended: it found a formatting mismatch in the old Stride table row before making any commit. I’ve got the precise failing anchor now; I’m loosening that one matcher, then rerunning the same guarded patch.

ASSISTANT:
The second run exposed the broader issue: these migrated Markdown files literally escape their brackets/formatting, so a matcher based on rendered Markdown will keep missing anchors. I’m switching the patcher to match the files semantically line-by-line (ignoring those escape characters), which is safer than chasing individual formatting quirks.
