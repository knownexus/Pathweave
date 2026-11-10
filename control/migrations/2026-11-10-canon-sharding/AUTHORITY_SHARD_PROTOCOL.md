# Authority-shard routing protocol — proposed, inactive

**Work branch:** `work/canon-sharding-2026-11-10`. **Status:** design and verification rehearsal only. This document **does not activate** shards or override any live `main` authority.

## Authority ownership and tiers

1. `control/branch_registry.yaml` is the only story-canon selector. Git feature branches are engineering workspaces, not new story canons.
2. Each numbered existing authority file remains its authoritative entrypoint until a separately validated, atomic cutover commit explicitly declares shard ownership. The current live files are not replaced by this migration preview.
3. When active later, a numbered entrypoint must identify itself as an **authority index**, identify the canonical manifest, and link the complete shard set for its exact tier. Its canonical shards inherit the **same tier** as the original authority file—not the tier of mirrors. For mixed or conflicting content, apply existing 00b priorities; PENDING ledger entries override only the exact facts changed.
4. Existing `character_sheets/`, `skill_sheets/`, reference dossiers, callbacks, transcript indexes and original chapters remain mirrors/evidence. A shard is not allowed to silently alter a stat, roleplay boundary, relationship, retcon, or transcript quote.
5. `ROOT` and `ASCENDANT` have independent namespaces. No unrequested cross-canon promotion or hidden knowledge leakage.
6. Old source bytes and provenance remain available via frozen records and Git SHA/line or section links. The migration must account for every original section, including contradictory, outdated, or partially sourced additions.

## Proposed active-manifest contract (NOT YET IMPLEMENTED)

Once the pilot passes review, add a per-canon machine manifest to `<canon-path>/authority/manifest.json`:

- `schema_version: 1`, `canon`, `status: active`, `authority_ref: main`, and `routing_version`.
- `domains[]`: stable `domain_id`, numbered `entrypoint`, existing hierarchy `priority`, explicit `coverage` and `shards[]`.
- Each `shard`: immutable stable ID, canonical repository-relative path inside its canon, description/topics/aliases, currentness and applicable authority tier, content SHA, provenance locator, section identifiers, and optional redirects for retired IDs.
- A domain index must list **every** shard; a reverse route from a source section must resolve to exactly one authoritative home (or one explicit unresolved conflict record).
- A `PENDING` ledger entry is not displaced by a migrated source. A `MERGED` entry must map to the updated domain's authoritative shard before being marked MERGED.
- Active manifests require validated path confinement, unique shard IDs, nonmissing paths, no broken redirects, and a fail-closed startup check against the pinned live-main SHA.

Until an activation commit changes the numbered entrypoints, the manifest schema above is a *proposal*, not a usable runtime authority API.

## Preview manifest schema (IMPLEMENTED)

The glossary rehearsal uses:
`control/migrations/2026-11-10-canon-sharding/glossary_preview/manifest.json`.

- `authority_mode: preview_only`; exact existing `source_path` and `source_blob_sha`; ordered contiguous `parts` containing byte-identical source spans.
- `heading_routes[]` with stable section IDs, original heading, exact source offsets, part number and exact part-local offsets. The `000` section is the preamble.
- Headings are lookup *hints*, not a comprehensive entity index; dated `ALT-SYNC` sections must eventually be normalised by subject, preserving original provenance.
- The preview helper rejects unsafe paths, wrong canon/mode, stale sources, missing pieces, source/shard mismatch, bad offsets, or broken route coverage.
- Lookup results explicitly state `authority_mode: preview_only` and must never be used as live RP canon.

Local checks:
```bash
python3 control/tools/preview_shard_routes.py validate
python3 control/tools/preview_shard_routes.py lookup Places
python3 -m unittest discover -s control/tools -p 'test_preview_shard_routes.py'
python3 .github/scripts/validate_pathweave.py
```

## Additional preview domains (IMPLEMENTED)

The same strictly non-authoritative framing now covers:
- `character_bible_preview/manifest.json`: 38 exact fragments, 75 source sections. A character's original `##` section may span multiple fragments; the manifest returns **all** required `part_indices`.
- `relationship_map_preview/manifest.json`: 38 exact fragments, 81 source sections. Original relationship/identity locks are retained without rewriting or reinterpretation.

Both are validated by `control/tools/validate_canon_shard_previews.py` and checked in the existing repository validation workflow; the feature branch additionally triggers that workflow. Heading lookup is precise. The additional literal mention search finds terms inside dated source sections but **is not semantic matching, current-fact confirmation, or evidence of a character's knowledge**.

```bash
python3 control/tools/validate_canon_shard_previews.py validate
python3 control/tools/validate_canon_shard_previews.py lookup character_bible "## Mira"
python3 control/tools/validate_canon_shard_previews.py lookup relationship_map "Phill & Mira"
python3 control/tools/validate_canon_shard_previews.py search character_bible Umbra
python3 control/tools/validate_canon_shard_previews.py search relationship_map "engaged"
python3 control/tools/test_validate_canon_shard_previews.py
```

Each manifest is pinned to its own original Git blob. Any source change requires a new verified sharding snapshot; never silently accept a stale or incomplete preview. Unicode positions are Python code-point offsets; strict verification compares the reconstructed **bytes**, too.

