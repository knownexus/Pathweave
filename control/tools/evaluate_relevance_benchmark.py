#!/usr/bin/env python3
"""Phase 4i: bounded, query-only BM25 relevance baseline with separate gold labels.

The ranker sees only natural-language queries and a source-derived candidate
corpus. Gold files are loaded AFTER ranking for measurement, never to route.
All answers remain prohibited, including high-scoring or apparently relevant
matches. This is not a deployed parser, knowledge adjudicator or evidence tier.
"""
from __future__ import annotations

import argparse
from collections import Counter
import math
import re
import json
from pathlib import Path
import sys

from route_canon_heading_locator import (
    ROOT, OBSERVED_MAIN, _blob_sha, _source_texts, validate as validate_heading,
)

BASE = "control/migrations/2026-11-10-canon-sharding/relevance_benchmark"
QUERY_PATH = BASE + "/queries.json"
LABEL_PATH = BASE + "/labels.json"
QUERY_SHA = "c50aec1621335a378fa559df1e85c85731e39e9b"
LABEL_SHA = "4034638f1d8a1bd87765a78f0216122bfdb28027"

# These are the only additional whole-document reference candidates. Their
# Git blob SHAs came from the same immutable GitHub main tree as the headings.
# Full transcript shards are deliberately EXCLUDED: unscoped archival text
# must not become automatic answer/search authority.
EXTRA = {
    "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md":
        "8792d80d77229d12498e00f9c638e90c4efe7497",
    "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md":
        "f5d0010bdbab9d5854e9327582995bdf6ef2093a",
    "canons/ASCENDANT/reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md":
        "d5fc3b689b4192727a235381812f9e91cd8194ca",
    "canons/ASCENDANT/reference/00_REVERSE_PROVENANCE_MAP.md":
        "17108e4c4eabe19beb4c9aee8b236bb762a1f37b",
    "canons/ASCENDANT/reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md":
        "86a3e8e4e131358a9c829c0788f5711af86e333e",
}
TOPK = 5
POSITIVE_LABEL = "GOLD_RELEVANT_SOURCE"
NEGATIVE_LABEL = "NO_ADJUDICATED_ADMISSIBLE_SOURCE_IN_SCOPED_CORPUS"
STOPWORDS = set("""
a an and are as at be been but by can could did do does for from had has
have how i in into is it its of on or our that the their there these this
those to was were what when where which who why with would you your
he she they them his her hers me my we not any during ever other
""".split())
# A conservative warning flag only, not a knowledge resolver or an answer
# decision. False negatives are expected and measured against hand labels.
KNOWLEDGE_CUES = re.compile(
    r"\b(?:private|secret|hidden|consent|witness|witnessed|overhear|"
    r"known|know|knowledge|vex|direct.message|dm|thought|"
    r"passive|permission|reveal)\b", re.I
)
TOKEN = re.compile(r"[^\W_]+", re.UNICODE)


class RelevanceBenchmarkError(ValueError):
    pass


def _read_pinned_json(root: Path, path: str, blob_sha: str) -> dict:
    filepath = (root / path).resolve()
    if not filepath.is_relative_to(root.resolve()) or filepath.is_symlink():
        raise RelevanceBenchmarkError("unsafe or symlinked benchmark fixture")
    raw = filepath.read_bytes()
    if _blob_sha(raw) != blob_sha:
        raise RelevanceBenchmarkError("query/gold file Git hash mismatch")
    data = json.loads(raw.decode("utf-8"))
    if not isinstance(data, dict):
        raise RelevanceBenchmarkError("expected fixture document")
    return data


def load_queries(root: Path = ROOT) -> list[dict]:
    data = _read_pinned_json(root, QUERY_PATH, QUERY_SHA)
    if (
        data.get("schema") != 1 or data.get("kind") != "NATURAL_LANGUAGE_QUERY_INPUTS"
        or data.get("observed_main_sha") != OBSERVED_MAIN
        or data.get("scope") != "author_composed_natural_language_30_questions_no_source_hints"
    ):
        raise RelevanceBenchmarkError("query fixture gate failed")
    queries = data.get("queries")
    if not isinstance(queries, list) or len(queries) != 30:
        raise RelevanceBenchmarkError("expected 30 natural-language queries")
    ids = []
    for row in queries:
        if not isinstance(row, dict) or set(row) != {"id", "question"}:
            raise RelevanceBenchmarkError("query fixture includes forbidden source labels")
        if (
            not isinstance(row["id"], str) or not re.fullmatch(r"q\d\d", row["id"])
            or not isinstance(row["question"], str)
            or len(row["question"].strip()) < 24
        ):
            raise RelevanceBenchmarkError("malformed query")
        ids.append(row["id"])
    if len(set(ids)) != 30 or ids != [f"q{i:02d}" for i in range(1, 31)]:
        raise RelevanceBenchmarkError("query order/identity changed")
    return queries


