# Pathweave continuity runtime

This directory contains the executable continuity layer between Pathweave's GitHub canon and narrative generation. It does **not** create a second canon: every resolved value is tied to a pinned repository snapshot, recent live conversation input, or explicit runtime evidence with provenance.

## Discovery and Codex

The separate owner-facing [discovery guide index](DISCOVERY.md) covers full-text and temporal queries, the read-only API, the Codex, optional local embedding, evaluation and managed operations. Discovery results never replace continuity authority or grant character knowledge.

## Implemented

- pinned Git snapshot reads and canonical branch routing;
- the full pinned `00_CURRENT_STATE.md` carried as first-class save-state authority, including the exact endpoint, active objects/status, knowledge disclosures, open threads and resume instruction;
- recurring-character identity graph with layered global and scene-scoped aliases;
- explicit non-person projection invariants such as `Thread Phill is Phill's ... projection, not a separate person`, resolved to the origin person without creating a second relationship subject;
- PENDING-ledger classification, with actual override bodies carried into the scene packet rather than metadata-only markers;
- character/relationship bundles and conservative tri-state knowledge;
- explicit knowledge precedence across current mirrors, active-cover records, `00_CURRENT_STATE.md`, and PENDING ledger deltas; only tightly attributed statements are promoted, while ambiguous cover shorthand and generic group wording remain unresolved;
- model-facing knowledge payloads containing both raw provenance assertions and a compact effective-state view after precedence resolution;
- callback routing plus immutable, SHA-256-verified exact transcript evidence;
- authoritative current-vs-snapshot mechanics without recalculation, including explicitly labelled current scalars such as Phill's System equipment attribute cap, literal `Race/Class/Profession level` values, and literal race/class grade markers where the authoritative row itself contains them;
- active-cover mechanical restrictions compiled only from the selected cover record's `Current status` block; Phill's current Academy cover, for example, deterministically exposes combat memories, combat instincts and combat techniques as `sealed` while that cover is active and exposes none of those cover facts outside that scope;
- mandatory runtime-rule bundles sourced from pinned `00b`, File 07, and ASCENDANT `07a`, with an explicit completeness flag;
- bounded recent live-session history (`SessionTurn`), visible to generation, annotation and semantic review without promoting it into persistent canon;
- `PathweaveSession` multi-turn guard with periodic re-ground cadence, explicit scene-boundary blocking, atomic re-pin/refresh and preservation of the bounded unsynced live tail;
- independent draft annotation so continuity-sensitive claims are extracted from prose by a separate reviewer rather than trusted from the generator;
- exact user-evidence verification for protected Phill actions: a model-emitted `user_supplied` flag is ignored, and authorization is accepted only when the annotator supplies a verbatim substring from the current user turn outside `((double parentheses))` OOC spans;
- deterministic validation for identity, knowledge, callbacks, mechanics and player agency;
- automatic evidence-fed regeneration for sensitive callbacks and explicit unresolved knowledge;
- conservative knowledge retrieval: only an effective explicit `KnowledgeAssertion` can deterministically resolve `KNOWN`/`UNKNOWN`; broader canon/transcript material remains supporting evidence;
- resolved knowledge is injected back into the retry scene packet with its winning provenance/precedence so generator, annotator, validator and semantic critic share the same state;
- semantic critic interface plus strict JSON review contract, including the same PENDING bodies, active-cover context, save-state and mechanics registry used by generation; the reviewer evaluates drift across the bounded `session_tail` plus the current draft rather than only line-by-line;
- provider-neutral model adapter with separate `generate`, `annotate` and `critic` purposes;
- optional OpenAI Responses API examples under `runtime/examples/`, including strict Structured Outputs for annotation/critic roles, disabled response storage, and an independent blind-exchange runner; these examples do not add an SDK dependency to the continuity core;
- `PathweaveRuntime` end-to-end assembly from one pinned `CanonAccess`;
- local CLI with a subprocess model bridge and fail-closed exit statuses;
- scene-packet diagnostics (`--context-stats`) reporting exact compact-JSON size, source-family character load, counts and largest contributors without changing selection;
- CI reporting of live context composition so context growth is observable before any pruning heuristic is introduced;
- executable historical drift evaluator with pinned benchmark/authority inputs, bad-vs-corrected paired controls, exact/detection scoring and per-category precision/recall; the regression corpus includes an explicit case that recovered identity knowledge must not silently restore sealed combat capability;
- provider-neutral blind eval exchange with commit-bound request IDs, exact prompt-hash binding, fail-closed response import, and scoring through the same public `DriftEvalRunner.run()` path as direct model execution;
- separate seven-case tuned regression and four-case held-out transfer suites so model-selection evidence is not conflated with cases already used to shape the runtime;
- bounded generation/rewrite orchestration and hash-only runtime receipts.

