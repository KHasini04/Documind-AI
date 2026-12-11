# Dense indexing service

`index_dense_job(db, claim, owner_id=..., provider=..., store=...)` consumes
persisted chunks for the claimed document and pipeline version. Defaults use
the existing Gemini and persistent Chroma adapters; tests inject fakes.

The caller must commit the claim first, use a fresh transaction for indexing,
then commit the returned success or failure. The service never commits or
rolls back the session. Database failures propagate to the caller for rollback.
The chunk-only orchestrator remains unchanged: it already completes its job.
To use dense indexing on those chunks, the caller must create and claim a new
job for the same version. No worker or automatic scheduling is introduced here.

The service locks the owned document and matching processing job in PostgreSQL.
It checks the active owner and extraction status, then reads chunks in ordinal
pages bounded by the smaller embedding/store batch size. It checks count,
dimensions and finite numeric values before writing vectors. Every record uses
the persisted deterministic chunk ID, database owner and complete provenance.
Success and failure transitions use the existing claim-token predicates.

Provider failures record only fixed codes (`embedding_failed`,
`invalid_embedding_response`, `vector_storage_failed`). Gemini retains its
existing request retries; whole-job retries use `retry_failed_job` and the
existing attempt limit. Earlier Chroma batches survive later failures and SQL
rollbacks. Repeating the job upserts the same IDs rather than adding duplicates.

Document deletion takes the same document lock and removes owner-scoped vectors
before deleting the private file and SQL row. Cleanup failure returns 503 and
preserves the document for retry. A crash after vector cleanup but before SQL
commit can leave a live document without its derived vectors; retry indexing
or deletion. SQL and Chroma do not share an atomic transaction.

Limits: PostgreSQL row locks remain held during external calls; deletion and
stale-claim recovery may wait. Configure worker transaction/time limits with
this in mind. SQLite tests do not establish concurrent-worker safety. Direct
SQL deletions, user cascades or other writers bypassing the document deletion
route need equivalent cleanup; no general orphan sweeper is introduced. The
optional PostgreSQL test requires an isolated migrated `TEST_POSTGRES_URL`.
Future retrieval must reauthorize candidates against PostgreSQL, including
document existence and indexing status; vector metadata is not authorization.
