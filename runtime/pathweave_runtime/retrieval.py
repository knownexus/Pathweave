"""Route continuity-sensitive callbacks without promoting indexes to canon truth."""
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable

from .canon import CanonAccess


_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "is", "it", "of", "on", "or", "the", "to", "was", "what", "when", "where",
    "who", "with",
}
_EXACT_SOURCE_TERMS = {
    "private", "restricted", "consent", "boundary", "mechanics", "mechanic",
    "promise", "relationship", "secret", "quote", "quoted", "exact", "exactly",
    "equipment", "retcon", "disputed", "disclosure",
}


def _clean(cell: str) -> str:
    return re.sub(r"\s+", " ", cell.replace("**", "").replace("`", "").strip())


def _tokens(value: str) -> tuple[str, ...]:
    return tuple(
        token
        for token in re.findall(r"[a-z0-9]+", value.casefold())
        if len(token) > 1 and token not in _STOPWORDS
    )


def _score(query: str, text: str) -> int:
    q = _clean(query).casefold()
    haystack = _clean(text).casefold()
    if not q:
        return 0
    score = 8 if q in haystack else 0
    q_tokens = set(_tokens(q))
    if not q_tokens:
        return score
    h_tokens = set(_tokens(haystack))
    score += sum(1 for token in q_tokens if token in h_tokens)
    return score


def _minimum_score(query: str) -> int:
    count = len(set(_tokens(query)))
    if count <= 1:
        return 1
    return min(3, count)


def _table_rows(text: str, headers: tuple[str, ...]) -> tuple[tuple[str, ...], ...]:
    lines = text.splitlines()
    wanted = tuple(header.casefold() for header in headers)
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        cells = tuple(_clean(cell) for cell in line.strip().strip("|").split("|"))
        if tuple(cell.casefold() for cell in cells) != wanted:
            continue
        rows: list[tuple[str, ...]] = []
        for candidate in lines[index + 2 :]:
            stripped = candidate.strip()
            if not stripped:
                # Some long Pathweave tables contain visual blank separators.
                continue
            if stripped.startswith("#"):
                break
            if not stripped.startswith("|"):
                break
            values = tuple(_clean(cell) for cell in stripped.strip("|").split("|"))
            if len(values) == len(headers):
                rows.append(values)
        return tuple(rows)
    return ()


def _callback_refs(value: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(re.findall(r"\[([0-9]+[a-z]?)\]", value, re.IGNORECASE)))


def _manifest_link(value: str) -> tuple[str | None, str | None]:
    match = re.search(r"\[([0-9]+[a-z]?)\]\(([^)]+)\)", value, re.IGNORECASE)
    if not match:
        refs = _callback_refs(value)
        return (refs[0], None) if refs else (None, None)
    return match.group(1), match.group(2)


def _requires_exact_source(query: str, *texts: str) -> bool:
    haystack = " ".join((query, *texts)).casefold()
    return any(term in haystack for term in _EXACT_SOURCE_TERMS)


@dataclass(frozen=True)
class ProvenanceRoute:
    topic: str
    present_authority: str
    callback_refs: tuple[str, ...]
    exact_source_route: str
    caution: str
    source_path: str
    grounding_sha: str
    exact_source_required: bool

    def as_dict(self) -> dict[str, object]:
        return {
            "topic": self.topic,
            "present_authority": self.present_authority,
            "callback_refs": list(self.callback_refs),
            "exact_source_route": self.exact_source_route,
            "caution": self.caution,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "exact_source_required": self.exact_source_required,
            "authority": "router_only",
        }


@dataclass(frozen=True)
class CallbackChunk:
    chunk_id: str
    relative_path: str | None
    source_coverage: str
    focus: str
    status: str
    source_path: str
    grounding_sha: str

    def as_dict(self) -> dict[str, object]:
        return {
            "chunk_id": self.chunk_id,
            "relative_path": self.relative_path,
            "source_coverage": self.source_coverage,
            "focus": self.focus,
            "status": self.status,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "authority": "router_only",
        }


@dataclass(frozen=True)
class KnowledgeGuard:
    callback: str
    callback_refs: tuple[str, ...]
    guard: str
    source_path: str
    grounding_sha: str

    def as_dict(self) -> dict[str, object]:
        return {
            "callback": self.callback,
            "callback_refs": list(self.callback_refs),
            "guard": self.guard,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "authority": "guard_only",
        }


@dataclass(frozen=True)
class RetrievalResult:
    query: str
    provenance_routes: tuple[ProvenanceRoute, ...]
    callback_chunks: tuple[CallbackChunk, ...]
    knowledge_guards: tuple[KnowledgeGuard, ...]

    @property
    def exact_source_required(self) -> bool:
        return any(route.exact_source_required for route in self.provenance_routes)

    def as_dict(self) -> dict[str, object]:
        return {
            "query": self.query,
            "provenance_routes": [route.as_dict() for route in self.provenance_routes],
            "callback_chunks": [chunk.as_dict() for chunk in self.callback_chunks],
            "knowledge_guards": [guard.as_dict() for guard in self.knowledge_guards],
            "exact_source_required": self.exact_source_required,
            "rule": "retrieval metadata locates evidence; it does not grant character knowledge or override current authority",
        }


