# Pathweave discovery index — phases 1–4b

A local, read-only, reproducible SQLite/FTS5 projection over one pinned Git
commit. Existing `GitSnapshot`, `Registry` and transcript manifest readers
are reused. No database contents are canon.

## Quick start

From a verified local checkout, use Python 3.11+ with SQLite FTS5 enabled.
Keep the database outside tracked files, e.g. inside the checkout's .git
directory or in a private local cache directory. Do not publish the database.

```bash
PYTHONPATH=runtime python -m pathweave_runtime.discovery build \
  --repo . --ref HEAD --db .git/pathweave-discovery.sqlite
PYTHONPATH=runtime python -m pathweave_runtime.discovery search \
  --db .git/pathweave-discovery.sqlite Shadownet --kind message
PYTHONPATH=runtime python -m pathweave_runtime.discovery search \
  --db .git/pathweave-discovery.sqlite "Shadownet works" --phrase --role assistant
```

Pass `--ref <verified-main-sha>` to index current live canon from this
development checkout; the code does not fetch or write Git. Re-run build
after new commits. Source signatures include blob IDs and manifest
metadata; unchanged records are reused, deleted sources removed, and the
commit pointer changes only after a successful transaction. If a source
hash fails, the previous populated snapshot is retained. Use a new
database for a future incompatible schema version.

## What is searchable

- Each registered canon's current numbered documents and selected Markdown
  reference/dossier directories, split at headings.
- Registered active immutable transcript packages, checked against manifest
  hashes before indexing. Message ordinal, role, line/byte span, source blob
  and path are available on results. Unstructured shards are explicitly
  shard-only; no invented ordinals or speaker attribution.
- Shared chapters and fight/experiment index sections, excluded from a
  canon-only search unless `--include-shared` is explicitly supplied.

Query defaults to the pinned registry's primary canon. ROOT and ASCENDANT
are separately filterable; the search does not infer pre-fork inheritance
or consider all shared historical entries applicable to each canon.
Other flags: `--kind`, `--role`, `--package`, `--limit`, `--phrase`.
Phrase search matches token sequences, not byte-exact punctuation.
Output is JSON with the indexed commit and discovery-only evidence links
(path, line, and stable transcript locator).

## Boundaries

Lexical and structured discovery are not authoritative assertion resolution.
Search scores are relevance only. Markdown reference results are not
evidence authority. Source classification and hash verification are
separate: valid bytes don't establish canon truth. Reopen exact evidence
and consult current continuity resolution before asserting facts.
The index doesn't automatically grant characters knowledge.
The role field identifies the export author (user/assistant), not the
in-story speaker.

Excluded: unregistered live captures, retired/legacy packages,
raw archive copies, noncanon transcripts, gap payload reconstruction,
and semantically deduplicating overlapping exports. Identical historical
passages may appear in multiple different package IDs. Search results
are private user-facing discovery; not an authorization boundary for RP.
No embeddings, generalized in-world temporal assertion resolution, HTTP service or web frontend yet.

Tests run in the continuity CI matrix. The full corpus smoke test uses a
temporary runner-local database; no private database is uploaded.

## Structured discovery

The next build populates entities and contextual aliases using the existing
scene identity compiler, and event records from the maintained fight and
experiment indexes. Structured refresh is atomic with lexical refresh.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery entities --db .git/pathweave-discovery.sqlite --name Umbra
    PYTHONPATH=runtime python -m pathweave_runtime.discovery events --db .git/pathweave-discovery.sqlite --family experiment --participant Phill
    PYTHONPATH=runtime python -m pathweave_runtime.discovery events --db .git/pathweave-discovery.sqlite --event-id EXP-ASC-0001

Entity lookups accept an explicit Academy scope. Event participant filtering
uses the index's literal Who labels or an explicit entity ID. Historical
labels that conflict with a scoped alias remain unresolved; a label match
is not proof of a witness or participation. ASC event IDs include both
ASCENDANT and pre-fork history; ROOT-only queries conservatively exclude
ASC IDs because their shared applicability has not been individually established.
Source spans link only when package, message, shard path and verified
source bytes match the indexed locator. This does not validate the quoted
event description. Unmapped references retain their original text.

