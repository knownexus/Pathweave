"""Private local Codex management: pinned refresh, diagnosis, embedding and serve.

Linux/macOS local POSIX filesystem only. No Git fetch/checkout/write,
remote deployment, background worker or automatic provider calls.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager, closing
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import tempfile
import time

from .canon import GitSnapshot
from .discovery import build, connect, SCHEMA_VERSION
from .discovery_api import make_server, query_index, TOKEN_ENV
from .vector_discovery import initialize, FORMAT
from .annotation_review import _write_private


def pinned(repo,sha):
    if not isinstance(sha,str) or not re.fullmatch(r"[0-9a-f]{40}",sha):
        raise ValueError("supply an explicitly verified full lowercase commit SHA")
    snapshot=GitSnapshot.from_ref(repo,sha)
    if snapshot.sha!=sha:
        raise ValueError("local commit does not match requested SHA")
    return snapshot


class Workspace:
    def __init__(self,path,repo,create=False):
        self.root=Path(path).expanduser().resolve()
        if self.root.is_relative_to(Path(repo).resolve()):
            raise ValueError("management workspace must be outside the repository")
        if create:
            self.root.mkdir(mode=0o700,parents=False,exist_ok=True)
        if not self.root.exists():
            raise ValueError("workspace missing; run refresh to initialize it")
        info=self.root.stat()
        if not stat.S_ISDIR(info.st_mode) or info.st_uid!=os.getuid() or info.st_mode&0o077:
            raise ValueError("workspace must be an owner-only directory (0700)")
        self.db=self.root/"index.sqlite"

    def check_db(self):
        if self.db.is_symlink():
            raise ValueError("database must not be a symlink")
        if self.db.exists():
            info=self.db.stat()
            if not stat.S_ISREG(info.st_mode) or info.st_uid!=os.getuid() or info.st_mode&0o077:
                raise ValueError("database must be an owner-only regular file")
        for suffix in ("-wal","-shm","-journal"):
            if Path(str(self.db)+suffix).exists() or Path(str(self.db)+suffix).is_symlink():
                raise ValueError("database sidecar exists; stop unmanaged readers/writers and recover before managing")

    @contextmanager
    def locked(self,exclusive=True):
        # The lock is an advisory local coordination mechanism for THIS
        # manager. Existing direct CLI tools do not participate.
        import fcntl
        fd=os.open(self.root/"manager.lock",os.O_RDWR|os.O_CREAT|os.O_NOFOLLOW|os.O_NONBLOCK,0o600)
        try:
            info=os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_uid!=os.getuid() or info.st_mode&0o077:
                raise ValueError("invalid private workspace lock")
            try:
                fcntl.flock(fd,(fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH)|fcntl.LOCK_NB)
            except BlockingIOError:
                raise ValueError("workspace busy; stop the managed Codex or other management operation") from None
            self.check_db()
            yield
        finally:
            os.close(fd)


def _copy(source,target):
    # Use the SQLite backup API, never copy a possibly live database file.
    with closing(connect(source,readonly=True)) as src, closing(connect(target)) as dst:
        src.backup(dst)


def _inspect(db_path,expected_sha,integrity=False):
    if not db_path.exists():
        return {"expected_commit":expected_sha,"indexed_commit":None,"ready":False,"reason":"not_initialized"}
    with closing(connect(db_path,readonly=True)) as db:
        db.execute("BEGIN")
        meta=dict(db.execute("SELECT key,value FROM metadata"))
        actual=meta.get("commit")
        counts={table:db.execute("SELECT count(*) FROM "+table).fetchone()[0]
                for table in ("source","record","discovery_entity","discovery_event","temporal_revision","temporal_assertion","knowledge_transition")}
        has_vectors=db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='vector_manifest'").fetchone()
        mapping=None
        models=[]
        if has_vectors:
            mapping=db.execute("SELECT commit_sha,format FROM vector_manifest WHERE id=1").fetchone()
            models=[dict(r) for r in db.execute("""SELECT m.label,m.dimension,
                   count(e.input_hash) AS cached_inputs,coalesce(sum(length(e.vector)),0) AS vector_bytes
                   FROM vector_model m LEFT JOIN vector_embedding e ON e.label=m.label
                   GROUP BY m.label,m.dimension ORDER BY m.label""")]
        vector_state="absent" if mapping is None else ("current" if tuple(mapping)==(actual,FORMAT) else "stale")
        checked=None
        if integrity:
            checked=(db.execute("PRAGMA quick_check").fetchall()[0][0]=="ok"
                     and db.execute("PRAGMA foreign_key_check").fetchone() is None)
        ready=actual==expected_sha and meta.get("schema")==SCHEMA_VERSION and checked is not False
        return {"expected_commit":expected_sha,"indexed_commit":actual,"ready":ready,
                "reason":None if ready else "revision_schema_or_integrity_mismatch",
                "integrity_checked":integrity,"integrity_ok":checked,
                "primary":meta.get("primary"),"canons":json.loads(meta.get("canons","[]")),
                "counts":counts,"database_bytes":db_path.stat().st_size,
                "vector_mapping":vector_state,"cached_models":models,
                "authority":"discovery_only","live_main_verified":False}


def inspect(workspace,snapshot,integrity=False):
    with workspace.locked(exclusive=False):
        return _inspect(workspace.db,snapshot.sha,integrity)


def _check_ready(db,sha):
    report=_inspect(db,sha,integrity=True)
    if not report["ready"]:
        raise ValueError("staged index readiness check failed")
    health=query_index(db,"/v1/health",sha)
    if health["indexed_commit"]!=sha:
        raise ValueError("staged index API revision check failed")
    return report


def _publish(staged,destination):
    for suffix in ("-wal","-shm","-journal"):
        if Path(str(staged)+suffix).exists() or Path(str(destination)+suffix).exists():
            raise ValueError("SQLite sidecars remain; refusing index replacement")
    # The staged database is closed and on the same private filesystem.
    with staged.open("rb") as handle:
        os.fsync(handle.fileno())
    os.replace(staged,destination)
    fd=os.open(destination.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def refresh(workspace,snapshot,vectors=False):
    """Build and verify a private staged copy before publishing it.

    Existing archives and embedding cache are preserved via SQLite backup.
    A build/validation failure before publication leaves the old index.
    """
    start=time.perf_counter()
    with workspace.locked():
        with tempfile.TemporaryDirectory(prefix=".refresh-",dir=workspace.root) as tmp:
            staged=Path(tmp)/"index.sqlite"
            if workspace.db.exists():
                _copy(workspace.db,staged)
            result=build(snapshot,staged)
            mapping=initialize(staged,snapshot.sha) if vectors else None
            report=_check_ready(staged,snapshot.sha)
            _publish(staged,workspace.db)
    return {"operation":"refresh","build":result,"vector_initialization":mapping,
            "status":report,"elapsed_seconds":time.perf_counter()-start}


def _private_filename(name):
    if (not isinstance(name,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",name)
        or name in ("index.sqlite","manager.lock")
        or name.endswith(("-wal","-shm","-journal"))):
        raise ValueError("supply a separate non-reserved workspace filename")
    return name


def _reject_sidecars(path):
    for suffix in ("-wal","-shm","-journal"):
        candidate=Path(str(path)+suffix)
        if candidate.exists() or candidate.is_symlink():
            raise ValueError("backup sidecar exists; recover the backup separately before use")


def backup(workspace,snapshot,destination):
    """Explicit new backup file; never overwrite an existing copy."""
    destination=Path(destination).expanduser()
    if destination.parent.resolve()!=workspace.root:
        raise ValueError("backup must be directly inside private workspace")
    _private_filename(destination.name)
    if destination.exists() or destination.is_symlink():
        raise ValueError("backup destination must be new")
    with workspace.locked():
        _check_ready(workspace.db,snapshot.sha)
        _reject_sidecars(destination)
        fd=os.open(destination,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        os.close(fd)
        try:
            _copy(workspace.db,destination)
            report=_check_ready(destination,snapshot.sha)
        except Exception:
            destination.unlink(missing_ok=True)
            raise
    return {"operation":"backup","commit":snapshot.sha,"bytes":report["database_bytes"],"destination":destination.name}


def restore(workspace,snapshot,source):
    """Explicitly select the expected archived commit; verify before replace."""
    source=Path(source).expanduser()
    if source.parent.resolve()!=workspace.root or source.is_symlink() or source.name=="index.sqlite":
        raise ValueError("restore source must be a separate private workspace backup")
    _private_filename(source.name)
    info=source.stat()
    if not stat.S_ISREG(info.st_mode) or info.st_uid!=os.getuid() or info.st_mode&0o077:
        raise ValueError("invalid private backup")
    with workspace.locked():
        _reject_sidecars(source)
        with tempfile.TemporaryDirectory(prefix=".restore-",dir=workspace.root) as tmp:
            staged=Path(tmp)/"index.sqlite"
            _copy(source,staged)
            report=_check_ready(staged,snapshot.sha)
            _publish(staged,workspace.db)
    return {"operation":"restore","status":report}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,default=Path("."))
    p.add_argument("--sha",required=True,help="Explicit full locally available, externally verified commit")
    p.add_argument("--workspace",type=Path,required=True)
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("doctor")
    d.add_argument("--integrity",action="store_true")
    r=sub.add_parser("refresh")
    r.add_argument("--vectors",action="store_true")
    b=sub.add_parser("backup")
    b.add_argument("--name",required=True)
    r=sub.add_parser("restore")
    r.add_argument("--name",required=True)
    emb=sub.add_parser("embed")
    emb.add_argument("--model-dir",type=Path,required=True)
    emb.add_argument("--canon")
    emb.add_argument("--include-shared",action="store_true")
    emb.add_argument("--batch-size",type=int,default=16)
    emb.add_argument("--max-batches",type=int,default=10)
    ev=sub.add_parser("evaluate")
    ev.add_argument("--model-dir",type=Path)
    ev.add_argument("--k",type=int,default=10)
    ev.add_argument("--out",required=True,help="New report filename in workspace")
    sv=sub.add_parser("serve")
    sv.add_argument("--model-dir",type=Path)
    sv.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    try:
        snap=pinned(a.repo,a.sha)
        ws=Workspace(a.workspace,a.repo,create=a.command=="refresh")
        def private_name(name):
            return ws.root/_private_filename(name)
        if a.command=="doctor":
            result=inspect(ws,snap,a.integrity)
        elif a.command=="refresh":
            result=refresh(ws,snap,a.vectors)
        elif a.command=="backup":
            result=backup(ws,snap,private_name(a.name))
        elif a.command=="restore":
            result=restore(ws,snap,private_name(a.name))
        else:
            with ws.locked():
                _check_ready(ws.db,snap.sha)
                model=None
                if a.model_dir is not None:
                    from .local_embedding import LocalE5
                    model=LocalE5(a.model_dir)
                if a.command=="embed":
                    from .local_embedding import populate
                    initialize(ws.db,snap.sha)
                    result=populate(ws.db,snap.sha,model,a.canon,a.include_shared,a.batch_size,a.max_batches)
                elif a.command=="evaluate":
                    from .retrieval_eval import evaluate
                    with closing(connect(ws.db,readonly=True)) as db:
                        db.execute("BEGIN")
                        result=evaluate(db,snap,model.provider() if model else None,k=a.k)
                    _write_private(private_name(a.out),result)
                    result={k:v for k,v in result.items() if k!="details"}
                else:
                    provider=model.provider() if model else None
                    health=query_index(ws.db,"/v1/health",snap.sha,provider)["data"]
                    if provider is not None and not health["semantic"]["available"]:
                        raise ValueError("configured model cache unavailable; run embed first")
                    with make_server(ws.db,snap.sha,os.environ.get(TOKEN_ENV,""),a.port,provider) as server:
                        print(json.dumps({"url":f"http://127.0.0.1:{server.server_address[1]}/codex/",
                             "commit":snap.sha,"semantic":health["semantic"],"authority":"discovery_only"}),flush=True)
                        try:
                            server.serve_forever()
                        except KeyboardInterrupt:
                            pass
                    return 0
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 1 if a.command=="doctor" and not result["ready"] else 0
    except (ValueError,RuntimeError,OSError,sqlite3.Error) as exc:
        # CLI is local, but avoid printing paths/source excerpts from deep
        # runtime errors into logs. Explicit user input errors stay visible.
        p.exit(2,f"Management operation failed ({type(exc).__name__}): {str(exc)[:240]}\n")


if __name__=="__main__":
    raise SystemExit(main())
