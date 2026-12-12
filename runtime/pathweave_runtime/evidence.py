"""Resolve router metadata to immutable, hash-verified transcript evidence."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import PurePosixPath
import re

from .canon import CanonAccess
from .retrieval import RetrievalResult, RetrievalRouter


_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "is", "it", "of", "on", "or", "the", "to", "was", "with", "who", "what",
}
_PACKAGE_ID = re.compile(r"TX-[A-Z]+-[0-9]{8}-[0-9]{3}")


def _tokens(value: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9]+", value.casefold())
        if len(token) > 1 and token not in _STOPWORDS
    }


def _score(query: str, text: str) -> int:
    q = _tokens(query)
    if not q:
        return 0
    haystack = text.casefold()
    matched = sum(1 for token in q if re.search(rf"(?<![a-z0-9]){re.escape(token)}(?![a-z0-9])", haystack))
    phrase_bonus = 8 if query.casefold() in haystack else 0
    return matched + phrase_bonus


def _minimum_score(query: str) -> int:
    count = len(_tokens(query))
    if count <= 1:
        return 1
    return min(3, count)


def _scalar(text: str, key: str) -> str | None:
    match = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


@dataclass(frozen=True)
class PackagePart:
    sequence: str
    file: str
    messages_start: str | None
    messages_end: str | None
    sha256: str | None
    git_blob: str | None


@dataclass(frozen=True)
class EvidenceWindow:
    package_id: str
    manifest_path: str
    shard_path: str
    messages_start: str | None
    messages_end: str | None
    shard_sha256: str | None
    hash_verified: bool
    score: int
    excerpt: str

    def as_dict(self) -> dict[str, object]:
        return {
            "package_id": self.package_id,
            "manifest_path": self.manifest_path,
            "shard_path": self.shard_path,
            "messages_start": self.messages_start,
            "messages_end": self.messages_end,
            "shard_sha256": self.shard_sha256,
            "hash_verified": self.hash_verified,
            "score": self.score,
            "excerpt": self.excerpt,
        }


@dataclass(frozen=True)
class EvidencePacket:
    query: str
    grounding_sha: str
    routes: RetrievalResult
    windows: tuple[EvidenceWindow, ...]
    exact_source_verified: bool
    unresolved_reason: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "query": self.query,
            "grounding_sha": self.grounding_sha,
            "routes": self.routes.as_dict(),
            "windows": [window.as_dict() for window in self.windows],
            "exact_source_verified": self.exact_source_verified,
            "unresolved_reason": self.unresolved_reason,
            "authority": "exact_transcript_evidence",
        }


def _package_registry(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    current_id: str | None = None
    for line in text.splitlines():
        id_match = re.match(r"^\s+id:\s*(TX-[A-Z]+-[0-9]{8}-[0-9]{3})\s*$", line)
        if id_match:
            current_id = id_match.group(1)
            continue
        manifest_match = re.match(r"^\s+manifest:\s*(\S+)\s*$", line)
        if manifest_match and current_id:
            result[current_id] = manifest_match.group(1)
            current_id = None
    return result


def _manifest_parts(text: str) -> tuple[PackagePart, ...]:
    starts = list(re.finditer(r"^  - sequence:\s*(\S+)\s*$", text, re.MULTILINE))
    parts: list[PackagePart] = []
    for index, start in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
        block = text[start.start():end]
        def field(name: str) -> str | None:
            match = re.search(rf"^    {re.escape(name)}:\s*(.+?)\s*$", block, re.MULTILINE)
            return match.group(1).strip() if match else None
        file = field("file")
        if not file:
            continue
        parts.append(
            PackagePart(
                sequence=start.group(1),
                file=file,
                messages_start=field("messages_start"),
                messages_end=field("messages_end"),
                sha256=field("sha256"),
                git_blob=field("git_blob"),
            )
        )
    return tuple(parts)


def _best_excerpt(text: str, query: str, *, radius: int = 45) -> str:
    lines = text.splitlines()
    terms = _tokens(query)
    if not lines or not terms:
        return text[:8000]
    best_index = 0
    best_score = -1
    for index, line in enumerate(lines):
        folded = line.casefold()
        score = sum(1 for token in terms if token in folded)
        if score > best_score:
            best_score = score
            best_index = index
    start = max(0, best_index - radius)
    end = min(len(lines), best_index + radius + 1)
    return "\n".join(lines[start:end])


class ExactEvidenceResolver:
    """Follow callback routing to the smallest immutable matching transcript shard."""

    def __init__(self, canon: CanonAccess, router: RetrievalRouter | None = None):
        self.canon = canon
        self.router = router or RetrievalRouter(canon)
        try:
            packages = canon.read("transcripts/packages.yaml")
        except FileNotFoundError:
            packages = ""
        self.packages = _package_registry(packages)

    def _callback_package_ids(self, result: RetrievalResult) -> tuple[str, ...]:
        ids: list[str] = []
        for chunk in result.callback_chunks:
            if not chunk.relative_path:
                continue
            callback_path = (
                "reference/transcript_callback_index/" + chunk.relative_path
            )
            try:
                text = self.canon.read(callback_path)
            except FileNotFoundError:
                continue
            for package_id in _PACKAGE_ID.findall(text):
                if package_id not in ids:
                    ids.append(package_id)
        for route in result.provenance_routes:
            for package_id in _PACKAGE_ID.findall(route.exact_source_route):
                if package_id not in ids:
                    ids.append(package_id)
        return tuple(ids)

    def _package_windows(self, package_id: str, query: str) -> tuple[EvidenceWindow, ...]:
        manifest_rel = self.packages.get(package_id)
        if not manifest_rel:
            return ()
        try:
            manifest = self.canon.read(manifest_rel)
        except FileNotFoundError:
            return ()
        if _scalar(manifest, "status") != "immutable":
            return ()
        if _scalar(manifest, "transcript_id") != package_id:
            return ()
        base = str(PurePosixPath(manifest_rel).parent)
        windows: list[EvidenceWindow] = []
        for part in _manifest_parts(manifest):
            shard_rel = f"{base}/{part.file}"
            try:
                shard = self.canon.read(shard_rel)
            except FileNotFoundError:
                continue
            score = _score(query, shard)
            if score < _minimum_score(query):
                continue
            actual_hash = hashlib.sha256(shard.encode("utf-8")).hexdigest()
            hash_verified = bool(part.sha256) and actual_hash == part.sha256
            windows.append(
                EvidenceWindow(
                    package_id=package_id,
                    manifest_path=f"{self.canon.canon_path}/{manifest_rel}",
                    shard_path=f"{self.canon.canon_path}/{shard_rel}",
                    messages_start=part.messages_start,
                    messages_end=part.messages_end,
                    shard_sha256=part.sha256,
                    hash_verified=hash_verified,
                    score=score,
                    excerpt=_best_excerpt(shard, query),
                )
            )
        windows.sort(key=lambda window: (window.hash_verified, window.score), reverse=True)
        return tuple(windows)

    def resolve(self, query: str, *, limit: int = 3) -> EvidencePacket:
        routes = self.router.route(query)
        package_ids = self._callback_package_ids(routes)
        windows: list[EvidenceWindow] = []
        for package_id in package_ids:
            windows.extend(self._package_windows(package_id, query))
        windows.sort(key=lambda window: (window.hash_verified, window.score), reverse=True)
        selected = tuple(windows[:limit])
        verified = bool(selected) and any(window.hash_verified for window in selected)
        if routes.exact_source_required:
            verified = verified and any(window.hash_verified for window in selected)
        reason = None
        if not package_ids:
            reason = "No sealed transcript package could be resolved from the routed callback."
        elif not selected:
            reason = "No transcript shard matched the callback query strongly enough."
        elif not verified:
            reason = "Matching transcript material was found but its manifest hash did not verify."
        return EvidencePacket(
            query=query,
            grounding_sha=self.canon.snapshot.sha,
            routes=routes,
            windows=selected,
            exact_source_verified=verified,
            unresolved_reason=reason,
        )
