# Resumable batches and extraction evaluation

[Discovery index](../../DISCOVERY.md)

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
