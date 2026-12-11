"""Regression tests for cross-lingual (Telugu/Hindi/English) QA on English documents."""

from uuid import uuid4

import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.api.v1.routes.chat import (
    document_chat,
    set_embedding_provider_override,
    set_generation_provider_override,
    set_vector_store_override,
)
from app.core.config import Settings
from app.db.base import Base
from app.models import (
    Document,
    DocumentIndexingJob,
    DocumentSegment,
    User,
)
from app.modules.intelligence.extraction import DocumentIntelligenceService
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.dense_indexing import ensure_document_dense_vectors
from app.modules.rag.hybrid_retrieval import retrieve_hybrid
from app.modules.rag.orchestration import ensure_document_chunks
from app.schemas.chat import ChatRequest


@pytest.fixture
def sqlite_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, "connect")
    def enable_sqlite_foreign_keys(connection, _record) -> None:
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


class CrossLingualSemanticEmbeddingProvider:
    """Deterministic 768-d cross-lingual embedding mock for English/Telugu/Hindi."""

    def __init__(self) -> None:
        self.embed_document_calls: list[list[str]] = []
        self.embed_query_calls: list[str] = []

    @staticmethod
    def _semantic_vector(text: str) -> list[float]:
        lowered = text.lower()
        vec = [0.0] * 768
        # Axis 0: examination registration deadline concept across EN/TE/HI
        if any(
            kw in lowered
            for kw in (
                "examination registration",
                "registration by",
                "పరీక్ష రిజిస్ట్రేషన్",
                "రిజిస్ట్రేషన్ చివరి తేదీ",
                "परीक्षा पंजीकरण",
                "अंतिम तिथि",
            )
        ):
            vec[0] = 0.95
            vec[1] = 0.1
        # Axis 2: hall ticket collection concept
        elif any(kw in lowered for kw in ("hall ticket", "హాల్ టికెట్", "प्रवेश पत्र")):
            vec[2] = 0.95
        # Fallback non-zero vector
        else:
            vec[3] = 0.95
        return vec

    def embed_documents(self, texts, *, titles=None):
        batch = list(texts)
        self.embed_document_calls.append(batch)
        return [self._semantic_vector(t) for t in batch]

    def embed_query(self, text: str) -> list[float]:
        self.embed_query_calls.append(text)
        return self._semantic_vector(text)


class CrossLingualGroundedGenerator:
    """Deterministic grounded generator verifying retrieved English evidence & question language."""

    def __init__(self) -> None:
        self.prompts: list[str] = []

    def generate_grounded_answer(self, prompt: str, *, system_instruction: str = "") -> str:
        self.prompts.append(prompt)
        if "December 15, 2026" not in prompt:
            return "INSUFFICIENT_EVIDENCE: Missing registration deadline in evidence."
        if "పరీక్ష" in prompt:
            return "పరీక్ష రిజిస్ట్రేషన్ చివరి తేదీ డిసెంబర్ 15, 2026 [1]."
        if "परीक्षा" in prompt:
            return "परीक्षा पंजीकरण की अंतिम तिथि 15 दिसंबर 2026 है [1]."
        return "The examination registration deadline is December 15, 2026 [1]."


def _create_exam_notification_doc(db: Session, *, email: str) -> tuple[User, Document]:
    user = User(
        id=uuid4(),
        email=email,
        full_name="Test Student",
        password_hash="hashed_pw",
        is_active=True,
    )
    doc = Document(
        id=uuid4(),
        user=user,
        original_filename="exam_notification.txt",
        storage_key=f"{uuid4().hex}-exam_notification.txt",
        file_extension="txt",
        mime_type="text/plain",
        file_size_bytes=320,
        processing_status="completed",
    )
    db.add_all([user, doc])
    db.flush()
    db.add(
        DocumentSegment(
            document_id=doc.id,
            ordinal=0,
            text=(
                "COLLEGE EXAMINATION NOTIFICATION\n\n"
                "Issued on November 29, 2026.\n\n"
                "Students must complete examination registration by December 15, 2026.\n\n"
                "The examination fee must be paid by December 18, 2026."
            ),
            source_kind="txt_line",
            source_index=1,
            page_number=None,
        )
    )
    db.commit()
    return user, doc