## Safety model

Aliases are layered, not flattened. Coverage-repair ledger entries are evidence-state records, not story facts. Knowledge absence stays `UNRESOLVED`. Retrieval indexes are routers only. Sensitive callback evidence is accepted only through a registered immutable transcript package whose selected shard matches its manifest SHA-256. A transcript mentioning a fact does **not** by itself prove a particular character knows it. Exact-but-stale mechanics remain snapshots. Protected Phill choices generated by the assistant are blocked unless the current user turn supplies the protected action itself and that evidence is verified exactly.

`00_CURRENT_STATE.md` is not reduced to a location/participant hint: its pinned bytes travel with the scene packet. Later live-session turns may explicitly change those local facts, but generated prose does not silently rewrite the save-state. This closes a major failure mode where the narrator knew who was present while losing the actual endpoint, hidden objects, active restrictions or resume instruction.

Knowledge promotion is deliberately syntax- and attribution-sensitive. Current mirrors provide the baseline; active-cover records can add wearer-specific local knowledge while the cover is active; explicit current-state knowledge outranks stale mirrors; and exact canonical-person PENDING deltas outrank both. Every current-state subject must resolve through the active identity graph before promotion, so generic phrases such as `Academy staff and trainees know ...` are not partially assigned to whichever named participant happens to match. Equal-precedence contradictions remain `UNRESOLVED`.

PENDING story entries override stale long-term canon only for the exact facts they change. Their bodies therefore travel with generation, annotation and semantic review. For knowledge, ordinary PENDING prose remains supporting evidence only; deterministic promotion requires an explicit canonical-person knowledge sentence. Winning PENDING knowledge has higher precedence than stale mirror/current-state assertions, while equal-authority contradictions remain `UNRESOLVED`. The model packet exposes both source assertions and the effective state so precedence does not need to be reconstructed probabilistically.

Narrative generation is gated on the actual rule-source authorities being present in the scene packet. For ASCENDANT this means `project_session_rules`, `core_roleplay_rules`, and `communication_knowledge_invariants`; setting a boolean completeness flag without those pinned sources is insufficient.

The recent session tail is runtime evidence, not a new canon file. It is chronological, includes the current user turn, and defaults to 40 messages (about 20 ordinary exchanges). Later user corrections/instructions in the tail control the session facts they explicitly change. OOC text remains OOC. Only emitted assistant output is recorded; drafts rejected by deterministic validation, unresolved retrieval, or bounded failure never enter later model context. The semantic critic is explicitly instructed to evaluate portrayal and relationship drift across `session_tail + draft`, allowing repeated one-note behavior to be flagged even when each isolated line might be individually plausible.

`PathweaveSession` defaults to requiring a re-ground after 16 emitted assistant turns, or earlier when the host marks a major scene/location boundary. A refresh accepts an already-verified `CanonAccess`, builds the replacement runtime first, and swaps only after successful assembly. The bounded live tail is preserved by default—even when the new verified snapshot has the same SHA—so re-reading authority never discards unsynced local conversation. A failed refresh leaves the previous verified runtime and tail untouched.

Identity resolution remains deliberately narrow. Current-sheet names, unambiguous short names, explicit Academy covers and explicit non-person projection statements are deterministic. Looser avatar/projection wording or a plausible nickname does not create a binding. If identity authority is not explicit enough, `IDENTITY_UNRESOLVED` is preferable to invention.