## Revision-bound knowledge and relationship evidence

    PYTHONPATH=runtime python -m pathweave_runtime.discovery knowledge --db .git/pathweave-discovery.sqlite --entity-id PHILL
    PYTHONPATH=runtime python -m pathweave_runtime.discovery relationships --db .git/pathweave-discovery.sqlite --entity-id PHILL --other-id UMBRA

Knowledge uses the existing conservative compiler, including explicit PENDING
overrides and current-state precedence. Raw assertions and effective states
remain separate. Missing or contradictory knowledge stays UNRESOLVED.
Substring filtering is not semantic equivalence. Active cover records are
included only for the actual active scene participants; they do not attach
to every character elsewhere. Relationship entries are compiler-selected
source excerpts and candidate PENDING mentions, not resolved status facts.
They may include historical or superseded text.

For historical revision comparison, build separate private SQLite files
using two explicit Git refs, then run:

    PYTHONPATH=runtime python -m pathweave_runtime.discovery compare-knowledge --before-db .git/pathweave-old.sqlite --after-db .git/pathweave-discovery.sqlite --entity-id PHILL

This compares the explicit effective projections at two pinned revisions.
It does not infer story chronology, disclosure dates, Git ancestry, or
when a relationship started. Missing assertions are UNRESOLVED, not UNKNOWN.
Existing databases gain these derived tables on their next successful build.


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


## Review pipeline (Phase 5d)

A separate annotation_review CLI performs bounded lexical triage on a
private, successfully built index. It does not claim automatic semantic
extraction, and does not invent participants, event order or states.
Use the same full SHA for the index and the review job. Scan pages are
bounded by records examined, at most one match per category per record;
next_offset advances to the next page. Duplicate quote groups and line
overlaps with existing annotations are hints, not proof of duplication.
Exact eligible canon sources only; reference mirrors, raw ledgers and
non-exact exports are excluded.

    PYTHONPATH=runtime python -m pathweave_runtime.annotation_review scan --db .git/pathweave-discovery.sqlite --ref <full-sha> --canon ASCENDANT --limit 500 --out /private/queue.json
    PYTHONPATH=runtime python -m pathweave_runtime.annotation_review review-template --queue /private/queue.json --out /private/review.json

Inspect the candidate evidence and surrounding original sources. Edit
the review JSON explicitly: each decision is pending, rejected or approved.
Rejected/approved decisions require a reviewer label and rationale.
Approved decisions require annotations, each with kind (node, edge,
assertion, transition) and record (the corresponding existing schema).
Do not include invented facts. For example, a reviewed node annotation
record contains node_id and title; canon/source_path/evidence are bound
to the candidate automatically. Multiple annotations can use one quote
only where that quote actually supports each interpretation. The
reviewer is responsible for semantic accuracy, retcons and authority.

    PYTHONPATH=runtime python -m pathweave_runtime.annotation_review stage --db .git/pathweave-discovery.sqlite --repo . --ref <full-sha> --queue /private/queue.json --review /private/review.json --out /private/new-staging-directory

The stage command checks the queue digest, index and source revision,
blob, exact quote and byte/line locator. It rejects existing IDs and
semantic duplicates (explicit correction workflows remain separate).
It merges the approved additions with existing annotation collections
and invokes the existing structural validators on an isolated copy of
the index. A cycle, bad interval, invalid person, invalid reference, or
definite conflicting point query blocks the batch. Unresolved point
queries in affected groups are reported as warnings, not resolved by
guesswork. Conflict checks examine active event nodes, not all possible
unrecorded times. A staged directory contains only changed annotation
files and a receipt with hashes, reviewer attestations and warnings.
Receipt is not authenticated reviewer identity or semantic proof.
No generated index, archive or annotation is committed automatically.
Review the staged diff, reconcile against live main and explicitly copy
the files to the development checkout before committing and running the
normal index build. Re-scan at a new source revision rather than silently
rebasing approvals. Keep all review packets and output private.


## Model-assisted historical extraction (Phase 5e)

semantic_review adds a provider-neutral, private batch exchange on top of
annotation_review. It runs no remote API by default. The host may explicitly
inject a ModelDispatcher for extract_history and critique_history purposes;
callable_dispatcher has optional callbacks for those roles. Existing RP
generate/annotate/critic purposes are unchanged. No credentials, responses
or private prompts are committed or uploaded by CI.