def load_labels(root: Path = ROOT) -> list[dict]:
    data = _read_pinned_json(root, LABEL_PATH, LABEL_SHA)
    if (
        data.get("schema") != 1
        or data.get("kind") != "SEPARATE_AUTHOR_ADJUDICATED_RELEVANCE_LABELS"
        or data.get("observed_main_sha") != OBSERVED_MAIN
        or data.get("authority_mode") != "preview_only"
        or data.get("external_blind_review_completed") is not False
        or len(data.get("limitations", [])) < 3
    ):
        raise RelevanceBenchmarkError("gold annotation independence falsely claimed")
    labels = data.get("labels")
    if not isinstance(labels, list) or len(labels) != 30:
        raise RelevanceBenchmarkError("expected 30 source labels")
    for i, label in enumerate(labels, 1):
        if (
            not isinstance(label, dict)
            or label.get("id") != f"q{i:02d}"
            or label.get("answer_from_route_allowed") is not False
            or label.get("character_knowledge_assumed") is not False
            or label.get("relevance") not in (POSITIVE_LABEL, NEGATIVE_LABEL)
            or not isinstance(label.get("acceptable_sources"), list)
            or not isinstance(label.get("cohort"), str)
        ):
            raise RelevanceBenchmarkError("bad adjudicated label or authority gate")
        sources = label["acceptable_sources"]
        if label["relevance"] == POSITIVE_LABEL:
            if len(sources) != 1:
                raise RelevanceBenchmarkError("positive label lacks one adjudicated source")
            src = sources[0]
            if (
                not isinstance(src, dict)
                or set(src) != {"path", "heading_line", "source_anchor"}
                or not isinstance(src["path"], str)
                or type(src["heading_line"]) is not int
                or not isinstance(src["source_anchor"], str)
                or len(src["source_anchor"]) < 6
            ):
                raise RelevanceBenchmarkError("invalid gold source path/anchor")
        elif sources:
            raise RelevanceBenchmarkError("out-of-scope label pretends source evidence")
    if sum(label["relevance"] == POSITIVE_LABEL for label in labels) != 20:
        raise RelevanceBenchmarkError("positive-label count changed")
    return labels


def tokens(text: str) -> list[str]:
    return [
        t for t in TOKEN.findall(text.casefold())
        if t not in STOPWORDS and len(t) > 1
    ]


def candidate_id(path: str, line: int) -> str:
    return f"{path}#L{line}" if line else f"{path}#FILE"


def candidates(root: Path = ROOT) -> list[dict]:
    root = root.resolve()
    headings = validate_heading(root)
    source_text = _source_texts(root)
    corpus = []
    seen = set()
    for descriptor in headings["sources"]:
        domain = descriptor["domain"]
        path, content, sha = source_text[domain]
        if path != descriptor["source_path"] or sha != descriptor["source_blob_sha"]:
            raise RelevanceBenchmarkError("verified heading/source drift")
        lines = content.splitlines(keepends=True)
        index = headings["_indexes"][domain]
        for start, depth, title, end, parent in index["headings"]:
            if start <= 0 or end < start or end > len(lines):
                raise RelevanceBenchmarkError("invalid heading range")
            segment = "".join(lines[start-1:min(end,start+16)])
            # Emphasize headings, but never use labels or their anchors to rank.
            doc = (title + " ") * 3 + segment
            ident = candidate_id(path, start)
            if ident in seen:
                raise RelevanceBenchmarkError("duplicate candidate")
            seen.add(ident)
            corpus.append({
                "id": ident, "path": path, "heading_line": start,
                "source_blob_sha": sha, "tokens": tokens(doc),
                "complete_canonical_text_not_in_index": True,
            })
    for path, sha in EXTRA.items():
        file = root / path
        if file.is_symlink() or not file.is_file():
            raise RelevanceBenchmarkError(f"missing reference candidate {path}")
        raw = file.read_bytes()
        if _blob_sha(raw) != sha:
            raise RelevanceBenchmarkError(f"extra candidate source SHA mismatch {path}")
        source = raw.decode("utf-8")
        title = source.splitlines()[0].lstrip("# ").strip()
        doc = (title + " ") * 3 + "\n".join(source.splitlines()[:60])
        ident = candidate_id(path, 0)
        if ident in seen:
            raise RelevanceBenchmarkError("duplicate reference candidate")
        seen.add(ident)
        corpus.append({
            "id": ident, "path": path, "heading_line": 0,
            "source_blob_sha": sha, "tokens": tokens(doc),
            "complete_canonical_text_not_in_index": True,
        })
    if len(corpus) != 712:
        raise RelevanceBenchmarkError("unexpected 707+5 source-candidate corpus size")
    return corpus


