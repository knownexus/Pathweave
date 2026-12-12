"""Known-anchor retrieval evaluation, not exhaustive relevance judgement."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import statistics
import time

from .annotation_review import digest, _pin, _write_private
from .canon import GitSnapshot
from .discovery import connect, git_files, search_db
from .hybrid_discovery import ranked_search

SUITE_PATH="runtime/discovery/evals/ascendant_retrieval_v1.json"


def load_cases(db,snapshot):
    _pin(db,snapshot.sha)
    suite=json.loads(snapshot.read_text(SUITE_PATH))
    if (suite.get("schema")!="pathweave-retrieval-eval/v1" or
        not re.fullmatch(r"[0-9a-f]{40}",suite.get("source_review_commit","")) or
        not isinstance(suite.get("cases"),list) or not 1<=len(suite["cases"])<=100):
        raise ValueError("invalid retrieval suite")
    blobs=git_files(snapshot)
    seen=set()
    cases=[]
    for case in suite["cases"]:
        ident,canon,query=case["id"],case["canon"],case["query"]
        if ident in seen or not isinstance(query,str) or not 1<=len(query)<=512:
            raise ValueError("invalid retrieval case")
        seen.add(ident)
        if not case["anchors"]:
            raise ValueError("case lacks reviewed anchors")
        targets=[]
        for anchor in case["anchors"]:
            path=anchor["source_path"]
            quote=anchor["quote"]
            src=db.execute("SELECT * FROM source WHERE path=? AND canon=?",(path,canon)).fetchone()
            if not src or src["blob"]!=anchor["source_blob"] or blobs.get(path)!=src["blob"]:
                raise ValueError(f"retrieval evidence drift: {ident}")
            text=snapshot.read_text(path)
            if not isinstance(quote,str) or not quote.strip() or text.count(quote)!=1:
                raise ValueError(f"retrieval evidence absent or ambiguous: {ident}")
            pos=text.index(quote)
            start=len(text[:pos].encode("utf-8"))
            end=start+len(quote.encode("utf-8"))
            rows=db.execute("SELECT locator,body,byte_start,byte_end FROM record WHERE path=? AND byte_start<=? AND byte_end>=?",
                            (path,start,end)).fetchall()
            if len(rows)!=1 or quote not in rows[0]["body"]:
                raise ValueError(f"retrieval anchor not in one indexed record: {ident}")
            targets.append({"path":path,"locator":rows[0]["locator"],"blob":src["blob"],
                            "byte_start":start,"byte_end":end})
        cases.append({**case,"targets":targets})
    return suite,cases


def score_hits(rows,targets,k):
    """Known-anchor matches at record level; semantic snippet coverage separate."""
    seen=set()
    matched=set()
    first=None
    exact_window=0
    for rank,row in enumerate(rows[:k],1):
        key=(row["path"],row["locator"],row["blob"])
        if key in seen:
            raise ValueError("duplicate result record")
        seen.add(key)
        for i,target in enumerate(targets):
            if key!=(target["path"],target["locator"],target["blob"]):
                continue
            matched.add(i)
            if first is None:
                first=rank
            if row.get("chunk_byte_start",target["byte_start"]+1)<=target["byte_start"] and row.get("chunk_byte_end",-1)>=target["byte_end"]:
                exact_window+=1
    return {"hit":first is not None,"first_rank":first,"reciprocal_rank":1/first if first else 0,
            "known_anchor_recall":len(matched)/len(targets),"anchors_found":len(matched),
            "anchors_total":len(targets),"exact_vector_windows_containing_anchor":exact_window}


def evaluate(db,snapshot,provider=None,k=10,allow_partial=False):
    if type(k) is not int or not 1<=k<=100:
        raise ValueError("retrieval k must be 1 to 100")
    suite,cases=load_cases(db,snapshot)
    modes=["lexical"]+(["semantic","hybrid"] if provider is not None else [])
    details=[]
    for case in cases:
        row={"case_id":case["id"],"category":case["category"],"modes":{}}
        for mode in modes:
            start=time.perf_counter()
            if mode=="lexical":
                out=search_db(db,case["query"],canon=case["canon"],limit=k)
            else:
                out=ranked_search(db,snapshot.sha,provider,case["query"],mode=mode,
                                  canon=case["canon"],limit=k,allow_partial=allow_partial)
            elapsed=time.perf_counter()-start
            if out["commit"]!=snapshot.sha or out["canon"]!=case["canon"] or any(h["canon"]!=case["canon"] for h in out["results"]):
                raise ValueError("retrieval evaluation scope mismatch")
            result=score_hits(out["results"],case["targets"],k)
            result.update(seconds=elapsed,coverage=out.get("coverage"),returned=len(out["results"]))
            row["modes"][mode]=result
        details.append(row)
    summary={}
    for mode in modes:
        observations=[c["modes"][mode] for c in details]
        summary[mode]={"known_anchor_hit_rate":statistics.mean(x["hit"] for x in observations),
                       "mrr_at_k":statistics.mean(x["reciprocal_rank"] for x in observations),
                       "mean_known_anchor_recall":statistics.mean(x["known_anchor_recall"] for x in observations),
                       "median_seconds":statistics.median(x["seconds"] for x in observations),
                       "max_seconds":max(x["seconds"] for x in observations),
                       "complete_vector_coverage":all(x["coverage"]["complete"] for x in observations) if mode!="lexical" else None}
    return {"suite":suite["suite"],"suite_digest":digest(suite),"source_review_commit":suite["source_review_commit"],
            "commit":snapshot.sha,"k":k,"cases":len(cases),"model":provider.model if provider else None,
            "allow_partial":allow_partial,"summary":summary,"details":details,
            "interpretation":"Known-anchor record retrieval on a small reused development set. Not exhaustive relevance labels, precision, corpus-wide recall, or a blind test. Latency includes query embedding when applicable."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--repo",type=Path,default=Path("."))
    p.add_argument("--ref",required=True)
    p.add_argument("--k",type=int,default=10)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with connect(a.db,readonly=True) as db:
        db.execute("BEGIN")
        result=evaluate(db,GitSnapshot.from_ref(a.repo,a.ref),k=a.k)
    _write_private(a.out,result)
    print(json.dumps(result["summary"]))


if __name__=="__main__":
    main()
