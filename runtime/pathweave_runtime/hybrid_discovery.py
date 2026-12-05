"""Bounded rank fusion over a single pinned discovery read transaction."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable

from .discovery import search_db
from .vector_discovery import semantic_search, status, _label, _normal, _model, _ready, _scope, _coverage

RRF_K=60
MAX_CANDIDATES=100


@dataclass(frozen=True)
class QueryProvider:
    """Explicit trusted host configuration, never a request-selected provider.

    Callable must return a query embedding in the document cache's exact
    model/configuration space, with appropriate query instructions.
    Host is responsible for provider privacy and bounded execution.
    """
    model: str
    embed: Callable[[str], list[float]]

    def __post_init__(self):
        _label(self.model)
        if not callable(self.embed):
            raise ValueError("query embedder must be callable")


def _weights(lexical_weight):
    if type(lexical_weight) not in (int,float) or not math.isfinite(lexical_weight) or not 0.1<=lexical_weight<=0.9:
        raise ValueError("lexical weight must be between 0.1 and 0.9")
    return float(lexical_weight),1-float(lexical_weight)


def fuse(lexical,semantic,limit=20,lexical_weight=0.5):
    """Ranks (1-based), not BM25 or cosine magnitudes, are combined."""
    lw,sw=_weights(lexical_weight)
    if type(limit) is not int or not 1<=limit<=100:
        raise ValueError("invalid result limit")
    combined={}
    for channel,rows in (("lexical",lexical),("semantic",semantic)):
        seen=set()
        for rank,hit in enumerate(rows,1):
            key=(hit["path"],hit["locator"])
            if key in seen:
                raise ValueError("duplicate record in search channel")
            seen.add(key)
            row=combined.setdefault(key,{"hit":dict(hit),"ranks":{},"scores":{},"excerpts":{}})
            original=row["hit"]
            if (hit["blob"],hit["canon"])!=(original["blob"],original["canon"]):
                raise ValueError("search channels disagree on source provenance")
            row["ranks"][channel]=rank
            row["scores"][channel]=hit["score"]
            row["excerpts"][channel]=hit["excerpt"]
            # Prefer exact semantic window for the primary excerpt while
            # retaining lexical snippet and both original channel scores.
            if channel=="semantic":
                row["hit"]=dict(hit)
    result=[]
    for row in combined.values():
        hit=row["hit"]
        ranks=row["ranks"]
        score=sum(w/(RRF_K+ranks[c]) for c,w in (("lexical",lw),("semantic",sw)) if c in ranks)
        hit.update(score=score,channel_ranks=ranks,channel_scores=row["scores"],
                   channel_excerpts=row["excerpts"],matched_channels=sorted(ranks))
        result.append(hit)
    return sorted(result,key=lambda r:(-r["score"],r["path"],r["byte_start"],r["locator"]))[:limit]


def capabilities(db,sha,provider=None):
    state={"configured":provider is not None,"available":False,"model":None,
           "reason":"No semantic query provider configured."}
    if provider is None:
        return state
    state["model"]=provider.model
    try:
        _ready(db,sha)
        state["dimension"]=_model(db,provider.model)
    except ValueError:
        state["reason"]="No current vector mapping and compatible model cache."
        return state
    state.update(available=True,reason=None)
    return state


def ranked_search(db,sha,provider,query,mode="hybrid",canon=None,kind=None,role=None,
                  package=None,include_shared=False,limit=20,allow_partial=False,
                  lexical_weight=0.5):
    if mode not in ("hybrid","semantic"):
        raise ValueError("unsupported search mode")
    if not isinstance(query,str) or not query.strip() or len(query)>512:
        raise ValueError("invalid query text")
    if type(limit) is not int or not 1<=limit<=100 or type(allow_partial) is not bool:
        raise ValueError("invalid search bounds")
    lw,sw=_weights(lexical_weight)
    if provider is None:
        raise ValueError("semantic provider unavailable")
    # Check mapping, model, scope and coverage BEFORE handing user data
    # to the explicitly configured callable.
    meta=_ready(db,sha)
    dimension=_model(db,provider.model)
    canon,where,args=_scope(meta,canon,include_shared,kind,role,package)
    coverage=_coverage(db,where,args,provider.model)
    if not coverage["complete"] and not allow_partial:
        raise ValueError("embedding coverage incomplete")
    if not coverage["embedded"]:
        raise ValueError("no embeddings in selected scope")
    from .vector_discovery import MAX_WORK
    if coverage["embedded"]*dimension>MAX_WORK:
        raise ValueError("vector scan exceeds budget")
    vector=_normal(provider.embed(query),dimension)
    depth=min(MAX_CANDIDATES,max(limit,3*limit))
    sem=semantic_search(db,sha,provider.model,vector,canon,include_shared,
                        depth,allow_partial,kind,role,package)
    if mode=="semantic":
        sem["mode"]="semantic"
        sem["candidate_depth"]=depth
        sem["results"]=sem["results"][:limit]
        return sem
    lex=search_db(db,query,canon,kind,role,package,include_shared,depth,False)
    return {"commit":sha,"canon":canon,"authority":"discovery_only",
            "mode":"hybrid","model":provider.model,"ranking":"weighted_reciprocal_rank_fusion",
            "rrf_k":RRF_K,"weights":{"lexical":lw,"semantic":sw},"candidate_depth":depth,
            "coverage":sem["coverage"],"channel_counts":{"lexical":len(lex["results"]),"semantic":len(sem["results"])},
            "results":fuse(lex["results"],sem["results"],limit,lw),
            "interpretation":"Bounded rank fusion; relevance scores are not factual support or character knowledge."}