Prepare at most 20 candidate requests per page, using the pinned queue,
database and local Git snapshot. It rechecks exact source evidence and
skips ambiguous or ineligible quotes with a reason. Each candidate gets
bounded adjacent context, a canon-local entity list and bounded relevant
event references. Context is for disambiguation only: the proposed
annotation must be supported by the exact queue quote. Model outputs use
the existing annotation schemas without provenance fields (bound by
review staging). They are strictly parsed, size-limited, checked for
candidate and request identity, valid fields, local identity/event
references and knowledge mode consistency. A model can abstain; self-rated
confidence is qualitative triage, not a calibrated probability.

    PYTHONPATH=runtime python -m pathweave_runtime.semantic_review prepare --db .git/pathweave-discovery.sqlite --ref <full-sha> --queue /private/queue.json --out /private/extract-requests.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_review import-proposals --requests /private/extract-requests.json --responses /private/extract-responses.json --out /private/proposals.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_review prepare-critics --requests /private/extract-requests.json --proposals /private/proposals.json --out /private/critic-requests.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_review import-critics --critics /private/critic-requests.json --responses /private/critic-responses.json --proposals /private/proposals.json --out /private/reports.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_review review-suggestions --queue /private/queue.json --proposals /private/proposals.json --reports /private/reports.json --out /private/suggestions.json

For an actual host integration, call dispatch_requests(request_packet,
dispatcher, model_label) and save its returned responses packet as private
JSON. An external exchange can fill that same packet format: schema,
kind=responses, request_packet_digest, model_label, responses (one object
per request with request_id, prompt_digest and raw response string),
packet_digest (digest of the other fields, using the module helper).
Digests bind content, not authenticated identity. Keep model destinations
under owner control; selecting differing model labels does not prove
independent providers or independent reasoning.

Critic sees candidate, context and proposed annotations, not extractor
confidence or rationale, and independently grades each annotation as
supported, unsupported or uncertain. Missing/malformed responses fail
closed; retry an explicit bounded batch rather than silently dropping a
response. The resulting suggestions packet contains an untouched pending
review template. No model verdict, even unanimous support, is approval.
Human reviewer inspects sources, copies selected annotations to an
explicit approved decision, then runs annotation_review stage for exact
provenance, duplicate, cycle, interval and point-conflict validation.
Model suggestions never grant character knowledge. No automatic dataset
promotion, inference of missing story order, live model quality claim,
or cost estimate is implied by the fixture tests.


## Resumable model batches and extraction evaluation (Phase 5f)

semantic_batch keeps a separate private SQLite journal of semantic
request packets and individual validated responses. Job identity binds
the full packet digest and an explicit model label (use a label that
includes model/version/configuration). Registering the same packet and
label is idempotent. Exact saved responses are reused, different responses
for a completed request are rejected. New revision, prompt or model label
creates a new job. No reuse across different job identities is implied.

    PYTHONPATH=runtime python -m pathweave_runtime.semantic_batch --journal /private/jobs.sqlite register --requests /private/extract-requests.json --model-label provider-model-config
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_batch --journal /private/jobs.sqlite status --job <job-id>
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_batch --journal /private/jobs.sqlite missing --job <job-id> --limit 10 --out /private/missing.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_batch --journal /private/jobs.sqlite record --job <job-id> --response /private/one-response.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_batch --journal /private/jobs.sqlite export --job <job-id> --out /private/responses.json

One response file is a JSON object with request_id, prompt_digest and
response (raw model text). The missing listing is for transport, not a
new request packet. The host may instead call BatchJournal.run(job_id,
dispatcher,max_calls=20), which commits each response before advancing.
Use the same journal for later critic batches; export only a complete
job and feed it to the existing semantic_review imports. Interrupted or
invalid calls leave earlier commits intact. A provider call that completes
before a crash but is not committed locally may be repeated; this is not
exactly-once billing. Writers serialize; a busy database needs explicit
retry. No background worker or live API calls are started by these CLIs.
Private journal stores prompts and responses: keep it outside Git, use a
trusted local directory, and do not upload it as an artifact.

