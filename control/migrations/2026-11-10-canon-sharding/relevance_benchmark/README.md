# Phase 4i — 30-question natural-language relevance benchmark (non-authoritative)

**Engineering benchmark only; no runtime activation, canon authority change or story answers.**

Observed immutable GitHub `main` snapshot: `15ee59d84228d381ba65e796758bf12a8d0b0df3`. The snapshot is not a perpetual lease; the CLI must be passed an independently verified matching live HEAD or it refuses to rank and score. `main` can advance after this experiment, in which case the corpus and labels must be rebuilt and reviewed. This does not change the outcome of any real Pathweave RP query.

## Research design

- **Queries:** `queries.json` has **30 author-composed natural-language questions**, intentionally without a source domain, heading line, source anchor, answer, or reference path. The 30 prompts cover names, skills, character descriptions, mechanics, relationships, private/knowledge questions, subject-confounding anecdotes, and fabricated or unestablished details.
- **Held-apart labels:** `labels.json` has **20 source-adjudicated** expected relevant source document/heading locations and **10 cases with no *adjudicated admissible* source in this *bounded* evaluation**. These are manual labels grounded in actual pinned source text, not global claims that something does not exist in canon. Labels include an exact source anchor and a case cohort; the scorer validates the anchor only *after* producing query-only ranks.
- **Annotation caveat:** The queries and labels were authored in the same engineering project and source reviewed by the **benchmark author**. **No independent human blind annotator**, random representative traffic sample or third-party relevance judge was used. Keeping gold out of ranking is meaningful test separation but is **not the same as independent blind labeling**. This design is intended to reveal weaknesses, not make a statistically generalizable performance claim.
- **Candidate collection:** 707 exact source-verified Markdown heading sections reconstructed and validated against the canonical seven numbered files, plus **five** SHA-checked, scoped reference documents: Mira's dedicated baking callback, `07a` knowledge invariants, callback knowledge boundaries, reverse provenance map, and transcript callback index. Total **712** candidates. No archived transcript shard is indexed as a generic source candidate; individual immutable manifest/shard checks remain a separate provenance requirement.
- **Ranker:** deterministic, modest lexical **BM25** over each source heading (weighted) and the first 17 in-scope lines, or the first 60 lines of the five reference docs. Tokenization uses casefolding and a short stopword list. It takes only query text and the source-derived corpus; **it never sees the labels during retrieval**. This is a deliberately simple, explicit baseline rather than a proposed production retriever, LLM understanding, source-authority arbiter, or subject-disambiguation model.
- **Scoring:** after ranking, open the separate gold file and verify every positive target against its pinned source section/anchor. Report top-1 and top-5 recall among the 20 manually adjudicated positive queries, MRR@5, and how often the ten no-gold questions still get a nonempty top-1 suggestion. A basic query-text knowledge-warning regex is diagnostic only, with its misses reported; it is **not** privacy protection or permission to disclose.
- **Absolute safety:** The output contains only ranked canonical source references and scores, never source prose, answers, character knowledge grants, consent, or a claim of an established fact. Results remain `preview_only`, `cutover_status: BLOCKED`, `actionable_routes: false`. A wrong source match is not allowed to become an answer.

## Critical confounders

The benchmark intentionally includes two source-distinct questions:

- `q01`: what happened when **Mira** baked and the flour/eggs went wrong? Gold: `canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md#FILE`.
- `q19`: what does the canon say about **Phill's** baking ability? Gold: `canons/ASCENDANT/01_Character_Bible.md#L1470`.

The older Phase 4c heading locator matched the `q01` subject incorrectly to Phill's baking. The benchmark must reveal and score any such error rather than treating a lexical hit as a relevant source. `q16` and `q17` separately test distinguishing who witnessed a historical event from its later retelling and avoiding literal “kitchen explosion” lore. Neither source label is an RP answer.

The ten no-gold questions probe unknown quantities/dates, confidential/private conversations, invented magic/characters and unsupported mind-sharing. **No adjudicated admissible source in the bounded test** does not mean a query is universally false or that the entire repository was searched. Unknown or sensitive real questions still require the current authoritatively routed GitHub search, 07a, callback boundary guards, source/provenance, retcons and current PENDING ledger checks.

## Example use

```bash
# Structural and benchmark regression gate (historical pinned fixture):
python3 control/tools/test_evaluate_relevance_benchmark.py

# No SHA supplied = fail-closed and zero candidate ranking:
python3 control/tools/evaluate_relevance_benchmark.py --summary

# Historical offline replay ONLY after independently checking live GitHub main:
python3 control/tools/evaluate_relevance_benchmark.py \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3 \
  --summary
```

The CLI's `--live-main-sha` argument is an assertion by the caller, **not** a network freshness check. This is why no result can become an actionable route even when the argument happens to match the expected SHA.

## What the baseline does *not* prove

This is not an end-to-end performance benchmark or an independently blind relevance evaluation. BM25 only considers 712 preselected section/reference candidates, not the full source index, chapters, gaps, live captures, recent PENDING content, user chats, skill sheets or every transcript. Whole-file name- or token-matches can still be misleading. Top-5 *source* recall is not answer correctness. The unreviewed 26 nonappend semantic and 116 mixed-section ownership cases are **not solved** by better retrieval metrics.

The key remaining work is collecting a genuinely independent relevance review and an authentic corpus of past/recent continuity questions, measuring first-relevant-source latency/cost and search/fallback/abstention accuracy, and establishing a safe non-authoritative runtime evaluation behind the existing GitHub current-SHA and knowledge/provenance controls. **No automatic RP grounding cutover is authorized.**

## Independent scoring cross-check (provisional; not Python CI)

A separate JavaScript reproduction of the documented BM25 scoring over the **same 712 GitHub-pinned candidates**, using natural-language queries without labels in ranking, produced **16/20** correct first sources, **19/20** within the first five, and **MRR@5 ~0.867** for the 20 manually adjudicated positives. Crucially, **10/10 no-adjudicated-source-in-scope questions** also received a nonempty source suggestion. This is a **false-looking-source warning**, not a literal 100% global false-positive rate: the bounded gold labels do not establish absolute canon absence. The Python benchmark run must pass separately before using these figures as its verified result.

The original Phase 4i GitHub Actions job did **not** pass: it reached an earlier Phase 4h test that tried to open newer main-only reference files from the older optimisation branch checkout. The corrected harness reads exact immutable historical Git blobs, not checked-out moving branch source or new copied canon.

## Phase 4j — bounded pre-answer evidence gate

[Phase 4j's evidence-review planner](../abstention_gate_preview/README.md) addresses the dangerous interpretation of this benchmark's ten no-gold lexical suggestions. It explicitly blocks the promotion of a candidate or BM25 score to an answer without a separate live GitHub source/provenance/knowledge review, and it returns **no story answers or character knowledge grants** for either the 20 positive or the 10 no-gold prompts. It is a conservative intermediate planning gate, not a calibrated confidence threshold or a complete answering model.