def test_cross_lingual_english_telugu_hindi_chat_on_english_document(
    sqlite_engine, tmp_path
) -> None:
    settings = Settings(
        _env_file=None,
        chroma_storage_dir=tmp_path / "chroma",
        generation_provider="gemini",
        embedding_provider="gemini",
    )
    embedder = CrossLingualSemanticEmbeddingProvider()
    generator = CrossLingualGroundedGenerator()
    store = ChromaVectorStore(settings)

    with Session(sqlite_engine) as db:
        user, doc = _create_exam_notification_doc(db, email="te-qa@example.test")

        # Reproduce relational-only state (DocumentChunk exists, Job is 'indexed', Chroma empty).
        chunks = ensure_document_chunks(
            db,
            document_id=doc.id,
            owner_id=user.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        assert len(chunks) == 1
        job = db.query(DocumentIndexingJob).filter_by(document_id=doc.id).one()
        assert job.status == "indexed"

        # Without ensure_document_dense_vectors, Telugu query against empty Chroma fails.
        assert (
            retrieve_hybrid(
                db,
                "పరీక్ష రిజిస్ట్రేషన్ చివరి తేదీ ఎప్పుడు?",
                owner_id=user.id,
                document_id=doc.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
                provider=embedder,
                store=store,
                settings=settings,
            )
            == []
        )

        # Now test live document_chat route with real ChromaVectorStore + cross-lingual embeddings.
        set_generation_provider_override(generator)
        set_embedding_provider_override(embedder)
        set_vector_store_override(store)
        try:
            # 1) Telugu question
            te_resp = document_chat(
                document_id=doc.id,
                payload=ChatRequest(
                    question="పరీక్ష రిజిస్ట్రేషన్ చివరి తేదీ ఎప్పుడు?",
                    retrieval_method="hybrid",
                ),
                user=user,
                db=db,
                settings=settings,
                generator=generator,
            )
            assert te_resp.insufficient_evidence is False
            assert "డిసెంబర్ 15, 2026" in te_resp.answer
            assert te_resp.retrieval_method_used == "hybrid"
            assert len(te_resp.citations) == 1
            assert te_resp.citations[0].chunk_id == chunks[0].id
            assert len(embedder.embed_document_calls) == 1

            # 2) Hindi question -> must reuse existing ChromaDB vectors (0 extra doc embeds)
            hi_resp = document_chat(
                document_id=doc.id,
                payload=ChatRequest(
                    question="परीक्षा पंजीकरण की अंतिम तिथि कब है?",
                    retrieval_method="hybrid",
                ),
                user=user,
                db=db,
                settings=settings,
                generator=generator,
            )
            assert hi_resp.insufficient_evidence is False
            assert "15 दिसंबर 2026" in hi_resp.answer
            assert len(hi_resp.citations) == 1
            assert len(embedder.embed_document_calls) == 1

            # 3) English question -> also works without regenerating embeddings
            en_resp = document_chat(
                document_id=doc.id,
                payload=ChatRequest(
                    question="When is the examination registration deadline?",
                    retrieval_method="hybrid",
                ),
                user=user,
                db=db,
                settings=settings,
                generator=generator,
            )
            assert en_resp.insufficient_evidence is False
            assert "December 15, 2026" in en_resp.answer
            assert len(en_resp.citations) == 1
            assert len(embedder.embed_document_calls) == 1
        finally:
            set_generation_provider_override(None)
            set_embedding_provider_override(None)
            set_vector_store_override(None)


def test_cross_user_isolation_and_intelligence_relational_boundary(
    sqlite_engine, tmp_path
) -> None:
    settings = Settings(
        _env_file=None,
        chroma_storage_dir=tmp_path / "chroma",
        generation_provider="gemini",
        embedding_provider="gemini",
    )
    embedder = CrossLingualSemanticEmbeddingProvider()
    store = ChromaVectorStore(settings)

    with Session(sqlite_engine) as db:
        owner, doc = _create_exam_notification_doc(db, email="owner-cl@example.test")
        intruder = User(
            id=uuid4(),
            email="intruder-cl@example.test",
            full_name="Other User",
            password_hash="hashed_pw",
            is_active=True,
        )
        db.add(intruder)
        db.commit()

        # Intelligence extraction only builds relational chunks and must not trigger embeddings.
        class MockIntelGen:
            def generate_grounded_answer(self, prompt: str, *, system_instruction: str = "") -> str:
                return "[]"

        intel = DocumentIntelligenceService(MockIntelGen())
        intel.extract_from_document(db, doc, owner.id)
        assert len(embedder.embed_document_calls) == 0

        # Unauthorized user cannot trigger dense indexing or chat on owner's document.
        assert (
            ensure_document_dense_vectors(
                db,
                document_id=doc.id,
                owner_id=intruder.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
                provider=embedder,
                store=store,
                settings=settings,
            )
            == 0
        )
        assert len(embedder.embed_document_calls) == 0

        with pytest.raises(HTTPException) as exc_info:
            document_chat(
                document_id=doc.id,
                payload=ChatRequest(
                    question="పరీక్ష రిజిస్ట్రేషన్ చివరి తేదీ ఎప్పుడు?",
                    retrieval_method="hybrid",
                ),
                user=intruder,
                db=db,
                settings=settings,
                generator=CrossLingualGroundedGenerator(),
            )
        assert exc_info.value.status_code == 404