Mechanics follow the same rule: the runtime copies explicit current values and marks explicit historical snapshots, but does not derive totals merely because the arithmetic appears possible. A value such as the System equipment cap is eligible only when the authoritative current section itself labels the value as current. `Race level`, `Class level` and `Profession level` are permitted because the compiler copies the literal `Level N` substring from the authoritative current progression row; it does not calculate progression or infer a missing level. `Race grade` / `Class grade` are exposed only when the current row itself contains the corresponding grade marker. File `07b` remains a rules/mechanics reference rather than a source for recalculated current scalar truth.

Cover mechanics are even narrower. Only an already-selected `active_cover_record` can contribute cover-state mechanics, and only its explicit `Current status` block is parsed; superseded lower sections do not become current state. This is what lets the runtime enforce the present Academy distinction that Phill can know he is Phill while his combat memories, instincts and techniques remain sealed, without carrying those restrictions into unrelated scenes.

Player agency authorization is evidence-based rather than model-declared. The independent annotator may identify that a draft reflects a protected Phill action, but a JSON boolean cannot authorize it. `user_supplied=True` is computed only when the annotation includes a nonempty `user_evidence` string that is an exact verbatim substring of the current user turn after `((double parentheses))` OOC spans are removed. Paraphrases and OOC-only evidence do not authorize an in-story protected action.

The production flow is:

```text
pinned current save-state + scene packet + mandatory rules + bounded live-session tail
  → generator model produces draft prose
  → independent annotator inventories identity / knowledge / callback / mechanics / player-agency claims
      and supplies exact current-user evidence for any protected Phill action it says is user-supplied
  → deterministic validator
  → targeted callback / knowledge evidence retrieval when required
  → resolved evidence is fed into a fresh scene packet and regenerated
  → semantic critic checks the same save-state / PENDING / tail / character / relationship / mechanics context
      and evaluates both current-draft violations and multi-turn drift patterns
  → emit or bounded regenerate
  → record only the user turn + emitted assistant reply into the bounded session tail
  → periodically or at a major scene boundary, atomically re-ground before further generation
```

The independent annotator cannot mark a callback source as verified, cannot authorize a protected Phill action by setting a boolean, and cannot declare a knowledge query resolved. For a protected action it can only point to exact user text, which the runtime verifies outside OOC. For knowledge claims it supplies a human-readable retrieval query; the runtime derives a stable synthetic fact ID when no existing fact ID is known. For mechanical claims it is instructed to reuse an existing registry field label when one clearly matches rather than inventing a synonym. Malformed annotation is fail-closed (`ANNOTATION_FAILURE`).

A `KNOWN` resolution tells regeneration to preserve familiarity rather than re-ask/re-discover the fact. An `UNKNOWN` resolution converts ambiguity into a deterministic knowledge-leak block. If targeted evidence cannot safely resolve the state, the runtime returns `NEEDS_RETRIEVAL` and emits no best-guess draft.

The semantic critic receives the mechanics registry as well as the independently inventoried mechanical assertions. It treats `CURRENT` facts as current authority, permits `SNAPSHOT` facts only when explicitly presented as historical/snapshot, and is told not to recalculate missing mechanics. This provides a second layer against mechanical drift if an annotation is incomplete while keeping the deterministic validator as the primary hard gate.

The semantic critic uses `UNSUPPORTED_INVENTION` for an invented capability, fact, event or state contradicted by supplied authority when no more specific category applies. This gives capability-state failures—such as treating recovered identity as restored sealed combat training—a stable evaluation label rather than collapsing them into generic portrayal drift.

`ModelRuntimeAdapter` is provider-neutral. The host injects a purpose-aware `ModelDispatcher`; the runtime owns prompt construction and routes `generate`, `annotate`, and `critic` separately. The local CLI supplies a simple subprocess implementation: each call receives the prompt on stdin and `PATHWEAVE_MODEL_PURPOSE=generate|annotate|critic` in its environment.

## Local runner

The local runner pins a commit from an existing Git checkout. It does **not** replace the project's live-GitHub startup verification; use it only after the host has obtained/verified the repository state it intends to run.

From the repository root:

```bash
PYTHONPATH=runtime python -m pathweave_runtime \
  --repo . \
  --context-only
```

