# Phase 4j — fail-closed pre-answer evidence and abstention boundary

**Engineering preview, not live roleplay integration.** An apparently correct BM25 source candidate is a *lead to investigate*, never an answer, knowledge grant, confirmed consent, or licence to infer a secret. All outputs are `preview_only`, `cutover_status: BLOCKED`, and `actionable_routes: false`.

## What the Phase 4i results established

The 30 author-composed, non-blind natural-language benchmark found a preliminary top-1 source recall of **16/20**, top-5 recall **19/20** and MRR@5 **~0.867** on 20 hand source-adjudicated positive cases. However, every one of the **ten no-adjudicated-source-in-this-bounded-evaluation** prompts also received a non-empty top-ranked candidate. A lexical match is not an evidence-admissibility decision.

The CI suite for the corrected Phase 4i source-loading implementation passed (run 43101211405). The first failed run was due to post-fork reference files not being present in the old work-branch checkout; this was fixed using SHA-verified historical Git-object reads. These **are not production performance or independently blinded relevance measurements**.

## New code

`control/tools/evaluate_evidence_abstention_gate.py` uses the same Phase 4i **query-only BM25 ranker**. It never reads gold labels until **after** it has built all thirty review plans, so gold cannot be used as an answering or routing oracle. Each returned top-5 source is matched to a SHA-validated numbered-source heading or reference candidate before it is included in a plan. If a ranked candidate is missing, duplicated, has an altered source blob, a non-finite score, or claims it is answerable, the evaluation fails closed.

For each question:

1. **Always require** an independently verified *current* main/registry, same-SHA exact canonical source read and Git blob comparison, subject-identity/relevance review, current state and PENDING/stat priority review, character knowledge/consent/participant boundaries, and material retcon/transcript-provenance checks.
2. If the question contains possible callback cues, **add** the reverse-provenance/package/manifest/shard and original-witness versus retelling check. This is a heuristic aid, not a substitute for source evaluation.
3. If it includes privacy or hidden-knowledge cues, **add** restricted-disclosure review. The lack of such a cue never removes the unconditional knowledge/consent/participant check.
4. If there is no candidate, **abstain from a source claim** and require the existing wider live GitHub/callback fallback. Never conclude global absence from the index.
5. If any candidate exists, return only a **source review plan**, not source content or a user-facing answer. BM25 magnitude and score gap do not convert text similarity into factual confidence.

## Controlled outcomes

| Fixture cohort | Ranked-source candidates | Automatic answers permitted |
|---|---:|---:|
| 20 hand source-adjudicated positives | 20 questions with candidate lists | **0** |
| 10 no-adjudicated-source cases in bounded evaluation | **10** questions with plausible-looking candidates | **0** |
| Unknown character knowledge or consent | Requires same-SHA character/channel/participant proof | **0** without external review |
| Missing/unverified or stale main SHA | **0 routes** | **0** |

**Important interpretation:** Automatically deferring **all 30** is safe as an internal *pre-answer boundary*, but is NOT a complete user-facing answering system or proof of selective abstention quality. Human/agent review must then retrieve the right evidence, answer grounded questions, and decline unsupported or restricted ones.

This is not a factual security system: no current-SHA authentication, real permissions, channel transport, participant proof, transcript adjudication, or live answer generation is implemented here. The tool's `--live-main-sha` argument is an external claim, not a live network call; every receipt stays non-actionable regardless. The ranking model never observes gold while scoring, but the benchmark questions and labels were created by the same author.

## Test execution

```bash
python3 control/tools/test_evaluate_evidence_abstention_gate.py

# No SHA is provided by default: fail closed without loading candidates.
python3 control/tools/evaluate_evidence_abstention_gate.py --summary

# Only for historical offline evaluation after independently verifying GitHub main:
python3 control/tools/evaluate_evidence_abstention_gate.py \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3 --summary
```

Tests cover all 30 review-only outcomes, ten no-gold source suggestions, the Mira-versus-Phill baking subject separation, private/hidden-knowledge questions, unconditional checks despite heuristic misses, duplicate/forged candidate rejection, nonfinite scores, gold isolation, and stale-SHA refusal.

## Next

Implement a *real* independently authenticated evidence review handoff: an exact source read, evidence-to-query relevance check, same-SHA current state/PENDING/retcon comparison, participant/witness/channel boundaries and a recorded provenance receipt. Test true answerability on independent source-reviewed user-like questions with user-privacy-safe samples, actual end-to-end latency and token costs. Only then can a non-authoritative locator be considered for runtime use; current semantic ownership reviews (26 nonappend groups; 116 mixed sections) remain open and physical sharding solely for payload savings is still NO-GO.

## Phase 4k — exact GitHub metadata handoff

[Phase 4k's read-only evidence handoff](../github_evidence_handoff_preview/README.md) can follow one source candidate through a freshly checked `main` commit and its immutable Git trees, read and SHA-verify ten required hierarchy/knowledge files, validate exact candidate source/heading and perform a second head check. It produces only a source/policy **verification receipt**, not an answer or permission to disclose. The evidence cannot be semantically admitted without current/PENDING precedence, source relevance, retcons, knowledge/consent and transcript checks. Mocked API tests are not a live credentialed integration proof.