semantic_eval provides eight synthetic development cases spanning actual
progression, hypothetical events, private disclosures, false belief,
attendance without understanding, explicit order, recording order and
corrected notifications. It has gold extraction records and separate
critic test proposals. Gold is excluded from request prompts. Scoring
checks exact normalized structured records (ignores generated assertion/
transition IDs and optional null fields), correct abstention, false
proposals, invalid outputs, critic accuracy and a confusion matrix.
Undefined precision is null, not a perfect score. Invalid responses count
against recall/validity, not as successful abstentions. The suite is
finite, visible development data, not a held-out benchmark or semantic
equivalence test. Fixture replay and negative controls test the scorer,
not real model ability; build held-out and real-corpus reviewed cases
before trusting operating quality or estimating corpus cost.

    PYTHONPATH=runtime python -m pathweave_runtime.semantic_eval prepare --extract-out /private/eval-extract.json --critic-out /private/eval-critic.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_eval score --extract-responses /private/eval-extract-responses.json --critic-responses /private/eval-critic-responses.json --out /private/eval-report.json

Use dispatch_requests or an explicit offline response exchange for eval
packets. The journal intentionally accepts only structurally valid
responses; for evaluating malformed outputs use the direct dispatch
exchange so the scorer can count them. Neither benchmark results nor
journal completion confer approval. Saved extraction/critic responses
are not review work or staged annotations until the explicit approval
workflow is completed. Dataset population and live model validation
remain separate work.


## Real-corpus evaluation (Phase 5g)

runtime/discovery/evals/ascendant_reviewed_v1.json contains eleven
controlled-scope ASCENDANT cases, reviewed against the pinned live canon.
Each case binds a source path, exact blob and unique quotation, and states
its task scope, allowed identities/event anchors, gold annotation records,
separate critic probes/verdicts and a review note. This is a source-reviewed
development suite, not independently labelled ground truth or a blind holdout.
Some sources were already used in the pilot annotations. It tests targeted
extraction, not unrestricted discovery of all facts in a passage.

semantic_eval_corpus checks the indexed commit, source eligibility, exact
blob and quote, local identities and event anchors, and gold/critic schema
validity. Changed source blobs fail closed even if the excerpt survives;
explicitly re-review the suite before updating it. The model receives only
the exact quotation, assigned scope, entity/event references and rules,
not review notes, gold answers or critic verdicts. Existing event titles
are deliberately withheld because they may contain the answer. Critic
requests contain probe annotations, not the extractor output; this measures
the critic's independent classification ability. The scorer shares the
synthetic suite metrics. No remote service is called.

    PYTHONPATH=runtime python -m pathweave_runtime.semantic_eval_corpus --db .git/pathweave-discovery.sqlite --ref <full-sha> prepare --extract-out /private/corpus-extract.json --critic-out /private/corpus-critic.json
    PYTHONPATH=runtime python -m pathweave_runtime.semantic_eval_corpus --db .git/pathweave-discovery.sqlite --ref <same-full-sha> score --extract-responses /private/corpus-extract-responses.json --critic-responses /private/corpus-critic-responses.json --out /private/corpus-report.json

Run the exported requests with an explicitly selected private model host,
using semantic_batch for structurally valid resumable work or direct
dispatch to measure invalid-response frequency. Packets are regenerated
from the same pinned index when scoring, so mismatched responses fail
closed. CI replays the fixture labels to verify the evaluation wiring and
source binding; replay scores are NOT model performance. A separately
reviewed held-out sample, blind model runs and real token/cost telemetry
are still required before bulk extraction. Keep all model packets private.
No output from this benchmark is stageable canon.


## Read-only discovery API (Phase 6)

The stdlib discovery_api service exposes current indexed discovery and
selected archived queries over JSON HTTP. It is a private owner-facing
developer service: no write route, arbitrary SQL, file read, external Git
query, remote binding, or character knowledge grant. It is NOT a deployed
or production-hardened Internet service. Keep the bearer token private;
do not expose the port through a public proxy or tunnel.

Build the intended revision first, then configure a random bearer token
of at least 32 printable ASCII characters in PATHWEAVE_DISCOVERY_TOKEN.
Do not put credentials in a URL, committed file, browser storage, or logs.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery_api --db .git/pathweave-discovery.sqlite --commit <indexed-full-sha> --port 8765

