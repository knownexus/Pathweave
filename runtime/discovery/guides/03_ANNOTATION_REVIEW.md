# Annotation review and semantic extraction

[Discovery index](../../DISCOVERY.md)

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
