# Chronology, intervals, knowledge and branch history

[Discovery index](../../DISCOVERY.md)

## Relative chronology (Phase 4a)

The temporal projection adds nodes for the existing indexed events and canon
timeline chapter sections, source-message endpoint anchors, and partial-order
edges. The three query bases never mix:

- chapter: consecutive chapter sections only when their timeline preamble
  explicitly declares story order; no order within chapters is inferred.
- transcript: compare complete verified exact same-package message ranges.
  Overlapping ranges are not proof that fictional events happened together.
  Cross-package, cross-canon, reconstructed and unresolved locators cannot
  establish order. Package dates and registry order are not story dates.
- story: optional reviewed event-order annotations with exact source quotes,
  local endpoints and cycle validation. No automatic inference from chapter
  labels, event IDs, dates, or recording order. Missing edges remain UNKNOWN.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery temporal-nodes --db .git/pathweave-discovery.sqlite --kind chapter
    PYTHONPATH=runtime python -m pathweave_runtime.discovery chronology --db .git/pathweave-discovery.sqlite --left CHAPTER:1 --right CHAPTER:3 --basis chapter

Use temporal-nodes --node-id with an indexed event ID to see its recorded
source anchors. Each result carries its canon and pinned commit. A BEFORE
or AFTER answer carries the evidence path through the partial-order graph,
or verified transcript endpoints. These are discovery evidence, not new
canon rulings.

Optional annotation input at runtime/discovery/temporal_order.json in the
**indexed revision** has schema {"schema":1,"edges":[]} by default
(absence is equivalent to no annotations). Each edge has canon, earlier_id,
later_id, source_path and evidence (a unique exact quote from a canon-local
numbered authority document or verified exact transcript). The endpoints
must already be indexed events in that canon. Only before/after is supported
in this first slice. Quote verification is not semantic validation; reviewers
must establish that the quote actually supports the order, and re-evaluate
the annotation after retcons. Cycles and missing/ambiguous evidence abort
the transaction without replacing the previous valid projection. No story
annotations are populated automatically. The next slice will add validity
intervals, fact revision history and disclosure transitions.


## Bitemporal assertions (Phase 4b)

Each successful build archives its pinned commit's reviewed temporal
assertions and the story-only event graph. Rebuilding the current search
projection retains earlier archived versions in the same private database.
Build an earlier Git SHA explicitly to add that revision; the index does
not reconstruct first-recorded dates, traverse all Git history, or claim
that SHA sorting is chronology. Repeated builds of the same revision must
produce the same archive digest. A different digest fails closed and
requires a new database when the projection implementation changes.

Optional input runtime/discovery/temporal_assertions.json in the indexed
revision has schema {"schema":1,"assertions":[]}. No automatic assertions
are fabricated. A reviewed row contains:
canon, assertion_id (stable across corrections), subject (existing entity
ID), predicate, value (non-null JSON), valid_from (event ID or null if
unknown), valid_until (event ID or null), end_kind ("event", "open",
or "unknown"), source_path, and evidence (unique exact source quote).
Source must be canon-local numbered authority/current state or a verified
exact transcript; mirrors and raw ledger entries are excluded. Quote
verification is not semantic validation. Review the interpretation and
retcons before treating it as canon. Endpoints must exist in the same canon,
and bounded intervals require a supported strict story-order path.

Validity is [start, end) at event boundaries. Open end is an explicit
annotation, not a synonym for missing information. Unknown boundaries
and incomparable events cannot establish validity. Different applicable
values yield CONFLICT; unresolved candidates prevent a definite result.
There is no automatic authority ranking among competing annotations.
The ordinary continuity engine still resolves current canon and PENDING
facts independently; this historical projection is discovery-only.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery temporal-revisions --db .git/pathweave-discovery.sqlite
    PYTHONPATH=runtime python -m pathweave_runtime.discovery temporal-assertions --db .git/pathweave-discovery.sqlite --subject PHILL
    PYTHONPATH=runtime python -m pathweave_runtime.discovery fact-at --db .git/pathweave-discovery.sqlite --subject PHILL --predicate sample_status --event EXP-ASC-0001 --recorded-at <indexed-full-sha>
    PYTHONPATH=runtime python -m pathweave_runtime.discovery compare-assertions --db .git/pathweave-discovery.sqlite --before <indexed-full-sha> --after <indexed-full-sha>

