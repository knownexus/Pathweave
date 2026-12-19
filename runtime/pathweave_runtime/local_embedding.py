"""Explicit offline CPU adapter for a trusted local E5-small-v2 snapshot.

Optional torch/transformers dependencies, imported only on explicit use.
No model downloads or remote-code loading. Acquire model/dependencies
separately; model directory must be trusted and treated as immutable.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import time

from .annotation_review import digest, _write_private
from .discovery import connect
from .hybrid_discovery import QueryProvider
from .vector_discovery import initialize, prepare, embed_batch, import_batch, status, _normal

MODEL="intfloat/e5-small-v2"
DIMENSION=384
MAX_TOKENS=512
PROTOCOL="e5-query-passage-mean-pool-cpu-f32-v1"


def model_fingerprint(path):
    """Hash actual local file bytes, not a mutable remote model alias."""
    path=Path(path).resolve(strict=True)
    if not path.is_dir() or not (path/"config.json").is_file() or not (path/"model.safetensors").is_file():
        raise ValueError("provide a local E5 snapshot containing config.json and model.safetensors")
    files=[]
    for entry in sorted(path.rglob("*")):
        if ".git" in entry.relative_to(path).parts:
            continue
        if entry.is_file():
            rel=entry.relative_to(path).as_posix()
            h=hashlib.sha256()
            with entry.open("rb") as handle:
                for part in iter(lambda:handle.read(1024*1024),b""):
                    h.update(part)
            files.append([rel,h.hexdigest()])
    return digest(files)


class LocalE5:
    def __init__(self,path):
        path=Path(path).resolve(strict=True)
        fingerprint=model_fingerprint(path)
        # Set offline flags before importing model libraries.
        os.environ["HF_HUB_OFFLINE"]="1"
        os.environ["TRANSFORMERS_OFFLINE"]="1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"]="1"
        import torch
        import transformers
        from transformers import AutoTokenizer, AutoModel
        self.torch=torch
        self.tokenizer=AutoTokenizer.from_pretrained(str(path),local_files_only=True,trust_remote_code=False)
        self.model=AutoModel.from_pretrained(str(path),local_files_only=True,trust_remote_code=False,
                                            use_safetensors=True).to(device="cpu",dtype=torch.float32).eval()
        if self.model.config.hidden_size!=DIMENSION or self.model.config.model_type!="bert":
            raise ValueError("model does not match expected E5-small-v2 architecture")
        # The caller supplies authentic weights. Architecture validation
        # alone cannot prove a directory really contains E5-small-v2.
        self.config={"candidate":MODEL,"files_sha256":fingerprint,"protocol":PROTOCOL,
                     "torch":str(torch.__version__),"transformers":transformers.__version__,
                     "machine":platform.machine(),"threads":torch.get_num_threads(),
                     "max_tokens":MAX_TOKENS,"dimension":DIMENSION}
        self.label="local-e5-small-v2:"+digest(self.config)
        self.reset_metrics()

    def reset_metrics(self):
        self.metrics={"inputs":0,"input_characters":0,"input_tokens":0,
                      "encoded_tokens":0,"truncated_inputs":0,"embedding_seconds":0.0}

    def _encode(self,texts,prefix):
        if not isinstance(texts,list) or not 1<=len(texts)<=128 or any(not isinstance(t,str) or len(t)>100000 for t in texts):
            raise ValueError("invalid local embedding input batch")
        start=time.perf_counter()
        inputs=[prefix+t for t in texts]
        full=self.tokenizer(inputs,add_special_tokens=True,truncation=False,padding=False,verbose=False)["input_ids"]
        lengths=[len(ids) for ids in full]
        batch=self.tokenizer(inputs,max_length=MAX_TOKENS,padding=True,truncation=True,return_tensors="pt")
        with self.torch.inference_mode():
            output=self.model(**batch).last_hidden_state
            mask=batch["attention_mask"].unsqueeze(-1).bool()
            pooled=output.masked_fill(~mask,0).sum(dim=1)/mask.sum(dim=1).clamp_min(1)
            vectors=self.torch.nn.functional.normalize(pooled,p=2,dim=1).tolist()
        self.metrics["inputs"]+=len(inputs)
        self.metrics["input_characters"]+=sum(map(len,inputs))
        self.metrics["input_tokens"]+=sum(lengths)
        self.metrics["encoded_tokens"]+=sum(min(n,MAX_TOKENS) for n in lengths)
        self.metrics["truncated_inputs"]+=sum(n>MAX_TOKENS for n in lengths)
        self.metrics["embedding_seconds"]+=time.perf_counter()-start
        return [list(_normal(v,DIMENSION)) for v in vectors]

    def documents(self,texts):
        return self._encode(texts,"passage: ")

    def query(self,text):
        return self._encode([text],"query: ")[0]

    def provider(self):
        return QueryProvider(self.label,self.query)


def populate(db_path,sha,adapter,canon=None,include_shared=False,batch_size=16,max_batches=10):
    """Process bounded missing batches, committing each before advancing."""
    if type(max_batches) is not int or not 1<=max_batches<=10000 or not 1<=batch_size<=128:
        raise ValueError("invalid local indexing budget")
    start=time.perf_counter()
    adapter.reset_metrics()
    added=0
    batches=0
    for _ in range(max_batches):
        with connect(Path(db_path),readonly=True) as db:
            db.execute("BEGIN")
            p=prepare(db,sha,adapter.label,DIMENSION,canon,include_shared,batch_size)
        if not p["items"]:
            break
        result=import_batch(db_path,p,embed_batch(p,adapter.documents))
        added+=result["added"]
        batches+=1
    with connect(Path(db_path),readonly=True) as db:
        db.execute("BEGIN")
        state=status(db,sha,adapter.label,canon,include_shared)
        cache_bytes=db.execute("SELECT coalesce(sum(length(vector)),0) FROM vector_embedding WHERE label=?",(adapter.label,)).fetchone()[0]
    elapsed=time.perf_counter()-start
    return {**state,"batches":batches,"new_cached_inputs":added,"cache_vector_bytes":cache_bytes,
            "elapsed_seconds":elapsed,"telemetry":dict(adapter.metrics),
            "new_inputs_per_second":added/elapsed if elapsed else None,
            "provider_api_cost":0,"cost_note":"Local CPU path only; electricity, hardware and operator time not measured."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--ref",required=True)
    p.add_argument("--model-dir",type=Path,required=True)
    sub=p.add_subparsers(dest="command",required=True)
    index=sub.add_parser("populate")
    index.add_argument("--canon")
    index.add_argument("--include-shared",action="store_true")
    index.add_argument("--batch-size",type=int,default=16)
    index.add_argument("--max-batches",type=int,default=10)
    index.add_argument("--initialize",action="store_true")
    index.add_argument("--out",type=Path,required=True)
    serve=sub.add_parser("serve")
    serve.add_argument("--port",type=int,default=8765)
    ev=sub.add_parser("evaluate")
    ev.add_argument("--repo",type=Path,default=Path("."))
    ev.add_argument("--k",type=int,default=10)
    ev.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    model=LocalE5(a.model_dir)
    if a.command=="populate":
        if a.initialize:
            initialize(a.db,a.ref)
        report=populate(a.db,a.ref,model,a.canon,a.include_shared,a.batch_size,a.max_batches)
        _write_private(a.out,report)
        print(json.dumps(report))
    elif a.command=="evaluate":
        from .canon import GitSnapshot
        from .retrieval_eval import evaluate
        snap=GitSnapshot.from_ref(a.repo,a.ref)
        with connect(a.db,readonly=True) as db:
            db.execute("BEGIN")
            report=evaluate(db,snap,model.provider(),k=a.k)
        report["query_embedding_telemetry"]=dict(model.metrics)
        _write_private(a.out,report)
        print(json.dumps(report["summary"]))
    else:
        from .discovery_api import make_server,TOKEN_ENV
        with make_server(a.db,a.ref,os.environ.get(TOKEN_ENV,""),a.port,model.provider()) as server:
            print(json.dumps({"port":server.server_address[1],"commit":a.ref,"model":model.label}),flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


if __name__=="__main__":
    main()
