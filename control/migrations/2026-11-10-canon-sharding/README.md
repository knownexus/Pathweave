# Canon-sharding engineering preview — ASCENDANT

**Status: preview-only. No authoritative canon promotion.**

The live story still uses `main` and the existing numbered files. This directory contains exact source fragments, indexes and validation tools for a future, explicitly gated migration.

| Domain | Original source | Preview index | Exact sections | Fragments |
|---|---|---|---:|---:|
| Character Bible | `canons/ASCENDANT/01_Character_Bible.md` | [Character Bible](character_bible_preview/INDEX.md) | 75 | 38 |
| Relationship Map | `canons/ASCENDANT/03_Relationship_Map.md` | [Relationship Map](relationship_map_preview/INDEX.md) | 81 | 38 |
| World Glossary | `canons/ASCENDANT/10_World_Glossary.md` | [World Glossary](glossary_preview/INDEX.md) | 35 | 9 |

See the [Umbra portrayal/relationship source-anchored pilot](normalization/pilots/umbra/README.md), and [proposed per-section ownership and reconciliation queue](normalization/README.md) and [Subject and relationship candidate routes](subject_routes/README.md) for cross-document references.

See [PLAN.md](PLAN.md), [INVENTORY.md](INVENTORY.md), and [AUTHORITY_SHARD_PROTOCOL.md](AUTHORITY_SHARD_PROTOCOL.md).

Validation: `python3 control/tools/validate_canon_shard_previews.py validate` plus the glossary's `python3 control/tools/preview_shard_routes.py validate`.

**Preservation and authority:** All preview shards are copied *without changing any original bytes*. The original files remain the only canon authorities. The migration must rebase and reconcile later `main` changes before an eventual cutover. Private character knowledge and relationship boundaries are not inferred by a shared filename.

## Umbra paragraph-source preview

[17 small exact-text files with 214 original-paragraph routes](umbra_passages/README.md). This passage-excerpt layer includes 110 candidate paragraphs, with 104 original-source-only paragraphs still explicitly indexed. It is a non-authoritative engineering aid, not a replacement for the numbered canon.

## Historical reconciliation — follow-up

[Umbra's second fact-level historical review](normalization/pilots/umbra/FOLLOWUP_REVIEW.md) links 15 additional candidates to 32 exact source quotations and maintains the 61-section review queue. All candidate claims and full sections remain explicitly non-authoritative/pending review.

## Completed first-pass source triage

[Umbra first-pass triage](normalization/pilots/umbra/FIRST_PASS_TRIAGE.md) has exact-source scoped findings for all 76 literal-Umbra top-level source sections. None has been fully reconciled.

## Cross-document mixed-topic source routing

[Exact source-unit index of 116 review sections](normalization/owner_units/README.md): 1,667 units in 21 review-sized parts, 94 conservative ownership hints, every section still pending. [Live-main rebase blocker](normalization/owner_units/BASELINE_DRIFT.md).

## Newer-main append-only source overlay

[Four exact delta shards and versioned 154-path drift inventory](main_delta_overlay/README.md), pinned to the observed newer main revision. Reconstructs appended source text but does **not** reconcile stat, state, ledger or activate authority.

## Pinned newer-main review units (Phase 3c)

The [read-only newer-main append-unit router](../../../tools/route_newer_main_append_units.py) derives **70 exact, contiguous review units** from the 11 newly appended headings (three domains; 16,848 Unicode code points) already protected by `main_delta_overlay/manifest.json`. It adds no new source copies and introduces no active authority. Root-level bullets are simple text boundaries; labels are literal syntax, not identity, ownership, consent or knowledge claims. The prefix/header material is also routed, including text spanning two physical preview parts.

```bash
python3 control/tools/route_newer_main_append_units.py validate
python3 control/tools/route_newer_main_append_units.py stats
python3 control/tools/route_newer_main_append_units.py find "Uncle Jake" --domain relationship_map
python3 control/tools/test_route_newer_main_append_units.py
```

Each result carries its original numbered-source Unicode offsets, precise smaller-part offsets and a `preview_only`/reconciliation-required gate. Literal hits can include historical or superseded facts; live `main`, current state, higher authority and PENDING ledger still govern every story use. This routing step does **not** resolve the nonappend stat, state, ledger or mechanics blockers, and is not a freshness check for future `main` changes.
