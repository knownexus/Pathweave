"""Private, provider-neutral embedding preparation and exact vector retrieval.

No remote calls. Explicit offline batches or an injected embedder. The
lexical index remains the authority for source identity and revision.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import struct

from .annotation_review import digest, _write_private, _pin
from .discovery import connect

CHUNK_SIZE=1800
OVERLAP=200
VERSION="pathweave-vector/v1"
FORMAT="title+newline2+character-window-1800-200/v1"
MAX_DIM=2048
MAX_WORK=150_000_000
MAX_CHUNKS=200_000
SCHEMA="""
CREATE TABLE IF NOT EXISTS vector_manifest(
  id INTEGER PRIMARY KEY CHECK(id=1), commit_sha TEXT NOT NULL, format TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS vector_chunk(
  path TEXT NOT NULL, locator TEXT NOT NULL, char_start INTEGER NOT NULL,
  char_end INTEGER NOT NULL, input_hash TEXT NOT NULL,
  PRIMARY KEY(path,locator,char_start),
  FOREIGN KEY(path,locator) REFERENCES record(path,locator) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS vector_chunk_hash ON vector_chunk(input_hash);
CREATE TABLE IF NOT EXISTS vector_model(
  label TEXT PRIMARY KEY, dimension INTEGER NOT NULL, format TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS vector_embedding(
  label TEXT NOT NULL REFERENCES vector_model(label), input_hash TEXT NOT NULL,
  vector BLOB NOT NULL, PRIMARY KEY(label,input_hash)
);
"""


def _text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _input(title,body,start,end):
    return title+"\n\n"+body[start:end]


def _windows(body):
    for start in range(0,len(body),CHUNK_SIZE-OVERLAP):
        end=min(start+CHUNK_SIZE,len(body))
        if body[start:end].strip():
            yield start,end
        if end==len(body):
            break


def _label(label):
    if not isinstance(label,str) or not label.strip() or len(label)>200 or any(ord(c)<32 for c in label):
        raise ValueError("invalid embedding model label")
    return label


def _dimension(n):
    if type(n) is not int or not 1<=n<=MAX_DIM:
        raise ValueError("invalid embedding dimension")
    return n


def _normal(vector,dimension):
    if not isinstance(vector,(tuple,list)) or len(vector)!=dimension:
        raise ValueError("embedding dimension mismatch")
    if any(type(x) not in (int,float) for x in vector):
        raise ValueError("embedding must contain finite numbers")
    try:
        values=[float(x) for x in vector]
    except OverflowError:
        raise ValueError("embedding must contain finite numbers") from None
    if not all(math.isfinite(x) for x in values):
        raise ValueError("embedding must contain finite numbers")
    scale=max(map(abs,values))
    if scale==0:
        raise ValueError("zero embedding")
    scaled=[x/scale for x in values]
    norm=math.sqrt(math.fsum(x*x for x in scaled))
    return tuple(x/norm for x in scaled)


def _pack(vector,dimension):
    return struct.pack("<"+"f"*dimension,*_normal(vector,dimension))


def _ready(db,sha):
    meta=_pin(db,sha)
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='vector_manifest'").fetchone():
        raise ValueError("vector mapping not initialized")
    row=db.execute("SELECT commit_sha,format FROM vector_manifest WHERE id=1").fetchone()
    if not row or tuple(row)!=(sha,FORMAT):
        raise ValueError("vector mapping stale; initialize at the indexed commit")
    return meta


def initialize(path,sha):
    """Re-map exact chunks at current SHA. Cache survives index rebuilds."""
    db=connect(Path(path))
    try:
        _pin(db,sha)
        db.executescript(SCHEMA)
        with db:
            db.execute("BEGIN IMMEDIATE")
            _pin(db,sha)
            db.execute("DELETE FROM vector_chunk")
            db.execute("DELETE FROM vector_manifest")
            pending=[]
            total=0
            for row in db.execute("SELECT path,locator,title,body FROM record ORDER BY path,byte_start"):
                for start,end in _windows(row["body"]):
                    total+=1
                    if total>MAX_CHUNKS:
                        raise ValueError("chunk mapping exceeds local index budget")
                    pending.append((row["path"],row["locator"],start,end,
                                    _text_hash(_input(row["title"],row["body"],start,end))))
                    if len(pending)>=500:
                        db.executemany("INSERT INTO vector_chunk VALUES(?,?,?,?,?)",pending)
                        pending.clear()
            db.executemany("INSERT INTO vector_chunk VALUES(?,?,?,?,?)",pending)
            db.execute("INSERT INTO vector_manifest VALUES(1,?,?)",(sha,FORMAT))
        return {"commit":sha,"format":FORMAT,"chunks":total}
    finally:
        db.close()


def _model(db,label,dimension=None,create=False):
    label=_label(label)
    row=db.execute("SELECT dimension,format FROM vector_model WHERE label=?",(label,)).fetchone()
    if row is None:
        if not create:
            raise ValueError("embedding model not indexed")
        db.execute("INSERT INTO vector_model VALUES(?,?,?)",(label,_dimension(dimension),FORMAT))
        return dimension
    if row["format"]!=FORMAT or (dimension is not None and row["dimension"]!=_dimension(dimension)):
        raise ValueError("embedding model format or dimension mismatch; use a new label")
    return row["dimension"]


def _scope(meta,canon,include_shared,kind=None,role=None,package=None):
    canon=(canon or meta["primary"]).upper()
    if canon not in json.loads(meta["canons"]):
        raise ValueError("unknown canon")
    if type(include_shared) is not bool:
        raise ValueError("invalid shared scope flag")
    terms=["(s.canon=? OR (? AND s.canon='SHARED'))"]
    args=[canon,int(include_shared)]
    for field,value in (("r.kind",kind),("r.role",role),("s.package_id",package)):
        if value is not None:
            terms.append(field+"=?")
            args.append(value)
    return canon," AND ".join(terms),args


JOIN=""" FROM vector_chunk c JOIN record r ON r.path=c.path AND r.locator=c.locator
 JOIN source s ON s.path=r.path
 LEFT JOIN vector_embedding v ON v.input_hash=c.input_hash AND v.label=? """


def _coverage(db,where,args,label):
    n,k=db.execute("SELECT count(*),count(v.vector)"+JOIN+"WHERE "+where,
                   (label,*args)).fetchone()
    return {"chunks":n,"embedded":k,"missing":n-k,"complete":n==k}


def status(db,sha,label,canon=None,include_shared=False):
    meta=_ready(db,sha)
    _label(label)
    canon,where,args=_scope(meta,canon,include_shared)
    row=db.execute("SELECT dimension,format FROM vector_model WHERE label=?",(label,)).fetchone()
    return {"commit":sha,"canon":canon,"include_shared":include_shared,"model":label,
            "dimension":row["dimension"] if row else None,"format":FORMAT,
            **_coverage(db,where,args,label)}


def prepare(db,sha,label,dimension,canon=None,include_shared=False,limit=32):
    """Next missing distinct inputs. No implicit network/provider access."""
    meta=_ready(db,sha)
    _label(label)
    _dimension(dimension)
    if type(limit) is not int or not 1<=limit<=128:
        raise ValueError("batch limit must be 1 to 128")
    row=db.execute("SELECT dimension,format FROM vector_model WHERE label=?",(label,)).fetchone()
    if row and tuple(row)!=(dimension,FORMAT):
        raise ValueError("model dimension or format mismatch")
    canon,where,args=_scope(meta,canon,include_shared)
    # Select deterministic distinct missing hashes, then retrieve one
    # canon-local exact representative per hash. No arbitrary path input.
    items=[]
    for item in db.execute("SELECT DISTINCT c.input_hash"+JOIN+"WHERE "+where+
                           " AND v.vector IS NULL ORDER BY c.input_hash LIMIT ?",(label,*args,limit)):
        h=item[0]
        rec=db.execute("SELECT c.*,r.title,r.body,s.blob,s.canon"+JOIN+"WHERE "+where+
                       " AND c.input_hash=? ORDER BY c.path,c.locator,c.char_start LIMIT 1",
                       (label,*args,h)).fetchone()
        text=_input(rec["title"],rec["body"],rec["char_start"],rec["char_end"])
        if _text_hash(text)!=h:
            raise ValueError("vector mapping input mismatch")
        items.append({"input_hash":h,"text":text,"path":rec["path"],"locator":rec["locator"],
                      "source_blob":rec["blob"],"char_start":rec["char_start"],"char_end":rec["char_end"]})
    packet={"schema":VERSION,"commit":sha,"format":FORMAT,"model":label,"dimension":dimension,
            "canon":canon,"include_shared":include_shared,"items":items}
    return {**packet,"packet_digest":digest(packet)}


def embed_batch(packet,embedder):
    """Explicit caller-injected callable taking a list of document strings."""
    items=packet["items"]
    values=embedder([i["text"] for i in items]) if items else []
    if not isinstance(values,(list,tuple)) or len(values)!=len(items):
        raise ValueError("provider response count mismatch")
    responses=[{"input_hash":i["input_hash"],"vector":list(_normal(v,packet["dimension"]))}
               for i,v in zip(items,values)]
    return {"schema":VERSION,"packet_digest":packet["packet_digest"],
            "model":packet["model"],"dimension":packet["dimension"],"responses":responses}


def import_batch(path,packet,response):
    """Atomically validate exact pinned inputs and persist normalized floats."""
    if (packet.get("schema")!=VERSION or packet.get("format")!=FORMAT or
        packet.get("packet_digest")!=digest({k:v for k,v in packet.items() if k!="packet_digest"}) or
        response.get("schema")!=VERSION or response.get("packet_digest")!=packet["packet_digest"] or
        response.get("model")!=packet["model"] or response.get("dimension")!=packet["dimension"]):
        raise ValueError("embedding packet binding mismatch")
    items=packet["items"]
    replies=response["responses"]
    if not isinstance(items,list) or not 1<=len(items)<=128 or not isinstance(replies,list) or len(replies)!=len(items):
        raise ValueError("invalid embedding batch size")
    dimension=_dimension(packet["dimension"])
    label=_label(packet["model"])
    seen={}
    for r in replies:
        h=r["input_hash"]
        if h in seen:
            raise ValueError("duplicate embedding response")
        seen[h]=_pack(r["vector"],dimension)
    if len({i["input_hash"] for i in items})!=len(items) or set(seen)!={i["input_hash"] for i in items}:
        raise ValueError("embedding response IDs mismatch")
    db=connect(Path(path))
    added=0
    try:
        with db:
            db.execute("BEGIN IMMEDIATE")
            meta=_ready(db,packet["commit"])
            canon,where,args=_scope(meta,packet["canon"],packet["include_shared"])
            _model(db,label,dimension,create=True)
            for i in items:
                h=i["input_hash"]
                row=db.execute("SELECT c.*,r.title,r.body,s.blob"+JOIN+"WHERE "+where+
                      " AND c.path=? AND c.locator=? AND c.char_start=?",
                      (label,*args,i["path"],i["locator"],i["char_start"])).fetchone()
                if not row or row["input_hash"]!=h or row["blob"]!=i["source_blob"] or row["char_end"]!=i["char_end"]:
                    raise ValueError("embedding source changed or outside selected canon")
                text=_input(row["title"],row["body"],row["char_start"],row["char_end"])
                if text!=i["text"] or _text_hash(text)!=h:
                    raise ValueError("embedding input differs from indexed source")
                old=db.execute("SELECT vector FROM vector_embedding WHERE label=? AND input_hash=?",(label,h)).fetchone()
                if old:
                    if old[0]!=seen[h]:
                        raise ValueError("completed embedding differs; use a new explicit model label")
                else:
                    db.execute("INSERT INTO vector_embedding VALUES(?,?,?)",(label,h,seen[h]))
                    added+=1
            coverage=_coverage(db,where,args,label)
        return {"commit":packet["commit"],"model":label,"canon":canon,"added":added,**coverage}
    finally:
        db.close()


def semantic_search(db,sha,label,query_vector,canon=None,include_shared=False,
                    limit=20,allow_partial=False,kind=None,role=None,package=None):
    """Exact cosine over indexed chunks, best chunk per record. No ANN claim."""
    meta=_ready(db,sha)
    if type(limit) is not int or not 1<=limit<=100 or type(allow_partial) is not bool:
        raise ValueError("invalid result limit or partial flag")
    dimension=_model(db,label)
    q=_normal(query_vector,dimension)
    canon,where,args=_scope(meta,canon,include_shared,kind,role,package)
    coverage=_coverage(db,where,args,label)
    if not coverage["complete"] and not allow_partial:
        raise ValueError("embedding coverage incomplete; finish indexing or explicitly allow partial results")
    if coverage["embedded"]*dimension>MAX_WORK:
        raise ValueError("exact vector scan exceeds local budget; narrow scope")
    # First scan only vectors and stable locators. Fetch evidence text
    # for the final top-k records, not every candidate.
    best={}
    for row in db.execute("SELECT c.path,c.locator,c.char_start,c.char_end,v.vector"+JOIN+
                          "WHERE "+where+" AND v.vector IS NOT NULL",(label,*args)):
        vector=struct.unpack("<"+"f"*dimension,row["vector"])
        score=max(-1.0,min(1.0,math.fsum(a*b for a,b in zip(q,vector))))
        key=(row["path"],row["locator"])
        candidate=(score,row["char_start"],row["char_end"])
        previous=best.get(key)
        if previous is None or (-score,row["char_start"])<(-previous[0],previous[1]):
            best[key]=candidate
    hits=[]
    for (path,locator),(score,start,end) in sorted(best.items(),key=lambda x:(-x[1][0],x[0],x[1][1]))[:limit]:
        row=db.execute("""SELECT r.*,s.canon,s.blob,s.authority,s.package_id,
             s.classification,s.hash_verified,s.coverage FROM record r JOIN source s ON s.path=r.path
             WHERE r.path=? AND r.locator=?""",(path,locator)).fetchone()
        item=dict(row)
        body=item.pop("body")
        item.pop("id",None)
        item.update(score=score,chunk_char_start=start,chunk_char_end=end,excerpt=body[start:end],
                    chunk_byte_start=item["byte_start"]+len(body[:start].encode("utf-8")),
                    chunk_byte_end=item["byte_start"]+len(body[:end].encode("utf-8")),
                    chunk_line_start=item["line_start"]+body.count("\n",0,start),
                    chunk_line_end=item["line_start"]+body.count("\n",0,end-1))
        hits.append(item)
    return {"commit":sha,"canon":canon,"authority":"discovery_only","model":label,
            "format":FORMAT,"ranking":"exact_cosine_best_chunk_per_record",
            "coverage":coverage,"results":hits}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--ref",required=True,help="Full indexed SHA")
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("initialize")
    for name in ("status","prepare","search"):
        cmd=sub.add_parser(name)
        cmd.add_argument("--model",required=True)
        cmd.add_argument("--canon")
        cmd.add_argument("--include-shared",action="store_true")
        if name=="prepare":
            cmd.add_argument("--dimension",type=int,required=True)
            cmd.add_argument("--limit",type=int,default=32)
            cmd.add_argument("--out",type=Path,required=True)
        if name=="search":
            cmd.add_argument("--query-vector",type=Path,required=True)
            cmd.add_argument("--allow-partial",action="store_true")
            cmd.add_argument("--limit",type=int,default=20)
            for flag in ("kind","role","package"):
                cmd.add_argument("--"+flag)
    imp=sub.add_parser("import")
    imp.add_argument("--packet",type=Path,required=True)
    imp.add_argument("--response",type=Path,required=True)
    a=p.parse_args()
    def load(path):
        return json.loads(path.read_text(encoding="utf-8"))
    if a.command=="initialize":
        result=initialize(a.db,a.ref)
    elif a.command=="import":
        packet=load(a.packet)
        if packet["commit"]!=a.ref:
            raise ValueError("import revision mismatch")
        result=import_batch(a.db,packet,load(a.response))
    else:
        db=connect(a.db,readonly=True)
        try:
            db.execute("BEGIN")
            if a.command=="status":
                result=status(db,a.ref,a.model,a.canon,a.include_shared)
            elif a.command=="prepare":
                packet=prepare(db,a.ref,a.model,a.dimension,a.canon,a.include_shared,a.limit)
                _write_private(a.out,packet)
                result={"commit":a.ref,"items":len(packet["items"]),"packet_digest":packet["packet_digest"]}
            else:
                query=load(a.query_vector)
                if query.get("model")!=a.model:
                    raise ValueError("query embedding model label mismatch")
                result=semantic_search(db,a.ref,a.model,query["vector"],a.canon,a.include_shared,
                    a.limit,a.allow_partial,a.kind,a.role,a.package)
        finally:
            db.close()
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
