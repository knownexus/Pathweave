# ALT Changelog — 2026-10-10 Latest Chat / Transcript / Vex Inc Maintenance

## Request
Incorporate the latest already-synced ALT chat into transcript provenance; update affected character/skill references; prevent recurrence of explicitly corrected assistant deviations; create an organized Vex Inc reference folder containing positions, responsibilities, documents, contracts, charter and compensation.

Constraint from Phill: genuinely new rule changes, canon overrides or retcons require confirmation before application. Corrections that merely restore existing authoritative rules/facts after assistant drift are not to be misclassified as new retcons.

## Transcript / provenance
- Verified the exact three supplied clean Markdown transcript files covering turns `0000–1184` and recorded each filename, byte size and SHA-256 in `transcript_archive/source_imports/2026-10-10/README_CONTROL_EXPERIMENT_TRANSCRIPT_SOURCE.md`.
- Proved exact CP009 start boundary (`Then let's go` → `[[start]]` → Aeon `Control first`).
- Turn 0928 contains the visible CP010 sync.
- Turn 1184 exactly matches CP011 current endpoint.
- Resolved provenance repairs `ALT-COVERAGE-REPAIR-20261009-003` and `ALT-COVERAGE-REPAIR-20261010-004` using the exact ordered supplied source.
- Kept repairs `ALT-COVERAGE-REPAIR-20261007-001` and `ALT-COVERAGE-REPAIR-20261007-002` PENDING; the new source does not contain the missing earlier CP008→CP009 material/adjacency evidence.
- Rotated the full pre-repair active ledger intact to `ledger_archive/11_LIVE_SESSION_LEDGER_THROUGH_CP011_PRE_SOURCE_REPAIR.md`, then created a concise active ledger recording the verified resolutions.
- Updated current-state metadata pending coverage count from 4 to 2 without advancing the story.

### Repository-payload integrity note
A first attempt to mirror the complete 2.27 MB transcript payload into GitHub as one compressed blob failed the post-write size/integrity check. The truncated blob was deleted immediately. The repository therefore **does not claim that the entire literal body is currently mirrored internally**; it holds the verified source receipt/hashes and chronology proof, while the exact supplied Project files remain the source evidence used in this audit.

A repo-ready ZIP containing the three exact supplied source files was generated for direct/manual repository upload. The GitHub connector's large-payload path was not trusted after the failed integrity check.

## Deviation safeguards — existing rules/facts, not new retcons
Consolidated at `character_sheets/00_DEVIATION_SAFEGUARDS.md`:
1. `-name:` means Phill → recipient; Vex DMs/groups are private to participants unless shared.
2. OOC/meta limitations stay OOC and never become character knowledge/dialogue.
3. Art is female/she-her.
4. Villy does not freely expose protected Bloodline/private-memory information to uninformed characters.
5. Jake is canonically an exceptional alchemist.
6. Phill's Vex icon is 🦊.

No new rule/canon override was introduced to implement these safeguards.

## Character references
Current mirrors were added/updated under `character_sheets/current/` for every character/person-like entity in the supplied latest source that received a supported persistent change requiring live-reference currentization:
- Phill
- Villy
- Jake
- Aeon
- Eve/Nevermore
- Goddess Artemis
- Art
- Mira
- Minaga
- Valdemar
- Morenaga/Manynaga
- Wyrmgod
- the conscious System entity encountered during Vex Inc formation

`character_sheets/00_Character_Sheets_INDEX.md` routes live use to these mirrors first while retaining the old long-form sheets for deeper historical portrayal. Characters without a new current mirror did not receive a supported persistent change in this source requiring one; their existing higher-authority/base material remains in force.

## Skill references
Created subordinate `skill_sheets/` fast-reference layer:
- `00_SKILL_SHEETS_INDEX.md`
- `Phill_Current_Mechanics.md`
- `Phill_Transcendences_and_Core_Path_Skills.md`
- `Phill_Cognitive_Architecture.md`

File 02/02b remain authoritative. The skill layer records 9 confirmed Transcendences, 1,024 stable cognitive threads, `[Cuddlebound]`, `[Stride Through Cause and Connection]`, current causal/temporal constraints and cognitive-model safeguards without recalculating mechanics.

## Vex Inc dossier
Created `canons/ALT/vex_inc/`:
- `00_VEX_INC_INDEX.md`
- `01_FOUNDATIONAL_CHARTER.md`
- `02_BOARD_AND_GOVERNANCE.md`
- `03_EXECUTIVE_POSITIONS_AND_RESPONSIBILITIES.md`
- `04_COMPENSATION_AND_OWNERSHIP.md`
- `05_SIGNED_CONTRACTS_AND_ROLE_TERMS.md`
- `06_DOCUMENT_SUITE_AND_POLICIES.md`
- `07_DIVISIONS_BRAND_AND_IP.md`
- `08_OPEN_CORPORATE_ITEMS.md`
- `09_SOURCE_MAP.md`

The dossier preserves established structures/terms and explicitly labels unseen portions of Phill's approximately 360,530-page in-world documentation as not captured rather than inventing verbatim bodies.

## Router / discoverability
Updated `control/branch_registry.yaml` ALT entry with:
- character-sheets reference index;
- skill-sheets index;
- Vex Inc dossier index;
- verified 2026-10-10 transcript-source receipt under `verified_external_source_receipts` rather than falsely listing a truncated blob as a literal repository source.

## Canon impact
- Story endpoint unchanged.
- No MAIN story canon changes.
- No newly inferred System progression.
- No unconfirmed new rule, canon override or retcon applied.
- This pass repairs source provenance and currentizes reference layers around already-merged ALT canon while explicitly preserving the distinction between verified external exact source and repository-resident transcript payload.