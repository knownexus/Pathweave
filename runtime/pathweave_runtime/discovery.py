"""Read-only discovery projection of a pinned Pathweave commit.

This is a search index, not the continuity authority or a character knowledge grant.
Only registered package shards are indexed as transcript evidence.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sqlite3
import subprocess

from .canon import GitSnapshot, Registry
from .evidence import _manifest_parts, _package_registry, _scalar
from .structured_discovery import SCHEMA as STRUCTURED_SCHEMA, rebuild_structured, entities, events
from .fact_discovery import SCHEMA as FACT_SCHEMA, rebuild_facts, relationships, knowledge, compare_knowledge
from .temporal_discovery import SCHEMA as TEMPORAL_SCHEMA, rebuild_temporal, temporal_nodes, chronology
from .bitemporal_discovery import (SCHEMA as BITEMPORAL_SCHEMA, archive_revision,
    revisions, assertion_history, fact_at, compare_assertions)
from .knowledge_history import SCHEMA as KNOWLEDGE_HISTORY_SCHEMA, archive_knowledge, knowledge_history, knowledge_at
from .branch_history import SCHEMA as BRANCH_HISTORY_SCHEMA, archive_branches, branch_history, branch_matches, compare_branches

SCHEMA_VERSION = "1"
ROLE_PATTERNS = (
    re.compile(rb'^\*\*(You|User|ChatGPT|Assistant)\*\*:[ \t]*\r?$', re.M),
    re.compile(rb'^### (USER|ASSISTANT)[ \t]*\r?$', re.M),
    re.compile(rb'^(?:### |\\#\\#\\# |\*\*|\\\*\\\*)?(USER|ASSISTANT|User|Assistant)(?::|\*\*|\\\*\\\*)?[ \t]*\r?$', re.M),
)
ROOT_DOC = re.compile(r"^\d{2}[a-z]?_.+\.md$")
SCHEMA = """
CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS source(
  path TEXT PRIMARY KEY, blob TEXT NOT NULL, signature TEXT NOT NULL,
  canon TEXT NOT NULL, kind TEXT NOT NULL, authority TEXT NOT NULL,
  package_id TEXT, classification TEXT, hash_verified INTEGER NOT NULL,
  coverage TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS record(
  id INTEGER PRIMARY KEY, path TEXT NOT NULL REFERENCES source(path) ON DELETE CASCADE,
  locator TEXT NOT NULL, kind TEXT NOT NULL, title TEXT NOT NULL, body TEXT NOT NULL,
  role TEXT, message_number INTEGER, line_start INTEGER NOT NULL, line_end INTEGER NOT NULL,
  byte_start INTEGER NOT NULL, byte_end INTEGER NOT NULL,
  UNIQUE(path, locator)
);
CREATE INDEX IF NOT EXISTS record_path ON record(path);
CREATE INDEX IF NOT EXISTS source_canon_kind ON source(canon, kind);
CREATE VIRTUAL TABLE IF NOT EXISTS record_fts USING fts5(
  title, body, content='record', content_rowid='id', tokenize='unicode61'
);
CREATE TRIGGER IF NOT EXISTS record_ai AFTER INSERT ON record BEGIN
  INSERT INTO record_fts(rowid,title,body) VALUES(new.id,new.title,new.body);
END;
CREATE TRIGGER IF NOT EXISTS record_ad AFTER DELETE ON record BEGIN
  INSERT INTO record_fts(record_fts,rowid,title,body) VALUES('delete',old.id,old.title,old.body);
END;
"""


@dataclass(frozen=True)
class Source:
    path: str
    blob: str
    canon: str
    kind: str
    authority: str
    package_id: str | None = None
    classification: str | None = None
    sha256: str | None = None
    first: int | None = None
    last: int | None = None
    date: str | None = None

    @property
    def signature(self) -> str:
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()


def git_files(snapshot: GitSnapshot) -> dict[str, str]:
    data = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", "--full-tree", snapshot.sha], cwd=snapshot.repo
    )
    files = {}
    for item in data.split(b"\0"):
        if not item:
            continue
        meta, path = item.split(b"\t", 1)
        mode, kind, blob = meta.decode("ascii").split()
        if kind == "blob" and mode != "120000":
            files[path.decode("utf-8")] = blob
    return files


def authority_for(name: str) -> str:
    if name.startswith("00_CURRENT_STATE"):
        return "save_state"
    if name.startswith("11_LIVE_SESSION_LEDGER"):
        return "ledger_check_pending"
    if name.startswith(("09_", "12_")):
        return "reference_only"
    return "canon_document"


def sources(snapshot: GitSnapshot, files: dict[str, str], registry: Registry):
    """Enumerate active source paths once; do not scan duplicate raw archives."""
    for canon, root in sorted(registry.branches.items()):
        prefix = root + "/"
        for path, blob in sorted(files.items()):
            if not path.startswith(prefix) or not path.endswith(".md"):
                continue
            rel = path[len(prefix):]
            if "/" not in rel and ROOT_DOC.fullmatch(rel):
                yield Source(path, blob, canon, "canon", authority_for(rel))
            elif rel.startswith(("character_sheets/", "skill_sheets/", "reference/",
                                 "economy/", "court_of_shadows/", "vex_inc/")):
                yield Source(path, blob, canon, "reference", "reference_only")
        registry_path = prefix + "transcripts/packages.yaml"
        raw_registry = snapshot.read_text(registry_path)
        packages = _package_registry(raw_registry)
        declared = re.findall(r"^\s+id:\s*(TX-[A-Z]+-\d{8}-\d{3})\s*$", raw_registry, re.M)
        if len(declared) != len(packages) or set(declared) != set(packages):
            raise ValueError(f"unresolved or duplicate package registry entries: {registry_path}")
        for package, rel in sorted(packages.items()):
            manifest_path = prefix + rel
            manifest = snapshot.read_text(manifest_path)
            if (_scalar(manifest, "status") != "immutable"
                    or _scalar(manifest, "transcript_id") != package
                    or _scalar(manifest, "canon") != canon):
                raise ValueError(f"manifest identity/status mismatch: {manifest_path}")
            classification = _scalar(manifest, "classification") or "unknown"
            parts = _manifest_parts(manifest)
            if not parts:
                raise ValueError(f"empty manifest: {manifest_path}")
            expected = 1
            for part in parts:
                if not part.sha256 or not part.messages_start or not part.messages_end:
                    raise ValueError(f"incomplete manifest part: {manifest_path}")
                first, last = int(part.messages_start), int(part.messages_end)
                if first != expected or last < first:
                    raise ValueError(f"noncontiguous message range: {manifest_path}")
                expected = last + 1
                if PurePosixPath(part.file).name != part.file:
                    raise ValueError(f"unsafe shard name: {part.file}")
                path = str(PurePosixPath(manifest_path).parent / part.file)
                blob = files[path]
                if part.git_blob and blob != part.git_blob:
                    raise ValueError(f"manifest blob mismatch: {path}")
                yield Source(path, blob, canon, "transcript", "historical_evidence",
                             package, classification, part.sha256, first, last,
                             _scalar(manifest, "date"))
    for path, blob in sorted(files.items()):
        if path.startswith("chapters/") and path.endswith(".md"):
            yield Source(path, blob, "SHARED", "chapter", "historical_chapter")
        elif path in ("reference/FIGHT_INDEX.md", "reference/EXPERIMENT_INDEX.md"):
            yield Source(path, blob, "SHARED", "event_index", "reference_only")


def message_spans(data: bytes, first: int, last: int):
    """Match the importer role syntax and require the manifest's exact count.

    Unstructured or ambiguous shards remain searchable at shard level, never
    receive invented message ordinals, and expose their reduced coverage.
    """
    for pattern in ROLE_PATTERNS:
        matches = list(pattern.finditer(data))
        if len(matches) != last - first + 1:
            continue
        spans = []
        for i, match in enumerate(matches):
            end = matches[i+1].start() if i+1 < len(matches) else len(data)
            role = "user" if match.group(1).lower() in (b"you", b"user") else "assistant"
            spans.append((first+i, role, match.start(), end))
        return spans
    return []


def sections(data: bytes):
    # Preserve heading and full section bytes. Heading-like text in Markdown is
    # a discovery boundary only, not a semantic assertion.
    heads = list(re.finditer(rb"^#{1,6}[ \t]+(.+?)[ \t]*\r?$", data, re.M))
    starts = [(h.start(), h.group(1).decode("utf-8")) for h in heads]
    if not starts or starts[0][0] != 0:
        starts.insert(0, (0, "Preamble"))
    for i, (start, title) in enumerate(starts):
        end = starts[i+1][0] if i+1 < len(starts) else len(data)
        if end > start:
            yield title, start, end


def _insert(db, source, data, locator, kind, title, start, end, role=None, number=None):
    line_start = data.count(b"\n", 0, start) + 1
    line_end = data.count(b"\n", 0, end) + (not data[:end].endswith(b"\n"))
    db.execute(
        """INSERT INTO record(path,locator,kind,title,body,role,message_number,
                              line_start,line_end,byte_start,byte_end)
           VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
        (source.path, locator, kind, title, data[start:end].decode("utf-8"),
         role, number, line_start, max(line_start, line_end), start, end),
    )


