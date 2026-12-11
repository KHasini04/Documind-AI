"""Document chat endpoint providing grounded question answering with citations."""

import logging
from typing import Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import get_current_user
from app.core.config import Settings, get_settings
from app.db.session import get_db
from app.models import Document, DocumentChunk, User
from app.modules.rag.bm25_retrieval import retrieve_bm25
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.dense_indexing import ensure_document_dense_vectors
from app.modules.rag.dense_retrieval import retrieve_dense
from app.modules.rag.generation import (
    GeminiGenerationProvider,
    GenerationError,
    GenerationProvider,
    MockGenerationProvider,
    build_grounded_prompt,
    parse_and_validate_citations,
)
from app.modules.rag.hybrid_retrieval import retrieve_hybrid
from app.modules.rag.providers import EmbeddingProvider
from app.modules.rag.vector_store import VectorStore
from app.schemas.chat import ChatCitationSchema, ChatRequest, ChatResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/documents/{document_id}/chat")

# Global provider/store dependency injection points for tests
_override_generation_provider: GenerationProvider | None = None
_override_embedding_provider: EmbeddingProvider | None = None
_override_vector_store: VectorStore | None = None


def set_generation_provider_override(provider: GenerationProvider | None) -> None:
    global _override_generation_provider
    _override_generation_provider = provider


def set_embedding_provider_override(provider: EmbeddingProvider | None) -> None:
    global _override_embedding_provider
    _override_embedding_provider = provider


def set_vector_store_override(store: VectorStore | None) -> None:
    global _override_vector_store
    _override_vector_store = store


def get_generation_provider(settings: Settings = Depends(get_settings)) -> GenerationProvider:
    if _override_generation_provider is not None:
        return _override_generation_provider
    if getattr(settings, "generation_provider", "").lower() == "mock":
        return MockGenerationProvider()
    return GeminiGenerationProvider(settings)


