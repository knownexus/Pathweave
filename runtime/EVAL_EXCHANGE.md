# Provider-neutral historical drift eval exchange

`pathweave_runtime.eval_exchange_cli` lets Pathweave benchmark any external model without adding that provider to the standard-library continuity core.

The exchange preserves the existing evaluator's blind-test guarantees:

- authority and benchmark inputs are pinned to one Git commit;
- each bad and corrected example is rendered through `DriftEvalRunner.prompt(...)`;
- expected categories, case title/description and correction guidance are not exported;
- portable request rows omit the internal `failure` / `corrected` variant marker;
- every prompt carries a SHA-256 digest and an opaque request ID;
- response rows must echo both the opaque request ID and the exact prompt SHA-256;
- scoring rejects missing, duplicate, unknown, wrong-commit or altered-prompt responses;
- malformed model JSON becomes `CRITIC_FAILURE` rather than silently passing.

## Suites

Pathweave now keeps two evaluation roles deliberately separate:

- `tests/continuity/cases/historical_drift.json` — the seven-case **regression** corpus. These cases have already influenced runtime/critic design and are valuable gates, but should not be presented as untouched model-selection evidence.
- `tests/continuity/cases/heldout_drift.json` — a small four-case **held-out transfer** suite covering distinct failure families that were not used to tune the current continuity runtime. Do not change runtime prompts/guards in response to held-out results and continue calling the same cases held out; if a case drives tuning, promote it to regression status and replace it with a new held-out case.

The CLI accepts either through `--cases`. Keep each candidate model invocation independent and never provide the source case file to the critic model.

## 1. Export blind requests

Regression corpus:

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_exchange_cli \
  --repo . \
  --ref <verified-commit-sha> \
  --export /tmp/pathweave-regression-requests.jsonl
```

Held-out transfer suite:

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_exchange_cli \
  --repo . \
  --ref <verified-commit-sha> \
  --cases tests/continuity/cases/heldout_drift.json \
  --export /tmp/pathweave-heldout-requests.jsonl
```

The current regression corpus produces fourteen JSONL rows; the held-out suite produces eight. Each case contributes one bad-example review and one corrected-control review.

Each row has this shape:

```json
{"schema":"pathweave-continuity-eval-exchange/v1","request_id":"EVAL-...","prompt_sha256":"...","prompt":"..."}
```

Send **each `prompt` independently** to the candidate critic model. Do not give that model either source case JSON file, prior scored reports, or another row from the same pair in the same context. Those would leak benchmark structure or answers.

## 2. Capture model responses

Write one response row per request, copying the request ID and prompt hash exactly from the exported row:

```json
{"request_id":"EVAL-...","prompt_sha256":"...","response":"{\"issues\":[{\"category\":\"KNOWN_INFORMATION_REASK\",\"message\":\"...\",\"entity_id\":\"UMBRA\"}]}"}
```

`response` is the model's raw JSON-text answer to the exported prompt. An empty pass is:

```json
{"request_id":"EVAL-...","prompt_sha256":"...","response":"{\"issues\":[]}"}
```

Order does not matter. Request IDs and prompt hashes do.

## 3. Score returned responses

Use the same `--ref` and `--cases` values used to export the request bundle.

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_exchange_cli \
  --repo . \
  --ref <same-verified-commit-sha> \
  --cases tests/continuity/cases/heldout_drift.json \
  --responses /tmp/pathweave-heldout-responses.jsonl \
  --output /tmp/pathweave-heldout-report.json \
  --require-strict
```

The scorer rebuilds the request set from the pinned commit before accepting responses. The opaque request ID is commit-bound, and the echoed prompt hash must match the exact prompt regenerated from that commit. Only then does scoring use the same `DriftEvalRunner` result and metric logic as the direct subprocess evaluator.

`--require-strict` returns exit code `5` unless every bad example receives exactly the expected category set and every corrected control is clean. Setup/exchange errors return `2`.

## Benchmark hygiene

A useful model baseline should record at least:

- model/provider identifier;
- model version or dated snapshot when available;
- reasoning/effort setting;
- the Pathweave grounding SHA;
- suite path and suite role (regression vs held-out);
- whether prompts were processed independently;
- the raw response JSONL;
- the scored report.

For model selection, prefer the held-out suite as the primary transfer signal and the regression suite as a must-not-regress guard. Do not tune prompts or the critic against a held-out case and then report the same case as untouched evidence. Once a failure has been used for tuning, keep it as a regression test and add a genuinely new held-out case for future measurements.