def import_source(db, snapshot, source):
    data = snapshot.read_text(source.path).encode("utf-8")
    verified = False
    spans = []
    coverage = "section"
    if source.kind == "transcript":
        if hashlib.sha256(data).hexdigest() != source.sha256:
            raise ValueError(f"manifest SHA-256 mismatch: {source.path}")
        verified = True
        spans = message_spans(data, source.first, source.last)
        coverage = "message" if spans else "shard_only"
    db.execute(
        """INSERT INTO source VALUES(?,?,?,?,?,?,?,?,?,?)""",
        (source.path, source.blob, source.signature, source.canon, source.kind,
         source.authority, source.package_id, source.classification,
         int(verified), coverage),
    )
    if spans:
        for number, role, start, end in spans:
            locator = f"{source.package_id}#{number:04d}"
            _insert(db, source, data, locator, "message", f"{locator} {role}",
                    start, end, role, number)
    elif source.kind == "transcript":
        _insert(db, source, data, f"{source.package_id}:{source.first}-{source.last}",
                "transcript_shard", source.package_id, 0, len(data))
    else:
        for title, start, end in sections(data):
            _insert(db, source, data, f"byte:{start}", source.kind, title, start, end)


def connect(path: Path, readonly=False):
    if readonly:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    else:
        # Do not create a world-readable private transcript cache.
        if not path.exists():
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            os.close(fd)
        db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db


