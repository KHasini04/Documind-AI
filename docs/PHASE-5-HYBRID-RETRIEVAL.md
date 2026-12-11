# Hybrid retrieval with RRF

`retrieve_hybrid` invokes existing dense and BM25 retrieval sequentially with
identical owner/document/pipeline filters. The caller supplies an authenticated
owner UUID. Defaults: final top_k=10, dense_limit=20, bm25_limit=20. Each limit
is an integer in 1..100. The RRF constant is an integer in 0..1,000,000,
default 60. A single SQLAlchemy session is never used concurrently.

For each chunk, sum `1 / (rrf_constant + rank)` over methods that returned it.
Ranks start at 1. There are no weights and neither cosine distance nor BM25
score enters the formula. One contribution per method per stable chunk ID is
allowed; duplicate entries keep their first original list position. Later
positions are not renumbered. Absent or invalidated contributions have rank None.
Sort by descending RRF score, ascending SQL chunk ordinal, then chunk ID.

HybridChunk includes rrf_score, score_kind="rrf", original dense_rank and
bm25_rank, plus SQL-backed text, document ID, ordinal, pipeline version and
source references. Missing page numbers remain None. The score is not a
probability and is not comparable to a cosine distance or a BM25 score.

The common retrieval_rows helper extracts the existing ownership/provenance
query; dense and BM25 scoring remain unchanged. Hybrid uses it again after both
searches to reauthorize the bounded union of IDs. The query checks active owner,
completed document, pipeline, chunks and same-document provenance segments.
It selects fresh scalar columns instead of trusting ORM cache or provider text.
Deleted/missing records disappear; candidates with stale text lose their rank
contribution. Results may therefore be shorter than top_k. No backfill occurs.

Use a fresh caller-owned PostgreSQL READ COMMITTED session without pending writes.
The service neither commits nor rolls back. Authorization reflects the final
SQL statement snapshot, not an eternal guarantee after returning. Method results
can represent different snapshots, and this final check reconciles existence,
ownership, text and provenance. BM25 still scans the document per request.

Empty lists are valid, including one method returning nothing. Any provider or
database failure raises a fixed HybridRetrievalError code, without returning
partial results or exposing the underlying exception. No automatic fallback,
reranking, new index, API endpoint or model call outside dense retrieval is added.

Tests cover fake ranked lists, real retrieval services with fake providers,
SQLite authorization, and optional PostgreSQL concurrent deletion. Synthetic
rank checks do not establish real multilingual hybrid relevance quality.
