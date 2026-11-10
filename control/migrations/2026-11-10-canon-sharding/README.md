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