def build(snapshot: GitSnapshot, path: Path) -> dict:
    registry = Registry.parse(snapshot.read_text("control/branch_registry.yaml"))
    planned = list(sources(snapshot, git_files(snapshot), registry))
    if len({s.path for s in planned}) != len(planned):
        raise ValueError("duplicate planned source paths")
    db = connect(path)
    try:
        db.executescript(SCHEMA + STRUCTURED_SCHEMA + FACT_SCHEMA + TEMPORAL_SCHEMA + BITEMPORAL_SCHEMA + KNOWLEDGE_HISTORY_SCHEMA + BRANCH_HISTORY_SCHEMA)
        version = db.execute("SELECT value FROM metadata WHERE key='schema'").fetchone()
        if version and version[0] != SCHEMA_VERSION:
            raise ValueError("unsupported index schema; rebuild into a new database")
        db.execute("BEGIN IMMEDIATE")
        existing = dict(db.execute("SELECT path,signature FROM source"))
        keep = {s.path for s in planned}
        deleted = 0
        updated = 0
        for removed in existing.keys() - keep:
            db.execute("DELETE FROM source WHERE path=?", (removed,))
            deleted += 1
        for source in planned:
            if existing.get(source.path) == source.signature:
                continue
            db.execute("DELETE FROM source WHERE path=?", (source.path,))
            import_source(db, snapshot, source)
            updated += 1
        structured = rebuild_structured(db, snapshot, registry)
        facts = rebuild_facts(db, snapshot, registry)
        temporal = rebuild_temporal(db, snapshot, registry)
        archive = archive_revision(db, snapshot, registry)
        historical_knowledge = archive_knowledge(db, snapshot, registry)
        branches = archive_branches(db, snapshot, registry)
        db.executemany("INSERT OR REPLACE INTO metadata VALUES(?,?)", [
            ("structured_schema", "1"),
            ("facts_schema", "1"),
            ("temporal_schema", "1"),
            ("bitemporal_schema", "1"),
            ("schema", SCHEMA_VERSION), ("commit", snapshot.sha),
            ("primary", registry.primary),
            ("canons", json.dumps(sorted(registry.branches))),
            ("scope", "registered active packages, current documents, reference mirrors, shared chapters/event indexes"),
        ])
        db.commit()
        return {"commit": snapshot.sha, "sources": len(planned), "updated": updated,
                "removed": deleted, "reused": len(planned)-updated,
                "records": db.execute("SELECT count(*) FROM record").fetchone()[0],
                **structured,
                **facts,
                **temporal,
                **archive,
                **historical_knowledge,
                **branches,
                "shard_only": db.execute("SELECT count(*) FROM source WHERE coverage='shard_only'").fetchone()[0]}
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def search(path: Path, query: str, canon=None, kind=None, role=None, package=None,
           include_shared=False, limit=20, phrase=False) -> dict:
    db = connect(path, readonly=True)
    try:
        db.execute("BEGIN")
        return search_db(db, query, canon, kind, role, package, include_shared, limit, phrase)
    finally:
        db.close()


