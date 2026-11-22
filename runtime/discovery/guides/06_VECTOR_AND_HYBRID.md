# Vector discovery and hybrid ranking

[Discovery index](../../DISCOVERY.md)

## Vector discovery (Phase 8a)

Optional provider-neutral exact cosine ranking. No embedding service is
configured or contacted by default. vector_discovery initializes a chunk
mapping in the existing private SQLite index at one explicit full SHA.
Every indexed record is split into 1800 Unicode-character windows with
200-character overlap; inputs are title, two newlines, and exact window.
The SHA-256 of this exact input keys normalized float32 cache entries
within an explicitly labelled model/configuration space. Model labels
must distinguish provider, version, dimensions and any preprocessing/
query-vs-document instructions. Equal dimensions do not imply compatibility.
No claims of ANN indexing, semantic quality or embedding-provider support.

    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> initialize
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> prepare --model <model-config> --dimension 768 --canon ASCENDANT --out /private/embedding-packet.json
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> import --packet /private/embedding-packet.json --response /private/embedding-response.json

Use an explicitly selected local or trusted host embedder. The Python
embed_batch(packet, embedder) helper passes only the document strings
to the injected callable (list of strings -> equally sized list of vectors).
Offline response schema: schema=pathweave-vector/v1, packet_digest, model,
dimension, responses=[{input_hash,vector}]. These bind a complete batch;
no silently dropped entries. Source text, locator, blob, scope and index
SHA are verified on import. Invalid dimensions, zero/nonfinite vectors,
different completions or stale inputs fail atomically. Prepare again to
retrieve missing hashes; already imported identical inputs are reused.
A fresh mapping is mandatory after an index rebuild at another commit;
unchanged exact inputs reuse cache, changed inputs need embeddings.
Old cached embeddings remain private derived data and should be removed
by deleting/rebuilding the private database when no longer needed.

    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> status --model <model-config> --canon ASCENDANT
    PYTHONPATH=runtime python -m pathweave_runtime.vector_discovery --db .git/pathweave-discovery.sqlite --ref <full-sha> search --model <model-config> --canon ASCENDANT --query-vector /private/query-vector.json

Query-vector file: {"model":"<model-config>","vector":[...]} from the
same configured embedding space using its appropriate query instructions.
Require complete selected-scope chunk coverage by default; opt in to
--allow-partial explicitly. Scope is applied before ranking, shared
sources only with --include-shared; optional kind/role/package filters.
Exact cosine scan has bounded scalar work and returns the best matching
chunk per record with original text, byte/line offsets, source blob and
authority labels. Similarity is retrieval ranking, not factual support,
knowledge, verified relevance or calibrated confidence. No vector data
or generated embedding packets should be committed or exposed publicly.
CI uses synthetic deterministic vectors only to verify plumbing, source
binding, revision reuse and scope. Codex/API integration and hybrid
ranking come next; actual model evaluation remains separate.

Browser CI runner is pinned to ubuntu-24.04 for the existing Playwright
version, because ubuntu-latest advanced to an unsupported 26.04 image.


## Hybrid retrieval and Codex integration (Phase 8b)

hybrid_discovery combines bounded BM25 and exact vector result lists
using weighted reciprocal rank fusion: sum(weight/(60+rank)) over
channels in which a record appears (ranks begin at 1). Default weights
are equal. Lexical weight 0.1–0.9; semantic weight is its complement.
Retrieve max(limit,3*limit), capped at 100, candidates per channel,
deduplicate by exact path/locator, require matching source blob and canon,
and break score ties by path and source offset. Preserve both original
scores, ranks and excerpts alongside the fused result. Scores are
ranking signals, not confidence, provenance authority or factual support.
No exact phrase mode in hybrid search; use lexical search for it.

Optional GET /v1/ranked-search accepts q, canon, mode=hybrid|semantic,
kind, role, package, include_shared, limit, allow_partial and
lexical_weight. The provider and model are selected only by trusted
host configuration. No request may select a command, network URL,
model or send an arbitrary vector. Standalone API launch defaults to no
provider; health reports semantic availability and the Codex disables
the ranked view until a configured compatible vector cache exists.
For an explicitly configured local Python host, use:

    from pathweave_runtime.discovery_api import make_server
    from pathweave_runtime.hybrid_discovery import QueryProvider

    # embed_query is the owner's trusted, bounded callable returning a
    # vector in exactly the same embedding space as the imported cache.
    provider = QueryProvider(model_label, embed_query)
    with make_server(db_path, indexed_sha, token, query_provider=provider) as server:
        server.serve_forever()

The host is responsible for provider privacy, query/document instructions,
and execution timeouts; the runtime includes no provider/network adapter.
Scope and vector coverage are checked before invoking the callable.
Partial coverage is rejected unless explicitly opted into; an empty
embedded scope is rejected. No automatic lexical fallback disguises
a failed semantic query. The original /v1/search remains independent.
The browser displays configured model, ranking mode, coverage and
channel ranks, and uses the existing source inspector. All query results
remain discovery-only. CI uses only synthetic vectors and an injected
fixture query callable; not a semantic quality evaluation or declaration
of a production embedding provider.
