"""Equal-weight reciprocal rank fusion of the existing retrieval services."""

from dataclasses import dataclass
from typing import Literal
from uuid import UUID

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.modules.rag.bm25_retrieval import BM25Config, KeywordChunk, retrieve_bm25
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.dense_retrieval import RetrievedChunk, retrieve_dense
from app.modules.rag.providers import EmbeddingProvider
from app.modules.rag.retrieval_rows import load_retrieval_rows
from app.modules.rag.vector_store import VectorSource, VectorStore


class HybridRetrievalError(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(f"Hybrid retrieval failed ({code}).")


@dataclass(frozen=True, slots=True)
class HybridChunk:
    chunk_id: str
    text: str
    rrf_score: float
    document_id: UUID
    ordinal: int
    pipeline_version: str
    sources: tuple[VectorSource, ...]
    dense_rank: int | None
    bm25_rank: int | None
    score_kind: Literal["rrf"] = "rrf"


def retrieve_hybrid(
    db: Session,
    query: str,
    *,
    owner_id: UUID,
    document_id: UUID,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    top_k: int = 10,
    dense_limit: int = 20,
    bm25_limit: int = 20,
    rrf_constant: int = 60,
    provider: EmbeddingProvider | None = None,
    store: VectorStore | None = None,
    settings: Settings | None = None,
    bm25_config: BM25Config | None = None,
) -> list[HybridChunk]:
    """Fuse one-based ranks, then hydrate/authorize again from PostgreSQL.

    Use a fresh caller-owned READ COMMITTED session with no pending writes.
    Calls run sequentially (SQLAlchemy sessions are not thread-safe). No commit
    or rollback here. Any method failure fails the request; empty lists are not
    failures. Stale entries are dropped without renumbering original ranks.
    """
    if any(type(n) is not int or not 1 <= n <= 100 for n in (top_k, dense_limit, bm25_limit)):
        raise HybridRetrievalError("invalid_limit")
    if type(rrf_constant) is not int or not 0 <= rrf_constant <= 1_000_000:
        raise HybridRetrievalError("invalid_rrf_constant")
    if not isinstance(owner_id, UUID) or not isinstance(document_id, UUID):
        raise HybridRetrievalError("invalid_scope")
    if not isinstance(query, str) or not query.strip():
        raise HybridRetrievalError("invalid_query")
    query = query.strip()
    try:
        if len(query.encode("utf-8")) > 8000:
            raise HybridRetrievalError("invalid_query")
    except UnicodeEncodeError:
        raise HybridRetrievalError("invalid_query") from None
    if (
        not isinstance(pipeline_version, str)
        or not pipeline_version.strip()
        or len(pipeline_version) > 64
    ):
        raise HybridRetrievalError("invalid_pipeline_version")
    scope = dict(owner_id=owner_id, document_id=document_id, pipeline_version=pipeline_version)
    try:
        dense = retrieve_dense(
            db, query, **scope, top_k=dense_limit, provider=provider, store=store, settings=settings
        )
    except Exception:
        raise HybridRetrievalError("dense_retrieval_failed") from None
    try:
        lexical = retrieve_bm25(db, query, **scope, top_k=bm25_limit, config=bm25_config)
    except Exception:
        raise HybridRetrievalError("bm25_retrieval_failed") from None
    rankings = []
    for items, limit, expected_type in [
        (dense, dense_limit, RetrievedChunk),
        (lexical, bm25_limit, KeywordChunk),
    ]:
        if not isinstance(items, list) or len(items) > limit:
            raise HybridRetrievalError("invalid_retrieval_response")
        ranked = {}
        for rank, item in enumerate(items, 1):
            if not isinstance(item, expected_type) or not isinstance(item.chunk_id, str):
                raise HybridRetrievalError("invalid_retrieval_response")
            if item.document_id != document_id or item.pipeline_version != pipeline_version:
                continue
            ranked.setdefault(item.chunk_id, (rank, item))
        rankings.append(ranked)
    ids = rankings[0].keys() | rankings[1].keys()
    if not ids:
        return []
    try:
        rows = load_retrieval_rows(db, **scope, chunk_ids=ids)
    except SQLAlchemyError:
        raise HybridRetrievalError("database_unavailable") from None
    current = {}
    for row in rows:
        entry = current.setdefault(row.id, (row.text, row.ordinal, []))
        entry[2].append(
            VectorSource(row.source_segment_id, row.source_kind, row.source_index, row.page_number)
        )
    results = []
    for chunk_id, (text, ordinal, sources) in current.items():
        ranks = []
        for ranking in rankings:
            candidate = ranking.get(chunk_id)
            ranks.append(
                candidate[0] if candidate is not None and candidate[1].text == text else None
            )
        if all(rank is None for rank in ranks):
            continue
        score = sum(1.0 / (rrf_constant + rank) for rank in ranks if rank is not None)
        results.append(
            HybridChunk(
                chunk_id,
                text,
                score,
                document_id,
                ordinal,
                pipeline_version,
                tuple(sources),
                ranks[0],
                ranks[1],
            )
        )
    return sorted(results, key=lambda item: (-item.rrf_score, item.ordinal, item.chunk_id))[:top_k]
