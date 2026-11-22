# Local embedding and retrieval evaluation

[Discovery index](../../DISCOVERY.md)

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