To inspect context composition without altering selection:

```bash
PYTHONPATH=runtime python -m pathweave_runtime \
  --repo . \
  --context-stats
```

To run generation through an external model bridge:

```bash
PYTHONPATH=runtime python -m pathweave_runtime \
  --repo . \
  --ref <verified-commit-sha> \
  --model-command 'python /path/to/model_bridge.py' \
  --input 'continue' \
  --receipt /tmp/pathweave-receipt.json
```

The bridge reads one prompt from stdin and writes only its role response to stdout. Run-mode exit codes are `0` for emitted text, `3` for `NEEDS_RETRIEVAL`, `4` for bounded blocking, and `2` for setup/model/runtime errors. Failed drafts are never printed. Receipts contain hashes/issue metadata rather than draft prose.

For genuinely multi-turn use, prefer one `PathweaveSession` instance and call `run(...)` repeatedly. When `RegroundRequired` is raised, the host must obtain/verify the intended Git state, construct a new `CanonAccess`, and call `session.refresh(...)` before generating again. `PathweaveRuntime` remains available as the lower-level one-pinned-transaction primitive. The one-shot CLI intentionally does not pretend to persist a chat session across separate processes.

## Historical drift evaluation

The benchmark definition and its cited authority are read from the **same pinned Git commit**. For each case the critic is evaluated twice against the same authority: once on the known-bad historical pattern and once on a corrected control. The critic never receives `expected_categories` or the correction guidance. A strict case pass therefore requires both the expected bad-example labels and a clean corrected example; an overzealous critic that flags everything fails the pair.

`tests/continuity/cases/historical_drift.json` contains seven tuned regression cases covering known-information re-asking, cover/person identity collapse, Jake and Caleb caricature drift, Umbra relationship-regression, private-knowledge leakage, and the distinction between recovered identity knowledge and still-sealed combat capability. Because those cases have already influenced runtime/critic design, they are must-not-regress gates rather than untouched model-selection evidence.

`tests/continuity/cases/heldout_drift.json` contains four separate held-out transfer cases. If a held-out case is used to tune prompts/runtime behavior, it should be promoted to regression status and replaced before future held-out reporting. `runtime/EVAL_EXCHANGE.md` documents the blind provider-neutral export/import workflow for both suites.

Reports include exact-label accuracy, at-least-one-expected-category detection rate, corrected-control clean rate, critic failures, missed/unexpected labels, and per-category precision/recall.

```bash
PYTHONPATH=runtime python -m pathweave_runtime.eval_cli \
  --repo . \
  --ref <verified-commit-sha> \
  --model-command 'python /path/to/model_bridge.py' \
  --output /tmp/pathweave-drift-report.json
```

Add `--require-strict` to return exit code `5` unless every bad/corrected pair passes strictly with no critic failure. This is useful for regression gates; normal benchmark runs return `0` after producing a report even when the model misses cases.

## Tests and CI

```bash
python -m unittest discover -s tests/continuity -p 'test_*.py'
```

The core runtime remains standard-library-only. Optional local embedding uses separately installed model dependencies; Chromium smoke tests use test-only Playwright. The existing `.github/workflows/validate_pathweave.yml` workflow contains a dedicated `continuity-tests` matrix job on Python 3.11/3.12. That job runs compile checks, the complete continuity regression suite, a context-CLI smoke test, and live context-composition reporting while preserving Pathweave's invariant that the active GitHub Actions surface contains only the validator and permanent transcript importer. `tests/continuity/CI.md` documents the executable signal. A committed test is not considered passing until the matrix succeeds.

Regression specs live at `tests/continuity/cases/historical_drift.json`; held-out transfer specs live at `tests/continuity/cases/heldout_drift.json`.

## Next

1. Run both the regression and held-out exchange against candidate model/prompt configurations and record raw response JSONL plus scored reports.
2. Continue auditing `MECHANIC_UNRESOLVED` cases, adding resolution only where the current authoritative stat/mechanics files state an exact value without calculation or inference.
3. Use `--context-stats` plus model evals to test any proposed context pruning; do not trim relationship/anti-drift context merely because it is repetitive.
