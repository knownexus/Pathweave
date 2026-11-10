# Character Bible / Relationship Map ownership staging

**Status: INACTIVE PROPOSAL, NOT CANON.** The numbered original files on live `main` remain authoritative. This file only documents how their original sections might eventually migrate into a subject-oriented layout.

## Exact source accounting

| Domain | Original sections | Candidate exact extractions | Explicit reconciliation queue | Entrypoint sections |
|---|---:|---:|---:|---:|
| Character Bible (`01`) | 75 | 20 | 54 | 1 |
| Relationship Map (`03`) | 81 | 18 | 62 | 1 |
| **Total** | **156** | **38** | **116** | **2** |

**38 exact candidates** are obvious single-subject or single-relationship headings, not 38 fully currentised, contradiction-free canon records. **116 review items** include the dated `ALT-SYNC` blocks that overlap characters and relationships, and some ambiguous group/identity material. Nothing is dropped.

## Safeguards

- All source sections are assigned exactly once; every route includes original source section ID, heading, code-point span, source file and lossless preview shard indices.
- Files 01 and 03 retain their original Git blob SHA and content; this inventory has `authority_mode: preview_only`.
- Reconciliation is mandatory for `ALT-SYNC` sections. The absence of a precise owner is deliberate, not a guessed destination.
- No candidate can activate without further review; `can_activate_without_review` must stay `false` everywhere.
- A character's current knowledge, permissions, roles or relationship status must be determined from the authority hierarchy and PENDING ledger, never from a heading or textual co-mention.

Machine proposal: [ownership.json](ownership.json).

## Check

```bash
python3 control/tools/validate_authority_ownership_preview.py
python3 control/tools/test_validate_authority_ownership_preview.py
```

The next phase should produce one **verified reconciled portrayal/relationship subject** with complete source provenance and no altered mechanics, then use it to test the proposed active manifest and synchronicity of updates.

## First subject-level working draft

[Umbra / Phill–Umbra pilot](pilots/umbra/README.md) — two small, non-authoritative reading views with 20 provisional claims, 44 exact source anchors and an enforced manual-review gate. This is an incremental reconciliation rehearsal, **not** permission to close the 116 ambiguous source-section reviews.

## Historical fact-level review

[Umbra history review](pilots/umbra/HISTORY_REVIEW.md): 10 scoped historical transitions anchored to 25 exact source quotes. The review accounts for 76 original sections mentioning Umbra; 15 contain cited transition facts and 61 are not yet fact-level reviewed. All 76 remain open for full-section reconciliation; the broader 116 mixed-topic section queue is unchanged.

## Paragraph-level evidence routing

[Umbra paragraph-excerpt preview](../umbra_passages/README.md) now maps 214 original paragraphs within the 76 candidate source sections. Of these, 110 exact passages are copied into 17 small files and 104 are left in their originals with explicit locators. Neither those extracted passages nor the source-section inventory can be marked reconciled merely because they have retrieval routes.

## Second Umbra historical review pass

[Follow-up casebook and remaining 61-section queue](pilots/umbra/FOLLOWUP_REVIEW.md): 15 new candidate cases grounded in 32 exact quotations; 19 newly targeted sections, 42 untargeted. This does not close a whole source section or any broader ownership item.

## Umbra first-pass coverage

[76/76 scoped section review findings](pilots/umbra/FIRST_PASS_TRIAGE.md) are source-anchored, but all 76 complete semantic reviews remain pending and the wider 116-section ownership queue is unchanged.

## Mixed-topic source owner-unit review

[Owner-unit queue](owner_units/README.md) splits all 116 unresolved Character Bible and Relationship Map sections into 1,667 exact ranges, with 94 candidate-only labelled routes. [Baseline drift](owner_units/BASELINE_DRIFT.md) must be reconciled before promoting frozen previews.