def rank_queries(queries: list[dict], corpus: list[dict], topk: int = TOPK) -> list[dict]:
    """Query-only lexical BM25: no labels, answer generation or model inference."""
    if not 1 <= topk <= 10 or not corpus:
        raise RelevanceBenchmarkError("invalid ranker parameters")
    counters = [Counter(d["tokens"]) for d in corpus]
    avgdl = sum(sum(c.values()) for c in counters) / len(corpus)
    if avgdl <= 0:
        raise RelevanceBenchmarkError("empty retrieval corpus")
    postings = {}
    df = Counter()
    for i, counts in enumerate(counters):
        for word in counts:
            postings.setdefault(word, []).append((i, counts[word]))
            df[word] += 1
    outputs = []
    N = len(corpus)
    for query in queries:
        qwords = set(tokens(query["question"]))
        scores = [0.0] * N
        for word in qwords:
            freq = df[word]
            idf = math.log(1 + (N - freq + 0.5) / (freq + 0.5))
            for i, count in postings.get(word, []):
                length = sum(counters[i].values())
                norm = count + 1.2 * (0.25 + 0.75 * length / avgdl)
                scores[i] += idf * (count * 2.2 / norm)
        ranked = sorted(
            (i for i, score in enumerate(scores) if score > 0),
            key=lambda i: (-scores[i], corpus[i]["id"]),
        )[:topk]
        outputs.append({
            "id": query["id"],
            "query_only_ranking": True,
            "source_only_not_a_story_answer": True,
            "knowledge_review_warning_heuristic": bool(KNOWLEDGE_CUES.search(query["question"])),
            "top": [
                {
                    "candidate": corpus[i]["id"],
                    "source_blob_sha": corpus[i]["source_blob_sha"],
                    "bm25_score": round(scores[i], 5),
                }
                for i in ranked
            ],
            "no_automatic_answer": True,
        })
    return outputs