## Subject and relationship cross-reference candidates (IMPLEMENTED, NOT CANON)

`subject_routes/catalog.json` contains exactly 12 registered character identities and eight candidate relationship pairs. `subject_routes/character_bible.json` and `subject_routes/relationship_map.json` contain **all literal source-section hits** and paragraph co-mention counts. All indexes are source-blob-pinned, deterministic and recomputed by CI to fail closed on dropped, forged or stale records. It is not a canonical identity, relationship or knowledge graph.

Use `control/tools/validate_subject_route_previews.py` with `validate`, `subject <id>`, or `relationship <id>`. Search results carry `authority_mode: preview_only`, source paths/offsets and original lossless preview shard routes. Multiple subjects in the same paragraph only establishes **co-mention**, not a relationship, consent, identity or shared knowledge.

Strict alias constraints matter: the literal text `Jake` may denote the Academy cover for Phill, not Jake Thayne; `Vi` is an Academy cover, not an automatic mention of Umbra; `Nessa` is not an automatic mention of Art. Bare `Nevermore` may denote a place although Eve = Nevermore. Ambiguity is deliberately preserved.

## Complete source-section ownership inventory (IMPLEMENTED, INACTIVE)

The `normalization/ownership.json` pilot covers every original `##` section of Files 01 and 03 at exact code-point offsets, including preambles and historical additions. The three decisions are:
- `entrypoint_preserve`: the original preamble stays an index candidate;
- `exact_extraction_candidate`: one obvious subject/relationship heading, but **not** permission to activate an unreconciled profile;
- `reconciliation_required`: dated, mixed-topic, unresolved, ambiguity-sensitive or cross-tier text, with **no proposed canonical owner** until reviewed.

All entries carry `can_activate_without_review: false`. `control/tools/validate_authority_ownership_preview.py` verifies coverage, source blob and shard references; its tests inject missing sections and premature activation attempts. No original character, relationship, stat, rule, ledger or transcript files have been rewritten.

The next migration must reconcile later dated mentions into the proper future file and flag contradictions explicitly, while preserving all historical bytes. Only then can the active authority manifest and runtime/sync routers be changed in one verified transaction.

## Planned cutover gate (DEFERRED)

1. Rebase from current live `main`; rerun hash/coverage checks against then-current sources and reconcile all newly added canon/PENDING entries.
2. Normalize by subject and reconcile supersessions with 02/02b → 01 → 03 → timeline/threads → retcons → 07/07b → glossary priority. Verify no dropped or invented facts.
3. Extend `control/00b`, `control/00d`, `control/tools/startup_check.py`, `.github/scripts/validate_pathweave.py`, and sync target routing to read active per-canon manifests at one pinned SHA, preserving old entrypoint links and mirror rules.
4. Run startup, refresh, checkpoint, sync, explicit stat values, historical callback, cross-character identity, Vex privacy, provenance, ROOT isolation, and out-of-date-source regression cases.
5. Only after validation, atomically commit new authoritative shards plus routes, entrypoints and all affected tooling. Verify the resulting commit/tree and every changed target. Do not fast-forward unreviewed experimental state into `main`.

## Unicode offsets

All preview `*_char` offsets are Unicode code-point offsets (Python `len(str)`), not JavaScript UTF-16 code units. The three supplementary emoji in the glossary are included in the exact-match validation.

## Measured-versus-expected benefit

The original glossary is approximately 20.6K estimated tokens; its nine contiguous preview files range from ~300 to ~3.2K tokens. Exact-source reconstruction is a **correctness** result; cost/latency benefits require a separate measured comparison against the existing targeted GitHub line-range fast path. Full-repository token savings cannot be inferred from the pilot alone.

## Umbra paragraph-source preview (implemented, not active)

The non-authoritative `umbra_passages/character_bible/manifest.json` and `umbra_passages/relationship_map/manifest.json` index **214 original paragraph ranges across the 76 sections with a literal Umbra match**. The files contain exact excerpts for 110 selected paragraphs packed into 17 small shards. The 104 unselected paragraphs are *also routeable* by original numbered-source offsets; they are not omitted from coverage or deleted.

The selection criterion is **literal alias `Umbra`/`Mistress of Shadows` or an explicitly Umbra-scoped heading**, not semantic identification. In particular, `Vi` and pronouns are deliberately not inferred without specific canon support, so this index is never a complete source of Umbra's knowledge or all her appearances.

Validation recomputes every paragraph boundary, selected/omitted disposition and copy run from the SHA-pinned source; Git-blob checks confirm exact file bytes and offsets. `control/tools/validate_umbra_passages.py find "engagement" --domain relationship_map` returns candidate source routes, never present truth. The active-story authority hierarchy, PENDING-ledger override and private-knowledge rules are unchanged.

## Phase 3a: mixed-section source unit hints (preview only)

All 116 unresolved sections have exact, contiguous Unicode source-unit ranges derived from physical newline and explicitly bold-labeled inline-bullet boundaries. A fixed leading-label map offers 94 candidate hints; remaining units have no owner and all 116 sections stay unresolved. Hints cannot determine current fact, secret knowledge, consent, time precedence or an authoritative home without human-source review. The validator recomputes every unit and refuses changed source/markers. Live main has advanced since this frozen baseline; rebase/regenerate before cutover.