The service binds exclusively to 127.0.0.1. Every GET, including health,
requires Authorization: Bearer <token>. Host must be localhost or
127.0.0.1 with the actual service port; foreign origins are rejected,
no CORS headers are emitted, and all responses disable caching. No
request/response body or query is written to access logs. The token is
supplied by the host environment, not a query parameter. Single-threaded
local transport and SQLite query budgets limit accidental resource use.

    curl -H "Authorization: Bearer $PATHWEAVE_DISCOVERY_TOKEN" 'http://127.0.0.1:8765/v1/search?q=Shadownet&canon=ASCENDANT&limit=10'

All successful responses wrap data with api_version, indexed_commit and
authority=discovery_only. Every request opens one read-only SQLite
transaction; if the index's current commit no longer equals the launch
commit, the service returns 409 until explicitly restarted at the
intended revision. Historical recorded_at is a separate full SHA in
the archived projection; data.commit then denotes the historical
revision. A historical revision is not available simply because Git has
it. Current full-text search does not search historical versions.

Routes (GET only; optional canon defaults to registry primary):
- /v1/health (current commit, canons, schema and route list)
- /v1/search: q required; canon, kind, role, package, include_shared,
  phrase, limit
- /v1/record: path and locator required; canon, include_shared.
  Reads only the exact existing indexed record, never a disk path.
- /v1/entities: canon, name, scope, limit
- /v1/events: canon, family, participant, entity_id, tag, event_id, kind,
  status, limit
- /v1/relationships: canon, entity_id, other_id, limit
- /v1/knowledge: canon, entity_id, fact_id, q, limit
- /v1/temporal-nodes: canon, node_id, kind, limit, offset
- /v1/chronology: left/right required; canon, basis
- /v1/temporal-revisions: limit, offset
- /v1/temporal-assertions: canon, subject, predicate, recorded_at, limit, offset
- /v1/fact-at: subject/predicate/event required; canon, recorded_at
- /v1/compare-assertions: before/after required; canon, subject, predicate,
  limit, offset
- /v1/knowledge-history: canon, holder, fact, recorded_at, limit, offset
- /v1/knowledge-at: holder/fact/event required; canon, recorded_at
- /v1/branch-history: recorded_at
- /v1/branch-matches: canon, node_id, other_canon, recorded_at, limit, offset
- /v1/compare-branches: left_canon/left_event/right_canon/right_event/
  subject/predicate required; recorded_at, knowledge

Booleans are literal true/false. Limits 1–100, offsets 0–100000;
text is bounded and search queries permit at most 32 word terms.
Unknown, repeated, malformed and unsupported parameters fail closed.
Responses over 2 MiB fail with 413; narrow the query, not the evidence.
The point-query endpoints retain provenance, conflicts and uncertainty
from the runtime. Unresolved is a successful result, not an HTTP error.
Errors are JSON with api_version and error.code/message; they do not echo
raw inputs or SQL diagnostics. Current query results are discovery-only
even when returned from a verified exact transcript or historical archive.
No HTTP service has been deployed by the development workflow.


## Codex browser interface (Phase 7a)

The local discovery API also serves a static Codex shell at
http://127.0.0.1:8765/codex/ (or the configured port). Start the existing
API with the intended index commit and environment bearer token. Open
that address in a browser; enter the token in the unlock form. The token
stays in tab memory, never in a URL, cookie, local/session storage, or
generated HTML. Lock or reload discards it. The shell and its two assets
contain no private corpus data; every API query still requires bearer
authorization. Assets have a fixed allowlist, strict content security
policy, no third-party JavaScript, and no external resources.

The interface exposes search with source filters, source record
inspection, identity and alias discovery, event browsing, relationship
and knowledge evidence, temporal milestones, fact and skill histories,
historical point queries, revision comparison and branch comparison.
Entity cards link to scoped relationships, knowledge, history and events.
History cards link to point queries. Canon changes invalidate previous
results and pending source requests. All evidence is rendered as plain
text, not interpreted as HTML or Markdown. Full JSON and provenance
remain inspectable. List endpoints with offset support offer pagination;
other list endpoints return a bounded first result set. No invented
ordering or character knowledge is generated by the interface.

The shell is local-only, not a deployed Internet application. No
automatic GitHub pulls, index rebuilds, writes, review approvals or
semantic/vector search. Current-state authority still lives in main.
CI exercises asset serving, credential/host protections and API
fixtures. Browser interaction and accessibility still need manual or
browser-automation verification before production use.


