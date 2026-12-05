# Pathweave — ChatGPT Project Bootstrap

**Purpose:** minimal always-on bootstrap for ChatGPT Project context. This file is routing guidance only. It contains no story canon and is never a substitute for live GitHub reads.

## Live authority

- Repository: `knownexus/Pathweave`
- Canonical Git ref: `main`
- First live read: `control/00_README_INDEX.md`
- Sole story-canon router: `control/branch_registry.yaml`
- Operating manual: `control/00b_Project_Instructions_and_Session_Rules.md`

Live GitHub `main` overrides Project files, Drive copies, uploaded snapshots, cached exports, conversational/model memory, and migration artifacts whenever they conflict.

If live GitHub cannot be verified, do **not** resume or mutate persistent Pathweave roleplay.

## Fresh-session rule

1. Resolve current `main` HEAD and pin it as `GROUNDING_SHA`.
2. Read `control/00_README_INDEX.md` first at that SHA.
3. At the same SHA, read `control/00b_Project_Instructions_and_Session_Rules.md` and `control/branch_registry.yaml`.
4. Resolve the selected canon from the registry (`primary` unless Phill explicitly selected another registered canon).
5. At the same SHA, read that canon's current state, live ledger, rules, and relevant authority/reference files. In ASCENDANT this includes the voice block (`character_sheets/00_VOICE_BLOCKS.md`) of everyone on the `**Present:**` line, before anyone speaks.
6. Check PENDING ledger entries before relying on stale long-term prose for facts they changed.

Never assemble startup state from multiple moving revisions of `main`.

## Project-context hygiene

The ChatGPT Project should **not** permanently attach mutable canon snapshots such as:

- `00_CURRENT_STATE.md`
- `11_LIVE_SESSION_LEDGER.md`
- `12_LIVE_RAW_TRANSCRIPT*.md`
- `01_Character_Bible.md`
- stat sheets, relationship/timeline/thread/rules/glossary files
- branch-router snapshots such as the historical `00_CANON_BRANCHES.md`

Those files change over time and can become stale while still looking authoritative to retrieval. Fetch their live versions from GitHub when needed.

For the smallest reliable Project setup, keep this bootstrap as the only Pathweave routing attachment. Optional static/non-authoritative user-facing notes may remain attached only if they cannot be mistaken for live canon.

## Write rule

Persistent Pathweave writes go to GitHub, following the concurrency, verification, checkpoint, sync, and branch procedures in live `control/00b_Project_Instructions_and_Session_Rules.md`. Do not update Drive or Project snapshots as a competing live canon store.

## Failure behavior

When in doubt, prefer a live GitHub re-check, explicit uncertainty, preserved PENDING status, or refusal to resume persistent roleplay over inventing continuity or falling back silently to a stale Project/Drive copy.