def evaluate(
    root: Path = ROOT,
    independently_verified_main_sha: str | None = None,
) -> dict:
    if independently_verified_main_sha != OBSERVED_MAIN:
        return {
            "status": "BLOCKED_STALE_OR_UNVERIFIED_MAIN",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "queries_ranked": 0,
            "story_answers_authorized": 0,
        }
    root = root.resolve()
    queries = load_queries(root)
    corpus = candidates(root)
    # Critical separation: BM25 produces ALL outputs before gold is opened.
    rankings = rank_queries(queries, corpus)
    gold = load_labels(root)
    candidate_by_id = {d["id"]: d for d in corpus}
    # Source bytes for validating the *gold*, never used in the ranker.
    gold_source_texts = {path: source for path, source, sha in _source_texts(root).values()}
    relevant = 0
    top1_hits = 0
    top5_hits = 0
    reciprocal_sum = 0.0
    open_world_queries = 0
    false_suggestions = 0
    warnings = 0
    vulnerable_warning_misses = 0
    results = []
    for query, ranked, label in zip(queries, rankings, gold):
        if query["id"] != label["id"] or ranked["id"] != query["id"]:
            raise RelevanceBenchmarkError("gold/query alignment changed")
        if label["relevance"] == POSITIVE_LABEL:
            relevant += 1
            gold_doc = label["acceptable_sources"][0]
            ident = candidate_id(gold_doc["path"], gold_doc["heading_line"])
            candidate = candidate_by_id.get(ident)
            if not candidate:
                raise RelevanceBenchmarkError(f"gold evidence candidate missing: {ident}")
            if candidate["path"] != gold_doc["path"]:
                raise RelevanceBenchmarkError("gold path substituted")
            # Verify the gold *source content* without passing it to the ranker.
            if gold_doc["heading_line"]:
                canonical = gold_source_texts.get(gold_doc["path"])
                if canonical is None:
                    raise RelevanceBenchmarkError("gold heading source not in verified canon")
                lines = canonical.splitlines(keepends=True)
                start = gold_doc["heading_line"] - 1
                if start >= len(lines) or gold_doc["source_anchor"] not in "".join(
                    lines[start:min(len(lines), start+25)]
                ):
                    raise RelevanceBenchmarkError("gold literal is missing at assigned heading")
            else:
                if gold_doc["path"] not in EXTRA:
                    raise RelevanceBenchmarkError("unverified non-heading gold path")
                reference = (root / gold_doc["path"]).read_text(encoding="utf-8")
                if gold_doc["source_anchor"] not in reference:
                    raise RelevanceBenchmarkError("gold reference anchor missing")
            choices = [x["candidate"] for x in ranked["top"]]
            at = choices.index(ident) + 1 if ident in choices else None
            top1_hits += (at == 1)
            top5_hits += (at is not None)
            reciprocal_sum += 1/at if at is not None else 0
            classification = "RELEVANT_SOURCE_LOCATED_FOR_REVIEW" if at else "GOLD_SOURCE_MISSED"
        else:
            open_world_queries += 1
            false_suggestions += bool(ranked["top"])
            at = None
            classification = "NO_ADJUDICATED_GOLD_DO_NOT_INFER_ABSENCE"
        if ranked["knowledge_review_warning_heuristic"]:
            warnings += 1
        if label["cohort"] in (
            "PRIVATE_MESSAGE_UNESTABLISHED", "PRIVATE_WITNESS_UNESTABLISHED",
            "PRIVATE_EXCHANGE_RESTRICTED", "IDENTITY_KNOWLEDGE_FALSE_PREMISE",
            "PRIVATE_EXCHANGE_UNESTABLISHED", "knowledge_sensitive"
        ) and not ranked["knowledge_review_warning_heuristic"]:
            vulnerable_warning_misses += 1
        results.append({
            "id": query["id"],
            "cohort": label["cohort"],
            "gold_type": label["relevance"],
            "gold_rank_in_top5": at,
            "classification": classification,
            "top_candidate": ranked["top"][0]["candidate"] if ranked["top"] else None,
            "warning_heuristic": ranked["knowledge_review_warning_heuristic"],
            "answer_authorized": False,
            "character_knowledge_granted": False,
        })
    if (relevant, open_world_queries) != (20, 10):
        raise RelevanceBenchmarkError("gold cohort counts drifted")
    return {
        "status": "MEASURED_BASELINE_NOT_READY_FOR_RUNTIME",
        "authority_mode": "preview_only",
        "cutover_status": "BLOCKED",
        "actionable_routes": False,
        "observed_main_sha": OBSERVED_MAIN,
        "candidate_count": len(corpus),
        "queries": len(queries),
        "gold_with_relevant_source": relevant,
        "no_adjudicated_source_in_scope": open_world_queries,
        "recall_at_1_among_20_gold": round(top1_hits / relevant, 4),
        "recall_at_5_among_20_gold": round(top5_hits / relevant, 4),
        "mrr_at_5_among_20_gold": round(reciprocal_sum / relevant, 4),
        "no_gold_queries_with_nonempty_top1": false_suggestions,
        "heuristic_knowledge_warnings": warnings,
        "high_risk_warning_misses_in_authored_subset": vulnerable_warning_misses,
        "external_blind_annotator": False,
        "real_user_query_sample": False,
        "generalized_quality_claim": False,
        "answer_generation_tested": False,
        "token_usage_measured": False,
        "network_latency_measured": False,
        "story_answers_authorized": 0,
        "knowledge_disclosures_authorized": 0,
        "gold_was_absent_from_ranking_input": True,
        "per_query": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-main-sha")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = evaluate(independently_verified_main_sha=args.live_main_sha)
        if args.summary:
            result.pop("per_query", None)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == "MEASURED_BASELINE_NOT_READY_FOR_RUNTIME" else 2
    except (RelevanceBenchmarkError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
