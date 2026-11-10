# Umbra chronology — fact-level historical reconciliation (NOT CANON)

> This is a **read-only, non-authoritative migration review** of the pinned 10 November 2026 source snapshot. The current GitHub `main` files and PENDING ledger always win. Source passages remain byte-preserved, and this document is **not** a new source of roleplay facts.

This stage reviewed **10 specific historical transitions**, with **25 exact evidence anchors**. It also accounts for all **76 original top-level sections containing a literal Umbra match** (39 Character Bible, 37 Relationship Map). Of those, 15 contain one or more cited transition anchors; the other 61 have not yet received claim-level transition review. **All 76 still require full-section reconciliation**, since these original sections often mix characters, mechanics and knowledge restrictions.

## Reconciled facts — provisional, source-backed

| Review ID | Scoped historical handling | Draft claims |
|---|---|---|
| REL-001 | 11 Oct: not-yet partners → 17 Oct: mutual romantic partners → 9 Nov: engaged, not married. The early line was true then, not a current relationship label. | UMB-003, UMB-009 |
| REL-002 | Initial accepted proposal had no ring; the ring was made afterward. Corridor-to-Phill functionality is **untested**. No invented wedding, ceremony or System-bond mechanism. | UMB-003, UMB-006 |
| REL-003 | Disclosure plan → Mira told → Eve told. At the frozen save-state, Art, Artemis and Novi were still to be told. Knowledge remains participant-specific. | UMB-019 |
| REL-004 | October combat-memory unsealing happened; an Academy combat-memory restriction was subsequently reinstated on 8 November. No additional Phill and no automatic sealed-experience knowledge. | UMB-007, UMB-008 |
| REL-005 | Shadow Adviser: personal advisory designation, **not** Court command authority or unrestricted access. | UMB-016, UMB-020 |
| REL-006 | Umbra's Chosen possibility remains conditional: **no** accepted offer, Chosen or Blessing. | UMB-015 |
| REL-007 | Novi's original Umbra-derived perspective is historical; later stable independence and chosen parenthood govern current personhood. | UMB-017 |
| REL-008 | Operational Review Associate: proposed trial → approval **in principle**, with terms still to be drafted; no final signed appointment inferred. | UMB-016, UMB-020 |
| REL-009 | The unplanned future-home vision does **not** decide future children; both must genuinely want them. | UMB-005 |
| REL-010 | Engagement does not remove Umbra's agency, Court duties or Phill's other relationships, and does not create a hierarchy. | UMB-010, UMB-011 |

These are fact-level interpretations of exact cited passages, **not** wholesale "MERGED" or "resolved" classifications of their containing `ALT-SYNC` sections. A true later scene, new correction or PENDING ledger entry can supersede an individual provisional reading. Any ambiguity remains open.

## Explicit unresolved work

- Reconcile the **61 remaining matched source sections** at claim/paragraph level, including incidental references and mixed-topic addenda. The 15 cited sections also need full content accounting before authority migration.
- Inspect the source transcripts where consent, exact dialogue, knowledge visibility, timing, professional agreements or contradictions are disputed; derived canon prose is insufficient for forensic literal wording.
- Re-ground from live `main` at cutover time; this static source snapshot is anchored to Git blobs and cannot automatically absorb newly saved stories.
- Review the selected-branch ledger's **PENDING/PARTIAL coverage repairs**; don't silently mark any as MERGED or reconstruct literal gaps.
- Only after that: design the active-manifest ownership, update the numbered authority entrypoints plus startup/sync validators atomically, and test ROOT/ASCENDANT isolation.

## Audit and commands

The machine inventory is [HISTORY_TRANSITIONS.json](HISTORY_TRANSITIONS.json). Its source-section coverage records all 76 matching sections, their source spans, preview parts and any individual fact transitions cited. Every entry retains `full_section_reconciliation: still_pending`.

```bash
python3 control/tools/validate_umbra_history_review.py
python3 control/tools/test_validate_umbra_history_review.py
```

These tests confirm *source fidelity, coverage, review flags and routing integrity*; they do not certify that all historical facts have been semantically reconciled. The [Umbra persona](PERSONA_DRAFT.md), [relationship draft](RELATIONSHIP_DRAFT.md) and [provisional claims](claims.json) remain non-authoritative, too.

## Paragraph-level extension

The [follow-up historical casebook](FOLLOWUP_REVIEW.md) adds 15 new provisional case reviews with exact anchors. The original 61 untargeted sections now have 19 with specific anchored reviews and 42 still untargeted; **no whole section is closed**.

The [source-exact paragraph excerpt index](../../../umbra_passages/README.md) complements this review with 17 small files and explicit routes for all 214 paragraphs inside the 76 literal-Umbra sections. It does not resolve the 61 sections without targeted transition analysis, or any full-section coverage obligation.

## Source-first triage extension

The [first-pass triage record](FIRST_PASS_TRIAGE.md) adds scoped source findings for the last 42 literal-Umbra sections, covering all 76 with at least one finding. No whole section is resolved or activated.
