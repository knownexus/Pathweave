# Optional model-provider examples

The continuity runtime itself remains standard-library-only and provider-neutral. Files in this directory are opt-in adapters for operators who want to execute the runtime/eval prompts against a concrete provider.

## OpenAI Responses API bridge

`openai_responses_bridge.py` implements the existing Pathweave subprocess contract:

- prompt arrives on stdin;
- `PATHWEAVE_MODEL_PURPOSE` selects `generate`, `annotate`, or `critic`;
- only the model response is written to stdout;
- annotation/critic roles use strict Structured Outputs derived from the Pathweave prompt contract;
- Responses API storage is explicitly disabled (`store=False`);
- no tools, conversation object, or `previous_response_id` are supplied.

Install the optional SDK and configure credentials/model outside the repository:

```bash
python -m pip install openai
export OPENAI_API_KEY='...'
export PATHWEAVE_OPENAI_MODEL='<explicit-model-id>'
```

Optional settings:

```bash
export PATHWEAVE_OPENAI_REASONING_EFFORT='medium'
export PATHWEAVE_OPENAI_MAX_OUTPUT_TOKENS='4000'
```

Do not commit API keys or model credentials.

Run the direct regression evaluator:

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_cli \
  --repo . \
  --ref <verified-commit-sha> \
  --model-command 'python runtime/examples/openai_responses_bridge.py' \
  --output /tmp/pathweave-regression-report.json
```

Run the held-out suite by adding:

```bash
--cases tests/continuity/cases/heldout_drift.json
```

The subprocess dispatcher starts a fresh bridge process for each critic invocation, so model calls do not share conversation state.

## Strict blind-exchange runner

For model-selection records, prefer the portable exchange flow in `runtime/EVAL_EXCHANGE.md`. `openai_eval_exchange.py` consumes **only** an already-exported request JSONL file; it never reads the source benchmark case files or expected labels. Each row is sent as a separate Responses API request and the output preserves the opaque request ID and prompt hash required by the scorer.

Example:

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_exchange_cli \
  --repo . \
  --ref <verified-commit-sha> \
  --cases tests/continuity/cases/heldout_drift.json \
  --export /tmp/pathweave-heldout-requests.jsonl

python runtime/examples/openai_eval_exchange.py \
  --requests /tmp/pathweave-heldout-requests.jsonl \
  --responses /tmp/pathweave-heldout-responses.jsonl

PYTHONPATH=runtime python -m pathweave_runtime.eval_exchange_cli \
  --repo . \
  --ref <same-verified-commit-sha> \
  --cases tests/continuity/cases/heldout_drift.json \
  --responses /tmp/pathweave-heldout-responses.jsonl \
  --output /tmp/pathweave-heldout-report.json \
  --require-strict
```

Record the explicit model ID, reasoning setting, grounding SHA, raw response JSONL, and scored report with every benchmark run. A held-out case that influences tuning is no longer held out; promote it to regression status and replace it before future model-selection reporting.