## Codex character profiles and browser checks (Phase 7b)

GET /v1/profile requires entity_id, optional canon, alias scope and
limit (sections per document, 1–100). Profile is an indexed discovery
route, not a new compiled character authority. Uses the canonical-name
sheet naming convention only within the selected canon. Current mirrors
are listed first among mirrors; matching older duplicates receive the
superseded_mirror role and no present-status section previews. The
explicit Phill/Mira stat sheet routes precede mirrors. Missing or
ambiguous routes are not reconstructed. Sections have exact indexed
locators and blobs, and open through the existing record endpoint.
Coverage counts distinguish relationship pairs, current effective
knowledge facts, historical assertions, knowledge transitions and
indexed events. Zero means zero indexed results, not absence in canon.

Character results open profiles directly; profile coverage cards link
to corresponding scoped queries. Profile sections open in the existing
source inspector. Historical point results present supporting and
uncertain evidence separately; raw structured provenance remains
available. Lock clears visible and hidden query inputs, revision and
results; pagehide clears the tab on navigation/back-forward caching.
Pagination keeps the displayed offset aligned with the requested page.
No additional credentials or external assets.

CI uses a test-only pinned Playwright package and Chromium on the 3.12
job after the private corpus smoke test. tests/browser/codex_smoke.py
runs a real local service, tests unlock failure/success, search and
source inspection, profile navigation, real historical race and belief
queries, canon invalidation, literal markup rendering, mobile overflow,
memory-only authentication and lock/reload. Browser traffic is restricted
to the loopback service. Dependency/browser installation uses the CI
package/download services, but no private corpus is uploaded. No
screenshots, traces or private browser artifacts are retained. This is
a smoke test, not a complete usability, accessibility or penetration
test. Local runtime remains standard-library-only.


## Vector discovery (Phase 8a)

Optional provider-neutral exact cosine ranking. No embedding service is
configured or contacted by default. vector_discovery initializes a chunk
mapping in the existing private SQLite index at one explicit full SHA.
Every indexed record is split into 1800 Unicode-character windows with
200-character overlap; inputs are title, two newlines, and exact window.
The SHA-256 of this exact input keys normalized float32 cache entries
within an explicitly labelled model/configuration space. Model labels
must distinguish provider, version, dimensions and any preprocessing/
query-vs-document instructions. Equal dimensions do not imply compatibility.
No claims of ANN indexing, semantic quality or embedding-provider support.

    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> initialize
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> prepare --model <model-config> --dimension 768 --canon ASCENDANT --out /private/embedding-packet.json
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> import --packet /private/embedding-packet.json --response /private/embedding-response.json

Use an explicitly selected local or trusted host embedder. The Python
embed_batch(packet, embedder) helper passes only the document strings
to the injected callable (list of strings -> equally sized list of vectors).
Offline response schema: schema=pathweave-vector/v1, packet_digest, model,
dimension, responses=[{input_hash,vector}]. These bind a complete batch;
no silently dropped entries. Source text, locator, blob, scope and index
SHA are verified on import. Invalid dimensions, zero/nonfinite vectors,
different completions or stale inputs fail atomically. Prepare again to
retrieve missing hashes; already imported identical inputs are reused.
A fresh mapping is mandatory after an index rebuild at another commit;
unchanged exact inputs reuse cache, changed inputs need embeddings.
Old cached embeddings remain private derived data and should be removed
by deleting/rebuilding the private database when no longer needed.

    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> status --model <model-config> --canon ASCENDANT
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> search --model <model-config> --canon ASCENDANT --query-vector /private/query-vector.json

Query-vector file: {"model":"<model-config>","vector":[...]} from the
same configured embedding space using its appropriate query instructions.
Require complete selected-scope chunk coverage by default; opt in to
--allow-partial explicitly. Scope is applied before ranking, shared
sources only with --include-shared; optional kind/role/package filters.
Exact cosine scan has bounded scalar work and returns the best matching
chunk per record with original text, byte/line offsets, source blob and
authority labels. Similarity is retrieval ranking, not factual support,
knowledge, verified relevance or calibrated confidence. No vector data
or generated embedding packets should be committed or exposed publicly.
CI uses synthetic deterministic vectors only to verify plumbing, source
binding, revision reuse and scope. Codex/API integration and hybrid
ranking come next; actual model evaluation remains separate.