@router.post("", response_model=ChatResponse, status_code=status.HTTP_200_OK)
def document_chat(
    document_id: UUID,
    payload: ChatRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
    generator: GenerationProvider = Depends(get_generation_provider),
) -> ChatResponse:
    question = payload.question.strip()
    if not question:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Question cannot be empty or blank.",
        )

    # 1. Authorize document ownership
    document = db.scalar(
        select(Document).where(Document.id == document_id, Document.user_id == user.id)
    )
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    # 2. Verify document readiness for retrieval
    if document.processing_status != "completed":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Document is not ready for retrieval (status: {document.processing_status}).",
        )

    # Check that chunks exist in PostgreSQL (and create relational chunks on-demand if pending)
    chunk_count = db.scalar(
        select(DocumentChunk.id)
        .where(
            DocumentChunk.document_id == document.id,
            DocumentChunk.pipeline_version == DEFAULT_PIPELINE_VERSION,
        )
        .limit(1)
    )
    if chunk_count is None:
        from app.modules.rag.orchestration import ensure_document_chunks

        ensured_chunks = ensure_document_chunks(
            db,
            document_id=document.id,
            owner_id=user.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        if not ensured_chunks:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Document has not been indexed for retrieval yet.",
            )

    # 3. Execute retrieval
    requested_method = (payload.retrieval_method or "hybrid").lower().strip()
    is_mock = getattr(settings, "generation_provider", "").lower() == "mock"
    retrieved_chunks = []
    actual_method_used = requested_method

    scope = dict(
        owner_id=user.id,
        document_id=document.id,
        pipeline_version=DEFAULT_PIPELINE_VERSION,
        top_k=5,
    )

    # Detect high-level document summarization / overview intent BEFORE keyword retrieval
    summary_markers = (
        "summarize",
        "summary",
        "overview",
        "key points",
        "main points",
        "what is this document about",
        "about this document",
    )
    is_summary_query = any(marker in question.lower() for marker in summary_markers)

    if is_summary_query:
        from app.modules.rag.retrieval_rows import load_retrieval_rows
        from app.modules.rag.summarization import summarize_document

        try:
            rows = load_retrieval_rows(
                db,
                owner_id=user.id,
                document_id=document.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            chunk_dict: dict[str, dict[str, Any]] = {}
            for row in rows:
                if row.id not in chunk_dict:
                    chunk_dict[row.id] = {
                        "id": row.id,
                        "chunk_id": row.id,
                        "text": row.text,
                        "ordinal": row.ordinal,
                        "page_number": row.page_number,
                        "source_kind": row.source_kind,
                        "source_index": row.source_index,
                    }
            all_doc_chunks = sorted(chunk_dict.values(), key=lambda it: it["ordinal"])

            summary_res = summarize_document(
                all_doc_chunks,
                document_id=document.id,
                generator=generator,
                settings=settings,
            )

            is_mock_generator = is_mock or isinstance(generator, MockGenerationProvider)
            model_name = "mock" if is_mock_generator else getattr(settings, "generation_model", "gemini-3.5-flash-lite")

            schema_citations = [
                ChatCitationSchema(
                    citation_id=c.citation_id,
                    document_id=c.document_id,
                    chunk_id=c.chunk_id,
                    page_number=c.page_number,
                    source_kind=c.source_kind,
                    source_index=c.source_index,
                    quote=c.quote,
                )
                for c in summary_res.citations
            ]

            return ChatResponse(
                document_id=document.id,
                question=question,
                answer=summary_res.answer,
                citations=schema_citations,
                retrieval_method_used=summary_res.method_used,
                insufficient_evidence=summary_res.insufficient_evidence,
                model_name=model_name,
            )
        except Exception as e:
            logger.warning("Dedicated summarization pipeline failed: %s, falling back to retrieval", type(e))

    # Standard retrieval (BM25, Dense, or Hybrid) for targeted questions
    if not retrieved_chunks:
        if is_mock or requested_method == "bm25":
            try:
                retrieved_chunks = retrieve_bm25(db, question, **scope)
                actual_method_used = "bm25"
            except Exception as e:
                logger.warning("BM25 retrieval failed: %s", type(e))
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="Retrieval service is currently unavailable.",
                ) from None
        else:
            # Ensure missing dense vectors exist in ChromaDB before semantic/hybrid retrieval.
            # Existing vectors are skipped via get_existing_chunk_ids so embeddings are not regenerated.
            if (
                not isinstance(generator, MockGenerationProvider)
                or _override_embedding_provider is not None
                or _override_vector_store is not None
            ):
                try:
                    ensure_document_dense_vectors(
                        db,
                        document_id=document.id,
                        owner_id=user.id,
                        pipeline_version=DEFAULT_PIPELINE_VERSION,
                        provider=_override_embedding_provider,
                        store=_override_vector_store,
                        settings=settings,
                    )
                except Exception as e:
                    logger.warning(
                        "On-demand dense indexing failed (%s), continuing retrieval",
                        type(e),
                    )

            if requested_method == "dense":
                try:
                    retrieved_chunks = retrieve_dense(
                        db,
                        question,
                        **scope,
                        provider=_override_embedding_provider,
                        store=_override_vector_store,
                        settings=settings,
                    )
                    actual_method_used = "dense"
                except Exception as e:
                    logger.warning(
                        "Dense retrieval failed (%s), attempting BM25 fallback", type(e)
                    )
                    # Fall back to BM25
                    try:
                        retrieved_chunks = retrieve_bm25(db, question, **scope)
                        actual_method_used = "bm25_fallback"
                    except Exception:
                        raise HTTPException(
                            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                            detail="Retrieval service is currently unavailable.",
                        ) from None
            else:  # hybrid (default)
                try:
                    retrieved_chunks = retrieve_hybrid(
                        db,
                        question,
                        **scope,
                        dense_limit=10,
                        bm25_limit=10,
                        provider=_override_embedding_provider,
                        store=_override_vector_store,
                        settings=settings,
                    )
                    actual_method_used = "hybrid"
                except Exception as e:
                    logger.warning(
                        "Hybrid retrieval failed (%s), executing documented BM25 fallback",
                        type(e),
                    )
                    try:
                        retrieved_chunks = retrieve_bm25(db, question, **scope)
                        actual_method_used = "bm25_fallback"
                    except Exception:
                        raise HTTPException(
                            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                            detail="Retrieval service is currently unavailable.",
                        ) from None

    # Format candidate chunks into dictionary representations
    candidate_dicts: list[dict[str, Any]] = []
    for c in retrieved_chunks:
        first_src = c.sources[0] if getattr(c, "sources", None) else None
        candidate_dicts.append({
            "id": c.chunk_id,
            "text": c.text,
            "ordinal": c.ordinal,
            "page_number": getattr(first_src, "page_number", None) if first_src else getattr(c, "page_number", None),
            "source_kind": getattr(first_src, "source_kind", "paragraph") if first_src else getattr(c, "source_kind", "paragraph"),
            "source_index": getattr(first_src, "source_index", c.ordinal + 1) if first_src else getattr(c, "source_index", c.ordinal + 1),
        })

    # If retrieval returned zero candidates
    if not candidate_dicts:
        return ChatResponse(
            document_id=document.id,
            question=question,
            answer="INSUFFICIENT_EVIDENCE: The document does not contain any relevant information to answer this question.",
            citations=[],
            retrieval_method_used=actual_method_used,
            insufficient_evidence=True,
            model_name=getattr(settings, "generation_model", "gemini-3.5-flash-lite"),
        )

    # 4. Construct grounded prompt
    prompt, evidence_map = build_grounded_prompt(question, candidate_dicts)

    # 5. Invoke Grounded Generation Provider
    try:
        raw_answer = generator.generate_grounded_answer(prompt)
    except GenerationError as ge:
        logger.error("Generation error: %s", ge.code)
        if ge.code == "rate_limited":
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="AI service rate limit or quota exceeded. Please try again later.",
            ) from None
        if ge.code == "timeout":
            raise HTTPException(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                detail="AI service request timed out.",
            ) from None
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="AI generation provider error.",
        ) from None
    except Exception as e:
        logger.error("Unexpected generation exception: %s", type(e))
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to generate AI response.",
        ) from None

    # 6. Parse and validate citations
    cleaned_answer, valid_citations, insufficient = parse_and_validate_citations(
        raw_answer, evidence_map, document.id
    )

    schema_citations = [
        ChatCitationSchema(
            citation_id=c.citation_id,
            document_id=c.document_id,
            chunk_id=c.chunk_id,
            page_number=c.page_number,
            source_kind=c.source_kind,
            source_index=c.source_index,
            quote=c.quote,
        )
        for c in valid_citations
    ]

    is_mock_generator = is_mock or isinstance(generator, MockGenerationProvider)
    model_name = "mock" if is_mock_generator else getattr(settings, "generation_model", "gemini-3.5-flash-lite")

    return ChatResponse(
        document_id=document.id,
        question=question,
        answer=cleaned_answer,
        citations=schema_citations,
        retrieval_method_used=actual_method_used,
        insufficient_evidence=insufficient,
        model_name=model_name,
    )
