# Umbra historical follow-up — NOT CANON

> **Preview-only factual review proposals.** This is not a live character sheet, a substitute for the numbered Character Bible or Relationship Map, or permission to update relationship/character knowledge. The source texts, live main, active state and ledger remain authoritative.

## Current review accounting

| Measure | Count |
|---|---:|
| Earlier source sections with at least one targeted historical transition | 15 |
| Sections previously without targeted reviews | 61 |
| Newly targeted by this follow-up | 19 |
| Still without any targeted historical review | 42 |
| Total sections with at least one targeted review | 34 of 76 |
| New provisional cases | 15 |
| Exact additional source quotation anchors | 32 |
| Sections fully reconciled | **0** |

All 76 sections still require a complete semantic accounting. The earlier 116-section mixed-topic authority-ownership review queue also remains open.

## New candidate conclusions — claim-level only

| Case | Scoped subject | Migration safeguard |
|---|---|---|
| UHR-011 | Ordinary Second-Era childhood | Don't invent a single revenge catalyst |
| UHR-012 | Earlier partner Saelis | Respect lived history, not a comparison ladder |
| UHR-013 | Why the Court was established | Institution-building, knowledge, obligations |
| UHR-014 | Court and Realm versus selfhood | Neither fame nor love eliminates autonomy |
| UHR-015 | Assassination training standards | Standards without favouritism or uncontrolled harm |
| UHR-016 | Tessa's private feelings | Phill has not learned her private feelings |
| UHR-017 | Owlbra cover | Trainees witnessing the owl do not know Umbra's identity |
| UHR-018 | Proposed Office of the Arbiter | Proposed governance is not an operating office |
| UHR-019 | Shadow crescent and Sable | Don't collapse separate chosen signs and companion |
| UHR-020 | Who learned family relationships | Audiences are specific; no automatic group knowledge |
| UHR-021 | Academy Vex access | Cover contacts do not reveal real identities or Nessa |
| UHR-022 | Personal and private disclosures | Consent and access remain narrowly scoped |
| UHR-023 | Poison-garden designs | A plan is not proof the physical garden was built |
| UHR-024 | Assassin employment conversation | Suitability consideration was not an appointment |
| UHR-025 | Independent leisure and curiosities | No new hobby has been chosen for Umbra |

The evidence in [FOLLOWUP_REVIEW.json](FOLLOWUP_REVIEW.json) includes original document Git blob identifiers, top-level source section IDs, exact Unicode code-point offsets and exact quotations. The machine review queue also lists the original excerpt-manifest paragraph IDs and selection status for every one of the 61 previously untargeted sections.

## Priority labels are not canon

Keyword-only labels `P1_identity_knowledge`, `P2_boundary_commitment` and `P3_portrayal_incidental` indicate where to inspect first, not a confidence score or diagnosis. Some large mixed-topic sections may be ranked P1 because they simply mention privacy or knowledge somewhere. A quoted fact in a multi-topic section does not clear all other content from that section.

The review intentionally distinguishes independent personhood (Novi), Academy covers (Jake/Vi/Charlie/Eli/Nessa), character knowledge, private DM visibility, Court professional authority, consent, and historical timing. Treat uncertain or unspoken details as **unresolved**, not inferred.

## Checks

```bash
python3 control/tools/validate_umbra_followup_review.py
python3 control/tools/test_validate_umbra_followup_review.py
```

These checks verify structural provenance and no-loss routing, not the correctness of every human semantic reading. Re-ground against the current live `main`, current state, PENDING ledger and exact transcript when preparing actual canon edits.

## First-pass triage status

The [remaining-section casebook](FIRST_PASS_TRIAGE.md) now contains one narrow source-backed finding for each of the 42 earlier untargeted sections. All complete source-section reviews remain pending.
