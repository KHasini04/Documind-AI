"""Document-scoped dense retrieval with relational authorization and provenance."""

import math
from dataclasses import dataclass
from typing import Literal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.models import Document, User
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.gemini import GeminiEmbeddingProvider
from app.modules.rag.providers import EmbeddingProvider
from app.modules.rag.retrieval_rows import load_retrieval_rows
from app.modules.rag.vector_store import VectorSearchResult, VectorSource, VectorStore


class RetrievalError(Exception):
    """Stable application error; never includes query text or provider details."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(f"Dense retrieval failed ({code}).")


@dataclass(frozen=True, slots=True)
class RetrievedChunk:
    chunk_id: str
    text: str
    distance: float
    document_id: UUID
    ordinal: int
    pipeline_version: str
    sources: tuple[VectorSource, ...]
    score_kind: Literal["cosine_distance"] = "cosine_distance"


def retrieve_dense(
    db: Session,
    query: str,
    *,
    owner_id: UUID,
    document_id: UUID,
    top_k: int = 10,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    provider: EmbeddingProvider | None = None,
    store: VectorStore | None = None,
    settings: Settings | None = None,
) -> list[RetrievedChunk]:
    """Return at most top_k authorized candidates in vector-store order.

    Use a fresh caller-owned transaction (PostgreSQL READ COMMITTED). No commit
    or rollback occurs here. Authorization is checked before external calls and
    again in the final SQL statement. The injected store must use cosine
    distance, like ChromaVectorStore: lower values mean closer vectors.
    Stale candidates are discarded without expanding or unfiltering the search.
    """
    if not isinstance(query, str) or not query.strip():
        raise RetrievalError("invalid_query")
    query = query.strip()
    try:
        if len(query.encode("utf-8")) > 8000:
            raise RetrievalError("invalid_query")
    except UnicodeEncodeError:
        raise RetrievalError("invalid_query") from None
    if type(top_k) is not int or not 1 <= top_k <= 100:
        raise RetrievalError("invalid_top_k")
    if not isinstance(owner_id, UUID) or not isinstance(document_id, UUID):
        raise RetrievalError("invalid_scope")
    if (
        not isinstance(pipeline_version, str)
        or not pipeline_version.strip()
        or len(pipeline_version) > 64
    ):
        raise RetrievalError("invalid_pipeline_version")
    config = settings or get_settings()
    scope = (
        Document.id == document_id,
        Document.user_id == owner_id,
        Document.processing_status == "completed",
        User.is_active.is_(True),
    )
    try:
        authorized = db.scalar(select(Document.id).join(User).where(*scope))
    except SQLAlchemyError:
        raise RetrievalError("database_unavailable") from None
    if authorized is None:
        return []
    try:
        provider = provider if provider is not None else GeminiEmbeddingProvider(config)
        vector = provider.embed_query(query)
    except Exception:
        raise RetrievalError("embedding_failed") from None
    try:
        if not isinstance(vector, (list, tuple)) or len(vector) != config.embedding_dimensions:
            raise ValueError
        if any(type(v) not in (float, int) or not math.isfinite(v) for v in vector):
            raise ValueError
        if not any(v != 0 for v in vector):
            raise ValueError
    except (ValueError, TypeError, OverflowError):
        raise RetrievalError("invalid_embedding_response") from None
    try:
        store = store if store is not None else ChromaVectorStore(config)
        # Revalidate even an injected/reused collection before querying it.
        store.initialize()
        candidates = store.search(
            vector,
            owner_id=owner_id,
            document_id=document_id,
            pipeline_version=pipeline_version,
            limit=top_k,
        )
    except Exception:
        raise RetrievalError("vector_search_failed") from None
    if not isinstance(candidates, list) or len(candidates) > top_k:
        raise RetrievalError("invalid_search_response")
    accepted = []
    seen = set()
    for candidate in candidates:
        if not isinstance(candidate, VectorSearchResult):
            raise RetrievalError("invalid_search_response")
        if (
            candidate.owner_id != owner_id
            or candidate.document_id != document_id
            or candidate.pipeline_version != pipeline_version
        ):
            continue
        if not isinstance(candidate.chunk_id, str):
            raise RetrievalError("invalid_search_response")
        try:
            if type(candidate.distance) not in (int, float) or not math.isfinite(
                candidate.distance
            ):
                raise ValueError
        except (ValueError, OverflowError):
            raise RetrievalError("invalid_search_response") from None
        if candidate.chunk_id not in seen:
            accepted.append(candidate)
            seen.add(candidate.chunk_id)
    if not accepted:
        return []
    # Select scalar columns, not cached ORM entities. This statement checks the
    # live owner/document and source-segment relationship before returning text.
    try:
        rows = load_retrieval_rows(
            db,
            owner_id=owner_id,
            document_id=document_id,
            pipeline_version=pipeline_version,
            chunk_ids=seen,
        )
    except SQLAlchemyError:
        raise RetrievalError("database_unavailable") from None
    by_id = {}
    for row in rows:
        entry = by_id.setdefault(row.id, (row.text, row.ordinal, []))
        entry[2].append(
            VectorSource(row.source_segment_id, row.source_kind, row.source_index, row.page_number)
        )
    results = []
    for candidate in accepted:
        entry = by_id.get(candidate.chunk_id)
        if entry is None or candidate.text != entry[0]:
            continue
        results.append(
            RetrievedChunk(
                candidate.chunk_id,
                entry[0],
                float(candidate.distance),
                document_id,
                entry[1],
                pipeline_version,
                tuple(entry[2]),
            )
        )
    return results