def search_db(db, query: str, canon=None, kind=None, role=None, package=None,
              include_shared=False, limit=20, phrase=False) -> dict:
    """Use the caller's read transaction for consistent revision binding."""
    # Treat user text as literal terms, not raw FTS grammar or SQL.
    terms = re.findall(r"\w+", query, re.UNICODE)
    if not terms or not 1 <= limit <= 200:
        raise ValueError("search requires words and a limit between 1 and 200")
    expression = ('"' + " ".join(terms) + '"') if phrase else " AND ".join(f'"{t}"' for t in terms)
    metadata = dict(db.execute("SELECT key,value FROM metadata"))
    canon = (canon or metadata["primary"]).upper()
    if canon not in json.loads(metadata["canons"]):
        raise ValueError(f"unknown canon: {canon}")
    filters = ["record_fts MATCH ?", "(s.canon=? OR (? AND s.canon='SHARED'))"]
    params = [expression, canon, int(include_shared)]
    for field, value in (("r.kind", kind), ("r.role", role), ("s.package_id", package)):
        if value is not None:
            filters.append(field+"=?")
            params.append(value)
    params.append(limit)
    rows = db.execute(
        """SELECT r.locator,r.kind,r.title,r.role,r.message_number,
                  r.line_start,r.line_end,r.byte_start,r.byte_end,s.path,s.canon,
                  s.authority,s.package_id,s.classification,s.hash_verified,s.coverage,
                  s.blob,snippet(record_fts,1,'[',']',' … ',36) AS excerpt,
                  bm25(record_fts,2.0,1.0) AS score
           FROM record_fts JOIN record r ON r.id=record_fts.rowid
           JOIN source s ON s.path=r.path WHERE """
        + " AND ".join(filters) + " ORDER BY score,s.path,r.byte_start LIMIT ?", params
    )
    return {"commit": metadata["commit"], "canon": canon,
            "authority": "discovery_only", "results": [dict(row) for row in rows]}