Browser CI runner is pinned to ubuntu-24.04 for the existing Playwright
version, because ubuntu-latest advanced to an unsupported 26.04 image.


## Hybrid retrieval and Codex integration (Phase 8b)

hybrid_discovery combines bounded BM25 and exact vector result lists
using weighted reciprocal rank fusion: sum(weight/(60+rank)) over
channels in which a record appears (ranks begin at 1). Default weights
are equal. Lexical weight 0.1–0.9; semantic weight is its complement.
Retrieve max(limit,3*limit), capped at 100, candidates per channel,
deduplicate by exact path/locator, require matching source blob and canon,
and break score ties by path and source offset. Preserve both original
scores, ranks and excerpts alongside the fused result. Scores are
ranking signals, not confidence, provenance authority or factual support.
No exact phrase mode in hybrid search; use lexical search for it.

Optional GET /v1/ranked-search accepts q, canon, mode=hybrid|semantic,
kind, role, package, include_shared, limit, allow_partial and
lexical_weight. The provider and model are selected only by trusted
host configuration. No request may select a command, network URL,
model or send an arbitrary vector. Standalone API launch defaults to no
provider; health reports semantic availability and the Codex disables
the ranked view until a configured compatible vector cache exists.
For an explicitly configured local Python host, use:

    from pathweave_runtime.discovery_api import make_server
    from pathweave_runtime.hybrid_discovery import QueryProvider

    # embed_query is the owner's trusted, bounded callable returning a
    # vector in exactly the same embedding space as the imported cache.
    provider = QueryProvider(model_label, embed_query)
    with make_server(db_path, indexed_sha, token, query_provider=provider) as server:
        server.serve_forever()

The host is responsible for provider privacy, query/document instructions,
and execution timeouts; the runtime includes no provider/network adapter.
Scope and vector coverage are checked before invoking the callable.
Partial coverage is rejected unless explicitly opted into; an empty
embedded scope is rejected. No automatic lexical fallback disguises
a failed semantic query. The original /v1/search remains independent.
The browser displays configured model, ranking mode, coverage and
channel ranks, and uses the existing source inspector. All query results
remain discovery-only. CI uses only synthetic vectors and an injected
fixture query callable; not a semantic quality evaluation or declaration
of a production embedding provider.


## Local embedding candidate and retrieval evaluation (Phase 8c)

