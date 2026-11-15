# ASCENDANT — 11_LIVE_SESSION_LEDGER

**BRANCH GUARD:** ASCENDANT persistent canon only. Never write ROOT events here and never use ASCENDANT entries to update ROOT.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs retain their original prefixes.

**Ledger rotation note (latest):** exact active ledger after `ALT-SYNC-20261114-130` archived **verbatim** at `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`). Previous rotation: `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`); the full archive list is under "Durable prior boundary". The live file retains current metadata, PENDING/PARTIAL items, unresolved coverage, and the latest checkpoint and sync.

## Ledger Metadata
- Branch ID: `ASCENDANT` (legacy ID: `ALT`)
- Parent fork: ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`
- Last checkpoint ID: `ALT-CP-20261115-055` (explicit full-scene canon import)
- Last successful **complete** safe-canon sync ID: `ALT-SYNC-20261022-033`
- Latest sync attempt: `ALT-SYNC-20261115-138` (`PARTIAL — "Pathweave Status Update" exports indexed; older provenance/coverage remain unresolved`)
- Next checkpoint sequence: `056`
- Pending/PARTIAL ASCENDANT checkpoints: `0` story deltas still awaiting promotion; earlier partial provenance remains open. **Only resume point: `ALT-CP-20261115-055` in `00_CURRENT_STATE.md`.** Literal sandbox gap `GAP-NONCANON-20261115-001` remains unresolved.
- Pending named coverage-repair items tracked here: `10`
- Pending named coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`, `ALT-COVERAGE-REPAIR-20261018-011`, `ALT-COVERAGE-REPAIR-20261018-012`, `ALT-COVERAGE-REPAIR-20261019-013`, `ALT-COVERAGE-REPAIR-20261019-014`, `ALT-COVERAGE-REPAIR-20261021-015`, `ALT-COVERAGE-REPAIR-20261022-016`.

## Durable prior boundary
- **Verbatim ledger through ALT-SYNC-20261114-130:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (Git blob `e9e1288dc2ae8ac54a89987928270c8e53fb0e59`).
- **Verbatim ledger through ALT-SYNC-20261113-126:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md` (Git blob `45102564202e3dab595d2ea9013970fa2a38b7f2`).
- **Verbatim ledger through ALT-SYNC-20261113-120:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`).
- **Verbatim ledger through ALT-SYNC-20261112-115:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261112-115.md` (Git blob `1ab79db076a67e267a7d0b77dc71d76526e42b0f`).
- **Verbatim ledger through ALT-SYNC-20261111-109:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261111-109.md` (Git blob `1ad8daf8f5d6e572866d1adf326a2562408596f9`).
- **Verbatim ledger through ALT-SYNC-20261109-104:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-104.md` (Git blob `8b011612be72a719c7bcc494684f015f16fed628`).
- **Verbatim ledger through ALT-SYNC-20261109-102:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261109-102.md` (Git blob `4b5cf6afb71484eb80558adc96831a128c0b3362`). Earlier archives are linked in that exact record; do not reconstruct missing provenance.
- **Verbatim ledger archive through ALT-SYNC-20261108-100:** `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261108-100.md` (exact Git blob `1aa550bc6613ae90406bd8910a8edf0ca0c12368`), containing the full MERGED record and all pre-rotation sections. Older archive pointers preserved therein.
- `ALT-CP-20261022-030 / ALT-SYNC-20261022-033` remains the last fully merged safe-canon checkpoint/sync.
- Exact historical ledger material before this compact live file remains in `ledger_archive/`; the newest archive is `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md` (all archives are listed above).
- PARTIAL sync records `ALT-SYNC-20261029-056` through `ALT-SYNC-20261102-082` remain historical PARTIAL records unless/until a later sync explicitly merges their safe PENDING deltas. See the exact archives and live entries for their preserved bodies.

---

## Coverage repairs still open

### ALT-COVERAGE-REPAIR-20261018-010 — later continuation missing shard
**Status:** `PENDING`.
The user explicitly removed the declared sixth shard of the older candidate source and instructed that it be ignored for CP022 promotion. Never reconstruct it; repair only from a later user-authorized exact source.

### ALT-COVERAGE-REPAIR-20261018-011 — Part8→Part9 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-001`.
Only an exact later export may repair the missing literal span.

### ALT-COVERAGE-REPAIR-20261018-012 — Part6→Part7 compacted visible-tail gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261018-002`.
Package `TX-ASC-20261018-003` preserves exact text from the first recoverable message onward but not the compacted earlier continuation.

### ALT-COVERAGE-REPAIR-20261019-013 — prior `/transcript` completion-message gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-001`.
The exact final assistant completion message at the Part12→13 boundary remains unavailable verbatim.