def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("--repo", type=Path, default=Path("."))
    b.add_argument("--ref", required=True)
    b.add_argument("--db", type=Path, required=True)
    q = sub.add_parser("search")
    q.add_argument("--db", type=Path, required=True)
    q.add_argument("query")
    q.add_argument("--canon")
    q.add_argument("--kind", choices=["canon","reference","chapter","event_index","message","transcript_shard"])
    q.add_argument("--role", choices=["user","assistant"])
    q.add_argument("--package")
    q.add_argument("--include-shared", action="store_true")
    q.add_argument("--phrase", action="store_true")
    q.add_argument("--limit", type=int, default=20)
    ent = sub.add_parser("entities")
    ev = sub.add_parser("events")
    for cmd in (ent,ev):
        cmd.add_argument("--db", type=Path, required=True)
        cmd.add_argument("--canon")
        cmd.add_argument("--limit",type=int,default=20)
    ent.add_argument("--name")
    ent.add_argument("--scope")
    ev.add_argument("--family",choices=["fight","experiment"])
    for flag in ("participant","entity-id","tag","event-id","kind","status"):
        ev.add_argument("--"+flag)
    rel = sub.add_parser("relationships")
    know = sub.add_parser("knowledge")
    for cmd in (rel,know):
        cmd.add_argument("--db",type=Path,required=True)
        cmd.add_argument("--canon")
        cmd.add_argument("--entity-id")
        cmd.add_argument("--limit",type=int,default=20)
    rel.add_argument("--other-id")
    know.add_argument("--fact-id")
    know.add_argument("--query")
    diff = sub.add_parser("compare-knowledge")
    diff.add_argument("--before-db",type=Path,required=True)
    diff.add_argument("--after-db",type=Path,required=True)
    diff.add_argument("--canon")
    diff.add_argument("--entity-id")
    tn=sub.add_parser("temporal-nodes")
    co=sub.add_parser("chronology")
    for cmd in (tn,co):
        cmd.add_argument("--db",type=Path,required=True)
        cmd.add_argument("--canon")
    tn.add_argument("--node-id")
    tn.add_argument("--kind",choices=["chapter","fight","experiment","milestone"])
    tn.add_argument("--limit",type=int,default=20)
    tn.add_argument("--offset",type=int,default=0)
    co.add_argument("--left",required=True)
    co.add_argument("--right",required=True)
    co.add_argument("--basis",choices=["story","chapter","transcript"],default="story")
    rev=sub.add_parser("temporal-revisions")
    ah=sub.add_parser("temporal-assertions")
    fa=sub.add_parser("fact-at")
    ca=sub.add_parser("compare-assertions")
    for cmd in (rev,ah,fa,ca):
        cmd.add_argument("--db",type=Path,required=True)
    for cmd in (ah,fa,ca):
        cmd.add_argument("--canon")
        cmd.add_argument("--subject",required=cmd is fa)
        cmd.add_argument("--predicate",required=cmd is fa)
    for cmd in (ah,fa):
        cmd.add_argument("--recorded-at")
    fa.add_argument("--event",required=True)
    ca.add_argument("--before",required=True)
    ca.add_argument("--after",required=True)
    kh=sub.add_parser("knowledge-history")
    ka=sub.add_parser("knowledge-at")
    for cmd in (kh,ka):
        cmd.add_argument("--db",type=Path,required=True)
        cmd.add_argument("--canon")
        cmd.add_argument("--recorded-at")
        cmd.add_argument("--holder",required=cmd is ka)
        cmd.add_argument("--fact",required=cmd is ka)
    ka.add_argument("--event",required=True)
    bh=sub.add_parser("branch-history")
    bm=sub.add_parser("branch-matches")
    bc=sub.add_parser("compare-branches")
    for cmd in (bh,bm,bc):
        cmd.add_argument("--db",type=Path,required=True)
        cmd.add_argument("--recorded-at")
    bm.add_argument("--canon")
    bm.add_argument("--node-id")
    bm.add_argument("--other-canon")
    bm.add_argument("--limit",type=int,default=50)
    bm.add_argument("--offset",type=int,default=0)
    for flag in ("left-canon","left-event","right-canon","right-event","subject","predicate"):
        bc.add_argument("--"+flag,required=True)
    bc.add_argument("--knowledge",action="store_true")
    a = parser.parse_args(argv)
    if a.command == "build":
        result = build(GitSnapshot.from_ref(a.repo, a.ref), a.db)
    elif a.command in ("branch-history","branch-matches","compare-branches"):
        db=connect(a.db,readonly=True)
        try:
            if a.command=="branch-history":
                result=branch_history(db,a.recorded_at)
            elif a.command=="branch-matches":
                result=branch_matches(db,a.canon,a.node_id,a.other_canon,a.recorded_at,a.limit,a.offset)
            else:
                result=compare_branches(db,a.left_canon,a.left_event,a.right_canon,a.right_event,
                                        a.subject,a.predicate,a.recorded_at,a.knowledge)
        finally:
            db.close()
    elif a.command in ("knowledge-history","knowledge-at"):
        db=connect(a.db,readonly=True)
        try:
            result=(knowledge_history(db,a.holder,a.fact,a.canon,a.recorded_at)
                    if a.command=="knowledge-history"
                    else knowledge_at(db,a.holder,a.fact,a.event,a.canon,a.recorded_at))
        finally:
            db.close()
    elif a.command in ("temporal-revisions","temporal-assertions","fact-at","compare-assertions"):
        db=connect(a.db,readonly=True)
        try:
            if a.command=="temporal-revisions":
                result=revisions(db)
            elif a.command=="temporal-assertions":
                result=assertion_history(db,a.subject,a.predicate,a.canon,a.recorded_at)
            elif a.command=="fact-at":
                result=fact_at(db,a.subject,a.predicate,a.event,a.canon,a.recorded_at)
            else:
                result=compare_assertions(db,a.before,a.after,a.canon,a.subject,a.predicate)
        finally:
            db.close()
    elif a.command in ("temporal-nodes","chronology"):
        db=connect(a.db,readonly=True)
        try:
            result=(temporal_nodes(db,a.canon,a.node_id,a.kind,a.limit,a.offset)
                    if a.command=="temporal-nodes"
                    else chronology(db,a.left,a.right,a.basis,a.canon))
        finally:
            db.close()
    elif a.command == "compare-knowledge":
        before=connect(a.before_db,readonly=True)
        try:
            after=connect(a.after_db,readonly=True)
            try:
                result=compare_knowledge(before,after,a.canon,a.entity_id)
            finally:
                after.close()
        finally:
            before.close()
    elif a.command in ("relationships","knowledge"):
        db=connect(a.db,readonly=True)
        try:
            result=(relationships(db,a.canon,a.entity_id,a.other_id,a.limit)
                    if a.command=="relationships"
                    else knowledge(db,a.canon,a.entity_id,a.fact_id,a.query,a.limit))
        finally:
            db.close()
    elif a.command in ("entities","events"):
        db = connect(a.db,readonly=True)
        try:
            result = (entities(db,a.canon,a.name,a.scope,a.limit) if a.command=="entities"
                      else events(db,a.canon,a.family,a.participant,a.entity_id,a.tag,
                                  a.event_id,a.kind,a.status,a.limit))
        finally:
            db.close()
    else:
        result = search(a.db, a.query, a.canon, a.kind, a.role, a.package,
                        a.include_shared, a.limit, a.phrase)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