Initial candidate: intfloat/e5-small-v2 (model card:
https://huggingface.co/intfloat/e5-small-v2). Small English retrieval
encoder, 384 dimensions, MIT license, 512 tokens max. This is a practical
CPU baseline candidate, not a measured winner. The optional adapter
uses the documented asymmetric query/passage prefixes, attention-mask
mean pooling and L2 normalization. Character windows may exceed the
token budget; count truncation explicitly. Model identity binds actual
local files and the encoding configuration/software versions. The owner
must acquire an authentic immutable model directory with safetensors,
plus compatible torch, transformers and safetensors packages separately
in a trusted Python environment. The adapter never downloads weights or
loads remote code and selects CPU float32. Offline flags are defense in
depth, not a sandbox for malicious third-party packages. No model
dependency is required in ordinary runtime or CI.

    PYTHONPATH=runtime python -m pathweave_runtime.local_embedding --db .git/pathweave-discovery.sqlite --ref <sha> --model-dir /private/e5-small-v2 populate --initialize --canon ASCENDANT --batch-size 16 --max-batches 10 --out /private/index-run-1.json

Repeat without --initialize and with a new report filename to resume.
Every completed batch is committed. Report includes actual model label,
new inputs, elapsed time, tokens before/after truncation, truncation
count, embedding seconds, raw vector bytes and throughput. CPU execution
has no provider API charge; electricity/hardware are not measured.
A full cache is required for comparison by default. Reinitialize after
a revision change; model/config changes get a distinct cache label.
Exact floating point repeatability across CPU/library settings is not
guaranteed; don't overwrite or combine incompatible cache entries.

    PYTHONPATH=runtime python -m pathweave_runtime.local_embedding --db .git/pathweave-discovery.sqlite --ref <sha> --model-dir /private/e5-small-v2 serve

The existing token environment variable and loopback-only server apply.
This explicitly enables local query embeddings for Codex ranked search.

Retrieval suite reuses eleven reviewed source anchors from the semantic
extraction development benchmark, adding natural-language queries.
Every anchor is rechecked against the source blob, exact quote and one
containing indexed record. The model sees only query text, not labels.
Report known-anchor hit rate, MRR@k, mean labelled-anchor recall, latency
and vector coverage; exact semantic window containment is recorded
separately from record-level matches. Other retrieved evidence may be
relevant, so do NOT call unlabelled results false positives or report
precision/complete recall from these labels. This is a small controlled
development set, not independent blind evaluation.

    PYTHONPATH=runtime python -m pathweave_runtime.retrieval_eval --db .git/pathweave-discovery.sqlite --ref <sha> --k 10 --out /private/lexical-baseline.json
    PYTHONPATH=runtime python -m pathweave_runtime.local_embedding --db .git/pathweave-discovery.sqlite --ref <sha> --model-dir /private/e5-small-v2 evaluate --k 10 --out /private/retrieval-comparison.json

Full corpus evaluation of actual model quality and CPU cost still
requires an owner-controlled host with weights and dependencies. CI
validates source anchors, runs lexical baseline and checks scoring using
synthetic vectors with explicitly partial coverage. CI outputs aggregate
metrics only; reports and cache stay private. No model weights downloaded
or embedded corpus committed by this change.


## Managed local operation (Phase 9a)

Recommended operational entry point on a trusted Linux/macOS host:
manage_discovery. Standard library for lexical operation; optional local
E5 dependencies only when a model directory is explicitly supplied.
This is an owner-only, local Codex management workflow, not a new canon
writer or a managed remote service.

First verify the desired live GitHub SHA yourself (or choose the explicit
development revision). Ensure that full commit is available in a local
checkout running the compatible development runtime. A local SHA does
not establish live main freshness; manager never fetches, checks out,
writes Git, or claims live verification. Use a private directory outside
the repository, on a local POSIX filesystem, with owner-only permissions.

    export PYTHONPATH=runtime
    export PW_SHA=<verified-full-sha>
    export PW_WORKSPACE="$HOME/.pathweave-codex"
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" refresh --vectors
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" doctor --integrity

refresh copies an existing database with SQLite backup into a private
temporary directory, performs incremental build (preserving archives and
embedding cache), optionally rebuilds vector mapping, verifies integrity,
foreign keys and API revision, then atomically replaces the closed index
on the same filesystem. Pre-publication failure preserves the old index.
Allow temporary disk space for the copy; do not run unmanaged direct
index commands against this workspace. Manager operations coordinate via
an advisory POSIX lock; serving holds the lock until shutdown. Stop
Codex to refresh, embed or restore. Sidecars are rejected instead of
automatically deleting potentially live SQLite recovery files. No
guarantee against incompatible external writers or power loss at the
publication boundary is implied. Doctor reports readiness, indexed vs
expected commit, counts, model cache and mapping state; it does not
validate the narrative or establish live GitHub freshness.

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" backup --name first.sqlite
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" restore --name first.sqlite

Backup is explicit, private and non-overwriting. Restore requires the
backup's exact expected SHA and successful staged checks; it replaces the
current index, so back up the current revision separately if needed.
Stopping the service before updating avoids ambiguous read snapshots.

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" embed --model-dir /private/e5-small-v2 --canon ASCENDANT --max-batches 10
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" evaluate --out lexical.json
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" evaluate --model-dir /private/e5-small-v2 --out hybrid.json

Embed remaps the pinned index and reuses imported vectors, then commits
bounded local batches. Repeat until completion; evaluation with a model
requires full selected-scope coverage. Retrieval benchmark source drift
requires explicit review; it is not a service readiness failure.

Configure a random bearer token of at least 32 ASCII characters via
PATHWEAVE_DISCOVERY_TOKEN in the host environment (avoid echoing or
committing the token). Start foreground service:

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" serve

Optional --model-dir enables the local compatible embedding cache; the
manager refuses a missing/stale configured cache rather than silently
switching search modes. Open the printed loopback Codex URL and unlock.
No remote port, service daemon, model download, scheduled job or automatic
deployment is installed. No writes to Git or authoritative canon.
