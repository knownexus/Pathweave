# Umbra first-pass source review — NOT CANON

**Engineering-only proposal.** Source mentions do not establish current character knowledge, new mechanics or a changed relationship. Live main and the established authority hierarchy remain controlling.

## Coverage

| Stage | Original sections with at least one scoped finding |
|---|---:|
| First 10 historical transitions (25 anchors) | 15 |
| 15 follow-up cases (32 anchors) | +19 distinct |
| This review: 42 exact-source triage cards | +42 |
| **First-pass section coverage** | **76 / 76** |
| **Fully semantically reconciled sections** | **0** |

39 Character Bible and 37 Relationship Map sections are in scope. The new records do not assert that every paragraph is semantically reconciled; every original section remains pending, and the repository-wide 116 mixed-topic candidate ownership reviews remain unchanged.

## Findings that matter for future migration

- **Outdated archive claim:** the historical Minor Characters Gauntlet write-up says Umbra was "Not seen again." Later canon repeatedly features her. Preserve the old passage as source evidence, but never import its last-seen claim as current character status.
- **Knowledge compartments:** specific audiences learned of phasing armour, Nightmare Domain effects, Odyssey Suit testing, Art under the Nessa cover, and private Vex messages at different times. Do not grant a character all the assistant's knowledge.
- **Dated memory states:** earlier undercover ignorance, later restoration, and renewed combat-memory restriction must stay date-scoped, not flattened into one permanent state.
- **Consent and formal appointments:** individual private scenes and a professional discussion do not create universal consent, signed Court contracts, employment, procurement or an active Arbiter office.
- **Cross-subject content:** Caleb/Maja family details, Eve's business constraints, Minaga history and other incidental mentions need their own authoritative homes, not automatic absorption into Umbra's character sheet.
- **Owner-corrected presentation:** personal nicknames, speaking terms and appearance remain explicitly attributed.

## Evidence and safeguards

[Machine review cards](REMAINING_SECTIONS_TRIAGE.json) provide 42 records with exact original path, source Git blob SHA, top-level section, Unicode code-point span and quoted evidence, an inactive candidate owner, and a narrow interpretation. Each record requires later review before activation, and every containing original section remains marked "still_pending".

These extend the [historical transitions](HISTORY_REVIEW.md) and [follow-up casebook](FOLLOWUP_REVIEW.md), without rewriting their evidence or changing the original numbered canon.

Local validation commands:
- python3 control/tools/validate_umbra_remaining_triage.py
- python3 control/tools/test_validate_umbra_remaining_triage.py

The checks verify no-loss coverage and exact source fidelity; they **do not** certify full semantic truth, transcript completeness, or readiness to promote authority.
