# Dense retrieval

Call `retrieve_dense(db, query, owner_id=authenticated_owner_id,
document_id=document_id, top_k=10)`. The caller must supply an authenticated
identity; this internal service is not an authentication endpoint. The optional
pipeline version defaults to the existing chunking version. Query input is
limited to 8,000 UTF-8 bytes; top-K must be an integer from 1 to 100.

The service authorizes the completed document and active owner in SQL before
embedding. It uses the existing Gemini query embedding method, validates the
configured dimensions and finite, nonzero numeric vector, initializes the
existing Chroma adapter (validating model, dimensions, schema and cosine metric),
and always passes owner, document and pipeline filters to search.

Chroma supplies candidate IDs, ordering and distances. A final SQL statement
joins chunks, documents, users, provenance and source segments. This rechecks
authorization and existence without relying on cached ORM entities. Returned
text, chunk ordinal and provenance come from SQL. Incorrect scope/version,
missing chunks, duplicate IDs and stale candidate text are discarded. Vector
provenance never overrides relational provenance. Missing page numbers remain
None. Result order follows Chroma; no reranking is performed.

`distance` is explicitly labelled `cosine_distance`: lower values mean closer
vectors (approximately zero for identical directions). It is not a confidence
percentage. Injected vector stores must use these same metric semantics.

Use a fresh caller-owned PostgreSQL READ COMMITTED transaction. The service
does not commit or roll back. A document deleted during the external search
is excluded by the final SQL query. Authorization reflects that final statement's
snapshot; this does not promise delivery-time authorization after it returns.
Use a dedicated read session without pending writes.

Stable RetrievalError codes suppress provider and SQL exception details. There
is no unfiltered fallback. Missing, inactive, unauthorized or unready documents
return an empty result before any provider calls.

Limits: stale candidates can leave fewer than top-K results; no automatic
backfill or vector deletion occurs. A partial dense-indexing attempt may yield
valid persisted candidates; this service does not assert complete document
indexing. No relevance threshold is applied. Fake providers test the service
contract, not real multilingual semantic quality. Tests use SQLite and temporary
Chroma storage, with an optional PostgreSQL concurrent-deletion test controlled
by TEST_POSTGRES_URL. No endpoints, answer generation or hybrid search are added.
