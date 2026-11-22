"""Authenticated loopback-only, read-only discovery HTTP API.

The index is private and owner-facing, not a character knowledge grant.
No arbitrary SQL, paths on disk, Git refs, builds, or mutation routes.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hmac
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import time
from urllib.parse import parse_qs

from .discovery import connect, search_db
from .structured_discovery import entities, events
from .profile_discovery import profile
from .hybrid_discovery import QueryProvider, capabilities, ranked_search
from .fact_discovery import relationships, knowledge
from .temporal_discovery import temporal_nodes, chronology
from .bitemporal_discovery import revisions, assertion_history, fact_at, compare_assertions
from .knowledge_history import knowledge_history, knowledge_at
from .branch_history import branch_history, branch_matches, compare_branches

VERSION="1"
MAX_TARGET=8192
MAX_RESPONSE=2*1024*1024
MAX_LIMIT=100
MAX_OFFSET=100000
TOKEN_ENV="PATHWEAVE_DISCOVERY_TOKEN"
CODEX_ASSETS={
    "/":("index.html","text/html; charset=utf-8"),
    "/codex":("index.html","text/html; charset=utf-8"),
    "/codex/":("index.html","text/html; charset=utf-8"),
    "/codex/style.css":("style.css","text/css; charset=utf-8"),
    "/codex/app.js":("app.js","text/javascript; charset=utf-8"),
}
CODEX_ROOT=Path(__file__).with_name("codex")
CSP="default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'"
SHA=re.compile(r"[0-9a-f]{40}")


class APIError(ValueError):
    def __init__(self,status,code,message):
        super().__init__(message)
        self.status,self.code,self.message=status,code,message


def _bad():
    return APIError(400,"invalid_request","Invalid or missing query parameters.")


def _text(value):
    if not isinstance(value,str) or not value.strip() or len(value)>1024 or any(ord(c)<32 for c in value):
        raise _bad()
    return value


def _sha(value):
    if not SHA.fullmatch(value):
        raise _bad()
    return value


def _bool(value):
    if value not in ("true","false"):
        raise _bad()
    return value=="true"


def _int(value,lo,hi):
    if not re.fullmatch(r"[0-9]{1,6}",value) or not lo<=int(value)<=hi:
        raise _bad()
    return int(value)


def _choice(*choices):
    def check(value):
        if value not in choices:
            raise _bad()
        return value
    return check


def _limit(value):
    return _int(value,1,MAX_LIMIT)


def _offset(value):
    return _int(value,0,MAX_OFFSET)


def _weight(value):
    if not re.fullmatch(r"0\.[1-9][0-9]{0,2}",value) or not 0.1<=float(value)<=0.9:
        raise _bad()
    return float(value)


def _ranked(db,**kwargs):
    # query_index supplies server-owned provider and revision.
    raise RuntimeError("ranked search must use the bound query dispatcher")


def _query(value):
    value=_text(value)
    if len(value)>512 or not 1<=len(re.findall(r"\w+",value))<=32:
        raise _bad()
    return value


@dataclass(frozen=True)
class Field:
    convert: object=_text
    required: bool=False
    default: object=None
    target: str|None=None


def req(convert=_text,target=None):
    return Field(convert,True,target=target)


def opt(convert=_text,default=None,target=None):
    return Field(convert,False,default,target)


C={"canon":opt()}
L={"limit":opt(_limit,20)}
P={**L,"offset":opt(_offset,0)}
R={"recorded_at":opt(_sha)}


def _health(db):
    meta=dict(db.execute("SELECT key,value FROM metadata"))
    return {"commit":meta["commit"],"authority":"discovery_only",
            "primary":meta["primary"],"canons":json.loads(meta["canons"]),
            "schemas":{k:v for k,v in meta.items() if k=="schema" or k.endswith("_schema")},
            "api_version":VERSION,"endpoints":sorted(ROUTES)}


def _record(db,path,locator,canon=None,include_shared=False):
    meta=dict(db.execute("SELECT key,value FROM metadata"))
    canon=(canon or meta["primary"]).upper()
    if canon not in json.loads(meta["canons"]):
        raise _bad()
    row=db.execute("""SELECT r.locator,r.kind,r.title,r.role,r.message_number,
          r.line_start,r.line_end,r.byte_start,r.byte_end,r.body,
          s.path,s.canon,s.authority,s.package_id,s.classification,s.hash_verified,s.coverage,s.blob
          FROM record r JOIN source s ON s.path=r.path
          WHERE r.path=? AND r.locator=? AND (s.canon=? OR (? AND s.canon='SHARED'))""",
          (path,locator,canon,int(include_shared))).fetchone()
    if not row:
        raise APIError(404,"record_not_found","Indexed record not found in the selected scope.")
    return {"commit":meta["commit"],"canon":canon,"authority":"discovery_only","record":dict(row)}


def _page(fn,field="results"):
    """Page existing exact historical result collections without changing their meaning."""
    def call(db,limit=20,offset=0,**kwargs):
        data=fn(db,**kwargs)
        rows=data[field]
        data[field]=rows[offset:offset+limit]
        data["pagination"]={"limit":limit,"offset":offset,"total":len(rows),
                            "next_offset":offset+limit if offset+limit<len(rows) else None}
        return data
    return call


# Only explicit route/parameter pairs are accepted. No dynamic function
# lookup or user-selected SQL identifiers.
ROUTES={
    "/v1/health":(_health,{}),
    "/v1/search":(search_db,{**C,**L,"q":req(_query,"query"),
        "kind":opt(_choice("canon","reference","chapter","event_index","message","transcript_shard")),
        "role":opt(_choice("user","assistant")),"package":opt(),
        "include_shared":opt(_bool,False),"phrase":opt(_bool,False)}),
    "/v1/ranked-search":(_ranked,{**C,**L,"q":req(_query,"query"),
        "mode":opt(_choice("hybrid","semantic"),"hybrid"),
        "kind":opt(_choice("canon","reference","chapter","event_index","message","transcript_shard")),
        "role":opt(_choice("user","assistant")),"package":opt(),
        "include_shared":opt(_bool,False),"allow_partial":opt(_bool,False),
        "lexical_weight":opt(_weight,0.5)}),
    "/v1/record":(_record,{**C,"path":req(),"locator":req(),"include_shared":opt(_bool,False)}),
    "/v1/entities":(entities,{**C,**L,"name":opt(),"scope":opt()}),
    "/v1/profile":(profile,{**C,**L,"entity_id":req(),"scope":opt()}),
    "/v1/events":(events,{**C,**L,"family":opt(_choice("fight","experiment")),
        **{k:opt() for k in ("participant","entity_id","tag","event_id","kind","status")}}),
    "/v1/relationships":(relationships,{**C,**L,"entity_id":opt(),"other_id":opt()}),
    "/v1/knowledge":(knowledge,{**C,**L,"entity_id":opt(),"fact_id":opt(),"q":opt(_query,target="query")}),
    "/v1/temporal-nodes":(temporal_nodes,{**C,**P,"node_id":opt(),
        "kind":opt(_choice("chapter","fight","experiment","milestone"))}),
    "/v1/chronology":(chronology,{**C,"left":req(),"right":req(),
        "basis":opt(_choice("story","chapter","transcript"),"story")}),
    "/v1/temporal-revisions":(_page(revisions),P),
    "/v1/temporal-assertions":(_page(assertion_history),{**C,**R,**P,"subject":opt(),"predicate":opt()}),
    "/v1/fact-at":(fact_at,{**C,**R,"subject":req(),"predicate":req(),"event":req(target="at_event")}),
    "/v1/compare-assertions":(_page(compare_assertions,"changes"),{**C,**P,
        "before":req(_sha),"after":req(_sha),"subject":opt(),"predicate":opt()}),
    "/v1/knowledge-history":(_page(knowledge_history),{**C,**R,**P,"holder":opt(),"fact":opt()}),
    "/v1/knowledge-at":(knowledge_at,{**C,**R,"holder":req(),"fact":req(),"event":req()}),
    "/v1/branch-history":(branch_history,R),
    "/v1/branch-matches":(branch_matches,{**C,**R,**P,"node_id":opt(),"other_canon":opt()}),
    "/v1/compare-branches":(compare_branches,{**R,"knowledge":opt(_bool,False),
        **{k:req() for k in ("left_canon","left_event","right_canon","right_event","subject","predicate")}}),
}


def _params(target):
    if (not isinstance(target,str) or len(target)>MAX_TARGET or not target.startswith("/")
        or target.startswith("//") or "#" in target or any(ord(c)<32 for c in target)):
        raise _bad()
    path,_,query=target.partition("?")
    if path not in ROUTES:
        raise APIError(404,"unknown_endpoint","Unknown API endpoint.")
    if re.search(r"%(?![0-9a-fA-F]{2})",query):
        raise _bad()
    try:
        args=parse_qs(query,keep_blank_values=True,strict_parsing=True,
                      encoding="utf-8",errors="strict",max_num_fields=24)
    except (ValueError,UnicodeError):
        raise _bad() from None
    fn,fields=ROUTES[path]
    if set(args)-set(fields) or any(len(v)!=1 for v in args.values()):
        raise _bad()
    kwargs={}
    for name,field in fields.items():
        if name not in args and field.required:
            raise _bad()
        kwargs[field.target or name]=field.convert(args[name][0]) if name in args else field.default
    return fn,kwargs


def query_index(db_path,target,expected_commit,provider=None):
    """One read-only snapshot per request, including the current revision guard."""
    fn,kwargs=_params(target)
    _sha(expected_commit)
    db=None
    try:
        db=connect(Path(db_path),readonly=True)
        db.execute("PRAGMA query_only=ON")
        db.execute("PRAGMA busy_timeout=1500")
        deadline=time.monotonic()+5
        db.set_progress_handler(lambda: int(time.monotonic()>deadline),10000)
        db.execute("BEGIN")
        metadata=dict(db.execute("SELECT key,value FROM metadata"))
        if metadata.get("commit")!=expected_commit:
            raise APIError(409,"revision_mismatch","Served index revision changed; restart with an explicitly selected commit.")
        try:
            if fn is _ranked:
                if not capabilities(db,expected_commit,provider)["available"]:
                    raise APIError(503,"semantic_unavailable","Semantic search is not configured or its vector index is stale.")
                try:
                    data=ranked_search(db,expected_commit,provider,**kwargs)
                except (ValueError,KeyError):
                    raise APIError(400,"ranked_query_unavailable","Invalid search scope, insufficient vector coverage, or incompatible query embedding.") from None
            else:
                data=fn(db,**kwargs)
                if fn is _health:
                    data["semantic"]=capabilities(db,expected_commit,provider)
        except APIError:
            raise
        except (ValueError,KeyError):
            raise APIError(400,"query_not_resolved","Invalid scope, identity, event, or unavailable historical revision.") from None
        return {"api_version":VERSION,"indexed_commit":expected_commit,
                "authority":"discovery_only","data":data}
    except sqlite3.Error:
        raise APIError(503,"index_unavailable","Index unavailable, busy, incompatible, or query budget exceeded.") from None
    finally:
        if db is not None:
            db.close()


def _encode(payload):
    raw=json.dumps(payload,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode("utf-8")
    if len(raw)>MAX_RESPONSE:
        raise APIError(413,"response_too_large","Response exceeds size budget; narrow the query or limit.")
    return raw


class DiscoveryHandler(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.0"
    server_version="PathweaveDiscovery/1"
    sys_version=""

    def log_message(self,*args):
        # Never put private query strings, headers, or excerpts in access logs.
        pass

    def _send(self,status,payload):
        raw=_encode(payload)
        self.send_response(status)
        self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(raw)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("X-Frame-Options","DENY")
        self.send_header("Connection","close")
        self.end_headers()
        self.wfile.write(raw)

    def _error(self,e):
        self._send(e.status,{"api_version":VERSION,"error":{"code":e.code,"message":e.message}})

    def send_error(self,code,message=None,explain=None):
        # Also hide raw request targets from the default HTML error handler.
        self._error(APIError(code,"http_error","HTTP request rejected."))

    def _guard(self,authenticate=True):
        port=self.server.server_address[1]
        hosts={f"127.0.0.1:{port}",f"localhost:{port}"}
        values=self.headers.get_all("Host",[])
        if len(values)!=1 or values[0] not in hosts:
            raise APIError(403,"host_rejected","Loopback host required.")
        origins=self.headers.get_all("Origin",[])
        if origins and (len(origins)!=1 or origins[0]!="http://"+values[0]):
            raise APIError(403,"origin_rejected","Cross-origin requests are not allowed.")
        if authenticate:
            auth=self.headers.get_all("Authorization",[])
            expected=("Bearer "+self.server.token).encode("ascii")
            if len(auth)!=1 or not hmac.compare_digest(auth[0].encode("utf-8"),expected):
                raise APIError(401,"unauthorized","Bearer authorization required.")
        if self.headers.get("Transfer-Encoding") or self.headers.get("Content-Length","0")!="0":
            raise _bad()

    def _codex(self):
        # Static shell only. No token, index metadata or private corpus data
        # embedded; explicit fixed path allowlist, no directory browsing.
        self._guard(authenticate=False)
        filename,mime=CODEX_ASSETS[self.path]
        raw=(CODEX_ROOT/filename).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type",mime)
        self.send_header("Content-Length",str(len(raw)))
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Security-Policy",CSP)
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("X-Frame-Options","DENY")
        self.send_header("Connection","close")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        try:
            if self.path in CODEX_ASSETS:
                self._codex()
                return
            self._guard()
            self._send(200,query_index(self.server.db_path,self.path,self.server.expected_commit,self.server.query_provider))
        except APIError as exc:
            self._error(exc)
        except (OSError,ConnectionError):
            return
        except Exception:
            self._error(APIError(500,"internal_error","Request failed."))

    def _unsupported(self):
        self._error(APIError(405,"method_not_allowed","Only GET is supported."))

    do_POST=do_PUT=do_PATCH=do_DELETE=do_OPTIONS=do_HEAD=_unsupported


class DiscoveryServer(HTTPServer):
    # Local private tool, deliberately single threaded and bounded. A future
    # authenticated deployment needs a separate security review.
    allow_reuse_address=True

    def get_request(self):
        sock,address=super().get_request()
        sock.settimeout(5)
        return sock,address


def make_server(db_path,expected_commit,token,port=8765,query_provider=None):
    if not isinstance(token,str) or not re.fullmatch(r"[!-~]{32,256}",token):
        raise ValueError("configure a 32–256 character ASCII bearer token")
    if not isinstance(port,int) or not 0<=port<=65535:
        raise ValueError("invalid port")
    if query_provider is not None and not isinstance(query_provider,QueryProvider):
        raise ValueError("invalid query provider configuration")
    query_index(db_path,"/v1/health",expected_commit,query_provider)
    server=DiscoveryServer(("127.0.0.1",port),DiscoveryHandler)
    server.db_path=Path(db_path).resolve()
    server.expected_commit=expected_commit
    server.token=token
    server.query_provider=query_provider
    return server


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    p.add_argument("--commit",required=True,help="Full SHA of the served index")
    p.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    token=os.environ.get(TOKEN_ENV,"")
    with make_server(a.db,a.commit,token,a.port) as server:
        print(json.dumps({"listen":"127.0.0.1","port":server.server_address[1],
                          "commit":a.commit,"api_version":VERSION}),flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__=="__main__":
    main()