class RetrievalRouter:
    """Search Pathweave's existing routing indexes at one pinned SHA."""

    REVERSE = "reference/00_REVERSE_PROVENANCE_MAP.md"
    CALLBACKS = "reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md"
    GUARDS = "reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md"

    def __init__(self, canon: CanonAccess):
        self.canon = canon
        self._reverse = self._read(self.REVERSE)
        self._callbacks = self._read(self.CALLBACKS)
        self._guards = self._read(self.GUARDS)

    def _read(self, relative_path: str) -> str:
        try:
            return self.canon.read(relative_path)
        except FileNotFoundError:
            return ""

    def provenance_routes(self) -> tuple[ProvenanceRoute, ...]:
        rows = _table_rows(
            self._reverse,
            (
                "Topic / retrieval key",
                "Present authority to check first",
                "Callback",
                "Exact source route",
                "Knowledge / caution",
            ),
        )
        path = f"{self.canon.canon_path}/{self.REVERSE}"
        return tuple(
            ProvenanceRoute(
                topic=topic,
                present_authority=authority,
                callback_refs=_callback_refs(callback),
                exact_source_route=source,
                caution=caution,
                source_path=path,
                grounding_sha=self.canon.snapshot.sha,
                exact_source_required=_requires_exact_source(topic, caution),
            )
            for topic, authority, callback, source, caution in rows
        )

    def callback_chunks(self) -> tuple[CallbackChunk, ...]:
        rows = _table_rows(
            self._callbacks, ("Chunk", "Source coverage", "Focus", "Status")
        )
        path = f"{self.canon.canon_path}/{self.CALLBACKS}"
        chunks: list[CallbackChunk] = []
        for chunk, coverage, focus, status in rows:
            chunk_id, relative_path = _manifest_link(chunk)
            if chunk_id is None:
                continue
            chunks.append(
                CallbackChunk(
                    chunk_id=chunk_id,
                    relative_path=relative_path,
                    source_coverage=coverage,
                    focus=focus,
                    status=status,
                    source_path=path,
                    grounding_sha=self.canon.snapshot.sha,
                )
            )
        return tuple(chunks)

    def knowledge_guards(self) -> tuple[KnowledgeGuard, ...]:
        rows = _table_rows(self._guards, ("Callback", "Guard"))
        path = f"{self.canon.canon_path}/{self.GUARDS}"
        return tuple(
            KnowledgeGuard(
                callback=callback,
                callback_refs=_callback_refs(callback),
                guard=guard,
                source_path=path,
                grounding_sha=self.canon.snapshot.sha,
            )
            for callback, guard in rows
        )

    @staticmethod
    def _rank(query: str, items: Iterable[object], text) -> list[object]:
        minimum = _minimum_score(query)
        ranked = [(_score(query, text(item)), item) for item in items]
        ranked = [pair for pair in ranked if pair[0] >= minimum]
        ranked.sort(key=lambda pair: pair[0], reverse=True)
        return [item for _, item in ranked]

    def route(self, query: str, *, limit: int = 5) -> RetrievalResult:
        all_routes = self.provenance_routes()
        all_chunks = self.callback_chunks()
        all_guards = self.knowledge_guards()
        routes = self._rank(
            query,
            all_routes,
            lambda route: " ".join(
                (route.topic, route.present_authority, route.caution)
            ),
        )[:limit]
        route_refs = {ref for route in routes for ref in route.callback_refs}

        chunks = list(
            self._rank(
                query,
                all_chunks,
                lambda chunk: " ".join(
                    (chunk.chunk_id, chunk.source_coverage, chunk.focus)
                ),
            )[:limit]
        )
        seen_chunk_ids = {chunk.chunk_id.casefold() for chunk in chunks}
        by_id = {chunk.chunk_id.casefold(): chunk for chunk in all_chunks}
        for ref in route_refs:
            chunk = by_id.get(ref.casefold())
            if chunk is not None and chunk.chunk_id.casefold() not in seen_chunk_ids:
                chunks.append(chunk)
                seen_chunk_ids.add(chunk.chunk_id.casefold())

        guards = list(
            self._rank(
                query,
                all_guards,
                lambda guard: f"{guard.callback} {guard.guard}",
            )[:limit]
        )
        seen_guards = {(guard.callback, guard.guard) for guard in guards}
        for guard in all_guards:
            if route_refs.intersection(guard.callback_refs):
                key = (guard.callback, guard.guard)
                if key not in seen_guards:
                    guards.append(guard)
                    seen_guards.add(key)

        adjusted_routes = tuple(
            ProvenanceRoute(
                topic=route.topic,
                present_authority=route.present_authority,
                callback_refs=route.callback_refs,
                exact_source_route=route.exact_source_route,
                caution=route.caution,
                source_path=route.source_path,
                grounding_sha=route.grounding_sha,
                exact_source_required=(
                    route.exact_source_required
                    or _requires_exact_source(query, route.caution)
                ),
            )
            for route in routes
        )
        return RetrievalResult(
            query=query,
            provenance_routes=adjusted_routes,
            callback_chunks=tuple(chunks),
            knowledge_guards=tuple(guards),
        )