The sample predicate is illustrative. Existing corpus builds have no
reviewed interval annotations unless explicitly supplied. Comparisons
report additions/removals/revisions of stable assertion IDs, including
old and new evidence. These differences are not automatically retcons.
A failed build does not replace the current index or add a partial archive.
Historical evidence remains private even when removed from the current
canon projection; do not publish the database. Knowledge disclosure
transitions and full branch inheritance remain later phases.


## Historical knowledge (Phase 4c)

The optional temporal_order.json now accepts a nodes array in addition to
edges. Each narrative milestone has canon, node_id (EVT- followed by
uppercase letters/digits/hyphens), title, source_path and unique exact
evidence. Milestones can anchor reviewed story edges and fact intervals.
They are not inferred from transcript order.

The optional runtime/discovery/knowledge_transitions.json in the indexed
revision has schema {"schema":1,"transitions":[]}. Each reviewed transition
contains canon, transition_id, holder_id, fact_key, proposition, event_id,
mode, state, source_path, evidence, optional communicator_id, and belief
(required for BELIEVED only). Holder and communicator are explicit
canon-local independent person IDs, not aliases or inferred attendees.
The same fact_key must use the same proposition within the canon.

Modes: baseline, disclosure, observation, inference, correction, forgetting.
States: KNOWN, UNKNOWN, BELIEVED, UNRESOLVED. Inference alone cannot establish
KNOWN. Receipt is not understanding; disclosure must have evidence of the
resulting epistemic state or remain UNRESOLVED. BELIEVED is distinct from
world truth; compare with independent reviewed fact intervals to assess
accuracy. Quotes and source hashes establish provenance, not semantic truth.
No automatic disclosure/knowledge grant is derived from event participation.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery knowledge-history --db .git/pathweave-discovery.sqlite --holder UMBRA
    PYTHONPATH=runtime python -m pathweave_runtime.discovery knowledge-at --db .git/pathweave-discovery.sqlite --holder UMBRA --fact <reviewed-fact-key> --event <reviewed-event-id> --recorded-at <indexed-full-sha>

Queries refer to the state after the indicated event boundary, using only
the archived story partial order. Only demonstrably later transitions
supersede earlier ones. Incomparable candidates conservatively leave the
answer unresolved; competing maximal states yield CONFLICT. No transition
does not mean UNKNOWN. Historical snapshots are retained across refreshes;
older archives without knowledge history must be explicitly rebuilt at
their exact ref. The ordinary current-state knowledge compiler is unchanged.
The annotation dataset is not automatically populated; historical query
coverage depends on reviewed milestones and transitions.


## Branch-aware historical discovery (Phase 4d)

Story canons remain isolated. Git branches are not story branches.
The current registry identifies ROOT/ASCENDANT and their legacy aliases.
The preserved pre-phase0 router records the ALT fork at MAIN
CP-20261002-004 / SYNC-20261002-003, with recorded fork date 2026-10-03.
The importer exposes this only as historical provenance if the current
registry confirms those legacy IDs; it does not use the old PRIMARY or
infer which transcript dates precede the fictional fork.

Entire identical chapter sections in both canon timelines are indexed as
common-source candidates, not automatically as equivalent narrative events.
Optional runtime/discovery/branch_history.json in the indexed revision
has schema {"schema":1,"matches":[]}. Each reviewed common-event match
contains left and right objects with canon, node_id, source_path and a unique
exact evidence quote. Each endpoint must be an active local story event,
each source must be authority or exact transcript in its own canon.
Pairs are one-to-one between two canons. Reviewers establish semantic
equivalence and applicability; matching labels alone is insufficient.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery branch-history --db .git/pathweave-discovery.sqlite
    PYTHONPATH=runtime python -m pathweave_runtime.discovery branch-matches --db .git/pathweave-discovery.sqlite --canon ROOT
    PYTHONPATH=runtime python -m pathweave_runtime.discovery compare-branches --db .git/pathweave-discovery.sqlite --left-canon ROOT --left-event <root-event> --right-canon ASCENDANT --right-event <asc-event> --subject PHILL --predicate <predicate>

The comparison queries each canon independently at the same selected
recorded revision; --knowledge interprets subject/predicate as holder/fact.
Unreviewed event pairs are explicitly unaligned, not a synchronized story
time. Reviewed shared-event pairs do not copy facts, knowledge, chronology,
aliases, PENDING overlays or other state across branches. Historical pairs
and lineage are archived by commit. Missing historical branch projections
require building that exact ref; no implicit backfill. Population of actual
reviewed milestone/interval/disclosure/event-pair records remains a distinct
stage. Legacy metadata and matching source sections do not establish an
exhaustive fork boundary mapping.