### ALT-COVERAGE-REPAIR-20261019-014 — Part13→Part14 compacted story gap
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261019-002`.
The unavailable literal span includes B-grade evolution, form/media experiments, flight/proxy work, race and restaurant arrival. Semantic canon may preserve established facts; literal repair requires exact source.

### ALT-COVERAGE-REPAIR-20261021-015 — CAP30→CAP31 compacted residential span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261021-001`.
The missing literal span includes room-number/room-inspection, nearby trainee introductions and common-room cookie socializing. Exact dialogue/narration must not be reconstructed.

### ALT-COVERAGE-REPAIR-20261022-016 — CAP25→CAP26 Mira-fight span
**Status:** `PENDING`.  
**Structured gap:** `GAP-ASC-20261022-001`.
`TX-ASC-20261020-006` opens mid-fight. Only an exact later export may repair the opening/body of the fight.

The older pending coverage repairs `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002` and `ALT-COVERAGE-REPAIR-20261011-005` remain open in archived ledger/source records and are counted above.

---

## ALT-CP-20261031-031 — HISTORICAL, NOT A RESUME POINT — dare-game checkpoint (31 Oct)
**Status:** HISTORICAL — superseded for resumption; provenance still UNKNOWN (open). Not a resume point. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-081 — export import, indexing and CP034 (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

---

## ALT-SYNC-20261102-082 — poker tally, Sable introduced (historical, not a resume point)
**Status:** PARTIAL; no story advancement. Full record verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`.

## Rotated MERGED and safe-PARTIAL records (`ALT-SYNC-20261103-083` through `ALT-SYNC-20261112-119`)
The exact bodies of `ALT-INDEX-20261112-020` through `ALT-SYNC-20261112-119` (CP050; callbacks 210–216; owner rulings on Umbra's ethics, Vex icons and Villy's names) are preserved verbatim in `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-120.md` (Git blob `830f331813f7830397532900d2d60c929d4e454c`). Earlier rotated records are in the archives it links. All were MERGED or PARTIAL with every safe fact merged.

## Rotated MERGED and safe-PARTIAL records (`ALT-INDEX-20261113-021` through `ALT-SYNC-20261114-130`)
Their exact bodies are preserved verbatim in two archives:
- `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261113-126.md`: `ALT-INDEX-20261113-021` to `ALT-SYNC-20261113-126`. Covers CAP 118–120, the depot, Steve and the vault (`ALT-CP-20261113-051`), the time trial and the robot (`ALT-CP-20261113-052`), the resume-point hygiene passes `-122`–`-124`, the stat-sheet consolidation `-125` and the skills reference `-126`.
- `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_ALT-SYNC-20261114-130.md`: `ALT-INDEX-20261114-023` to `ALT-SYNC-20261114-130`. Covers CAP 121 and the "Automaton Targets Valdemar" export (SYNC127), the chess-siege owner rulings (SYNC128–129, including the new `07a` §25 on proportionate consent), and the Present-line fix (SYNC130).

Checkpoints `ALT-CP-20261113-051` and `-052` are historical, not resume points. No siege decisions remain open.

## ALT-CP-20261114-053 — Chess siege about to begin (historical, not a resume point)
**Status:** MERGED by `ALT-SYNC-20261114-127`. Endpoint: `TX-ASC-20261114-025` msg 0014. Superseded by `ALT-CP-20261115-054`.

## ALT-SYNC-20261114-131 — Adam Thayne character entry (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner report in chat (2026-11-14): the loader returned `PARTICIPANTS_UNRESOLVED` because it could not resolve **Adam** (nor "Adam Thayne"); Adam had no Character Bible entry. Added `01` entry **Adam Thayne** (**Adam**), Caleb and Maja's son, about 15–16, and marked the old "child's sex not stated" line superseded. **Rule:** anyone named on a `**Present:**` line must have a bold-name entry in `01` (or a character sheet) first.
**Targets:** `01`, `11` (plus a rotation of SYNC127–130 to keep the startup core under budget). Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-132 — Startup core slimmed; dense-notation pilot (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner request in chat (2026-11-14): reduce the `[[start]]` core set; pilot the dense-notation rule on `07` Part B.
- **`00_CURRENT_STATE.md`:** the Academy names table, Commitments, Open threads and maintenance boundaries moved verbatim to `reference/Current_State_Background.md` (on demand). The naming ruling and "Umby" stay. Header, memory state and Resume instruction are unchanged.
- **`07`:** the file preamble and the Part A concept catalogue moved verbatim to `07b`; the Part A divergence rule stays. **Pilot:** B.1 rules 1–21 rewritten in dense notation; prose original verbatim in `07b` and controls on any doubt. 10,260 -> 9,155 bytes (−11%).
- **Ledger:** the CP031, SYNC081 and SYNC082 bodies reduced to status stubs (verbatim in the `-130` archive). Carries the SYNC131 tidy commit that missed PR #105.
**Targets:** `00`, `07`, `07b`, `11`, new `reference/Current_State_Background.md`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-133 — Voice-block pilot (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner request in chat (2026-11-14): make character retrieval consistent and less prone to drift; pilot on Valdemar, Umbra and Villy.
- New `character_sheets/00_VOICE_BLOCKS.md`, the canonical voice per character: identity and address, register, rhythm, lexicon±, never-locks, contrast pairs, shifts, and 3 verbatim exemplars each, all checked against their cited messages. It folds in the owner corrections from `08`.
- Each of the three sheets has a "Settled portrait — read first" at the top pointing to the block. Its dated history stays below and yields to the portrait.
- New `07a` §26 sets when to load the blocks. The character-sheets index points to the file.
**Targets:** `07a`, `11`, the three sheets, the character-sheets index, the new voice file. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-134 — Voice blocks extended to the main group (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner in chat (2026-11-14): extend the voice-block pilot to the rest of the main group.
- `character_sheets/00_VOICE_BLOCKS.md` gains blocks for Phill, Jake, Caleb, Artemis, Mira, Art, Eve, Aeon, Miranda and Arnold.
  - Phill's block covers only assistant-authored connective lines (he stays player-controlled).
  - Arnold has no on-page dialogue, so his block uses book canon and has no exemplars (do not invent any).
- All 36 exemplars in the file are verbatim and checked character-for-character against their cited message. Transcript-wide numbering is used for multi-shard packages.
- Each of the ten sheets has a "Settled portrait — read first" pointing to its block. The character-sheets index lists the coverage.
**Targets:** the voice file, ten current sheets, the character-sheets index, `11`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-135 — Voice blocks: nuance pass and owner rulings (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner in chat (2026-11-14): "you have lost a lot of nuance for the characters", with specific rulings (`08`).
- New `dynamics` field: how each voice changes with specific people and settings (public vs private, rank, family, intimacy). It is filled for 12 blocks; Arnold has too little on record.
- Owner rulings applied: Umbra 🌑; Phill's half-sarcastic "Beloved Patron" and "Clocky" for Aeon; Caleb defers to Umbra in public and official settings and is casual in private, and is more open and joking with Phill; Art's private deferential/submissive roleplay dynamic with Phill. The scene-specific siege line was removed from Caleb's block.
- Format rule added: only invariant traits go in a block.
**Targets:** the voice file, the Umbra, Caleb and Art sheets, `08`, `11`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-136 — Voice blocks: relationships among Phill's partners (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner in chat (2026-11-14): "You missed most of the relationships between my girlfriends."
- New "Shared dynamics: Phill's partners" section: no hierarchy; independent partners, not a bundle; jealousy as information, not authority; friendships that don't route through Phill; engagement-disclosure status (Art and Novi not yet told); Novi as family.
- Per-pair dynamics added from `03` to the Mira, Art, Artemis, Eve, Umbra and Phill blocks:
  - Mira–Artemis: best friends, former teacher.
  - Mira–Art: "Something ours", the private "Trouble"/"Thorn" names (Phill excluded), their own chat.
  - Mira–Eve: "Relocated".
  - Art–Artemis: revenge team.
  - Umbra's debts to Mira and Art, and her stance on Phill's other partners.
  - Artemis–Phill: "Lu"/"my Beren".
  - Eve: "Hello, trouble".
**Targets:** the voice file, `11`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-SYNC-20261114-137 — Voice blocks for the recurring cast (no story change)
**Status:** PARTIAL (maintenance merged; older items remain). **Source:** owner in chat (2026-11-14): "Add more characters"; "Villy's wife and daughter are important additions."
- Twelve new blocks with dynamics:
  - **Saelira and Aven** in the most detail: relationships with Villy, each other, Phill, Mira, Eve and Jake; Aven as a gifted ten-year-old, not a miniature adult; their death cause is not established and must not be invented.
  - Also Novi, Minaga, Morenaga, Wyrmgod, Viridia, Runa, Eirik, Maja, Adam and Steve.
- All 69 exemplars in the file are verbatim and checked against their cited messages. Saelira 🪴 and Aven ⚙️ are reserved icons per `01`.
- Minaga, Morenaga and Wyrmgod sheets gain settled portraits. The Academy cast (Vale, Tavian, Liora, Tessa, Lysa, Seris, Teren) is not yet covered.
**Targets:** the voice file, three sheets, the character-sheets index, `11`. Checkpoint `ALT-CP-20261114-053` retained; next checkpoint sequence `054`.

## ALT-INDEX-20261115-024 — "Pathweave Status Update": the chess siege, the ankle goblin, Phill's models
**Status:** MERGED by `ALT-SYNC-20261115-138`.
**Source:** owner export 2026-11-15T03:33Z (`TX-ASC-20261115-001`–`-005`, 194 msgs, 5 parts) and its 2-msg follow-up at 03:38Z (`-006`, appended at the owner's request); callbacks 237–241. **Overlap:** none. The export continues from `TX-ASC-20261114-025` msg 0014; `-006` continues `-005` 0029. **Export losses:** `-002` 0010–0012 (moves 30–32, the officer barrage) and the reply to `-004` 0020. They are recorded, not reconstructed.
- [owner OOC] Automate play (`-001`). Voice blocks were merged; regrounded on `cd67c0a` (`-001`). Keep replies short (`-001` 0029). The FEN before move 32 (`-002`). 34. Qg4+ was check (`-002`). The severed shadow can't be touched but delivers force (`-003`). Lord Vile reference, `ae2fa45` (`-004` 0018–0022). Armour images not captured (`-004` 0023–0024). **Umbra calls only Phill darling/love** (`-004` 0037). Umbra's description was wrong (`-005` 0016).
- [index] `FIGHT-ASC-0214`–`0216`; `EXP-ASC-0196`–`0199`; `EXP-ASC-0195` closed with the game result.

## ALT-CP-20261115-054 — After the siege: shadows train Valdemar; Phill's models
**Status:** MERGED by `ALT-SYNC-20261115-138`. Endpoint: `TX-ASC-20261115-006` msg 0002, the chess lounge in Phill's private facility. **The only resume point.**

## ALT-SYNC-20261115-138 — "Pathweave Status Update" exports
**Status:** PARTIAL (merged; older items remain). **Targets:**
- **Canon:** `00_CURRENT_STATE.md`, `03`, `04`, `05`, `07b`, `08`.
- **Character files:** `character_sheets/00_VOICE_BLOCKS.md` (Umbra: darling/love only for Phill), and the Umbra (stale 🌙 fixed to 🌑), Phill, Valdemar, Caleb and Villy current sheets.
- **Callbacks** `237`–`241`.
- **Indexes:** repo `reference/FIGHT_INDEX.md` (`0214`–`0216`) and `reference/EXPERIMENT_INDEX.md` (`0196`–`0199`, `0195` updated), with their lists.
- **Packages:** `transcripts/packages.yaml` (6 packages done).

New checkpoint `ALT-CP-20261115-054`; next checkpoint sequence `055`.
**Still open:** as `ALT-SYNC-20261114-127`, plus Umbra's spar against her models, Valdemar's ongoing training, and storing the armour images if they're re-uploaded. Semantic-index backlog: zero.


## ALT-CP-20261115-055 / ALT-CANON-20261115-139 — owner-authorized complete noncanon scene import
**Status:** **PROMOTED** by explicit owner instruction `((Promote the entire sequence as one continuous canon event))`. The previous `TX-ASC-20261115-006` msg 0002 endpoint is historical. New saved endpoint: Umbra's joking `Deal. No take-backs` after Phill wants both an imaginary kill and its paperwork in the same lounge; no additional story turn played.
**Canon facts:** scoped private Shadow Umbra comparison; voluntary one-way memory share to real Umbra of sudden historical breakup after ~30 minutes' parent conversation, with years of loving partnership and future plans; fear of losing love unexpectedly; ethical possibility of looking 10/100/1,000 years forward with `[Precognative Analysis]`, **not executed**, Umbra **not consenting yet**; near-surrender to Arthur in the past, **not a current intent**; evolved Bloodline's bounded untested reinforcement of sense-of-self under severe distress, **no System award/stats**; affectionate mutual choice, private squeak, fictitious fiancée complaints department and joking kill/paperwork division. Exact personally disclosed material remains private to Phill/Umbra; model and bystanders gain nothing automatically.
**Updated targets:** `00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `07b_Mechanics_Reference.md`, `character_sheets/current/Umbra_Character_Sheet.md`, `reference/2026-11-15_Shadow_Model_Trust_And_Fiancee_Promotion.md`, and shared noncanon archive gap marker.
**Unresolved source gap:** `GAP-NONCANON-20261115-001`: the full literal sandbox export is missing. This promotion is an owner-approved **canon event record, not word-for-word transcript recovery**. Pre-existing PENDING maintenance/coverage entries are unchanged.
