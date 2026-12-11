"""Focused deterministic tests for embedding quota protection, dynamic batching, and reuse."""

from collections.abc import Sequence
from typing import Any
from unittest.mock import MagicMock
from uuid import uuid4

import pytest

from app.core.config import Settings
from app.models import Document, DocumentChunk, DocumentChunkSource, DocumentIndexingJob, DocumentSegment, User
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.dense_indexing import index_dense_job
from app.modules.rag.generation import GeminiGenerationProvider
from app.modules.rag.indexing_jobs import JobClaim
from app.modules.rag.providers import EmbeddingProviderError
from app.modules.rag.quota import (
    DailyQuotaExhaustedError,
    EmbeddingQuotaTracker,
    batch_by_tokens,
    estimate_tokens,
)
from app.modules.rag.vector_store import VectorRecord, VectorSource


class SimulatedClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.time = start

    def __call__(self) -> float:
        return self.time

    def sleep(self, seconds: float) -> None:
        self.time += seconds


def test_token_estimation_conservative_bounds():
    # Short text
    short_text = "DocuMind AI live embedding probe."
    short_tokens = estimate_tokens(short_text)
    assert short_tokens >= len(short_text.split())
    assert short_tokens >= 15  # Includes formatting headroom

    # Multilingual / high-byte text
    multilingual = "ఫార్మ్‌డైరెక్ట్ రైతులకు వినియోగదారులకు ప్రత్యక్ష కనెక్షన్ అందిస్తుంది"
    multi_tokens = estimate_tokens(multilingual)
    assert multi_tokens > len(multilingual.split())
    assert multi_tokens >= len(multilingual.encode("utf-8")) // 3

    # Empty text
    assert estimate_tokens("") == 0


def test_dynamic_batching_respects_token_and_count_limits():
    # 5 items of ~238 estimated tokens each
    items = ["chunk of text " * 50 for _ in range(5)]
    item_cost = estimate_tokens(items[0])
    assert item_cost > 200

    # Batch with max_batch_tokens allowing only 2 items
    batches = batch_by_tokens(items, max_batch_size=10, max_batch_tokens=item_cost * 2 + 10)
    assert len(batches) == 3
    assert len(batches[0]) == 2
    assert len(batches[1]) == 2
    assert len(batches[2]) == 1

    # Batch with count limit
    batches_count = batch_by_tokens(items, max_batch_size=2, max_batch_tokens=100000)
    assert len(batches_count) == 3
    assert len(batches_count[0]) == 2
    assert len(batches_count[1]) == 2
    assert len(batches_count[2]) == 1


def test_quota_tracker_tpm_pacing_with_simulated_clock():
    clock = SimulatedClock(1000.0)
    settings = Settings(
        embedding_max_rpm=80,
        embedding_max_tpm=1000,  # Small limit for test
        embedding_max_rpd=900,
        embedding_tpm_window_seconds=60.0,
    )
    tracker = EmbeddingQuotaTracker(settings, clock=clock, sleep=clock.sleep)

    # First request consumes 600 tokens -> granted immediately
    slept = tracker.acquire(600)
    assert slept == 0.0
    status = tracker.get_status()
    assert status["tpm"] == 600
    assert status["rpm"] == 1

    # Second request requires 500 tokens -> exceeds 1000 TPM -> must pace until 60s window clears
    slept2 = tracker.acquire(500)
    assert slept2 >= 60.0  # Simulated clock advanced
    assert clock() >= 1060.0
    status2 = tracker.get_status()
    # Old 600 token request aged out; only the new 500 token request remains
    assert status2["tpm"] == 500
    assert status2["rpm"] == 1


def test_quota_tracker_rpm_pacing_with_simulated_clock():
    clock = SimulatedClock(2000.0)
    settings = Settings(
        embedding_max_rpm=3,  # Small limit for test
        embedding_max_tpm=100000,
        embedding_max_rpd=900,
        embedding_tpm_window_seconds=60.0,
    )
    tracker = EmbeddingQuotaTracker(settings, clock=clock, sleep=clock.sleep)

    # Make 3 requests
    for _ in range(3):
        tracker.acquire(10)
    assert tracker.get_status()["rpm"] == 3

    # 4th request must wait for the oldest to age out
    slept = tracker.acquire(10)
    assert slept >= 60.0
    assert tracker.get_status()["rpm"] == 1


def test_quota_tracker_rpd_exhaustion_stops_execution():
    clock = SimulatedClock(3000.0)
    settings = Settings(
        embedding_max_rpm=100,
        embedding_max_tpm=100000,
        embedding_max_rpd=2,  # Limit is 2
        embedding_rpd_window_seconds=86400.0,
    )
    tracker = EmbeddingQuotaTracker(settings, clock=clock, sleep=clock.sleep)

    tracker.acquire(10)
    tracker.acquire(10)

    # 3rd request reaches daily limit -> raises DailyQuotaExhaustedError
    with pytest.raises(DailyQuotaExhaustedError) as exc_info:
        tracker.acquire(10)
    assert exc_info.value.code == "rate_limited"


def test_generation_model_configuration_gemini_35_flash_lite():
    settings = Settings()
    assert settings.generation_model == "gemini-3.5-flash-lite"

    # Verify GeminiGenerationProvider initializes with gemini-3.5-flash-lite
    provider = GeminiGenerationProvider(settings, client=MagicMock())
    assert provider._model == "gemini-3.5-flash-lite"


class MockVectorStoreWithExisting:
    def __init__(self, existing_ids: set[str] | None = None) -> None:
        self.existing_ids = existing_ids or set()
        self.upserted_records: list[VectorRecord] = []

    def get_existing_chunk_ids(
        self,
        ids: Sequence[str],
        *,
        owner_id: Any,
        document_id: Any,
        pipeline_version: str,
    ) -> set[str]:
        return set(ids) & self.existing_ids

    def upsert(self, records: Sequence[VectorRecord]) -> None:
        self.upserted_records.extend(records)


def test_dense_indexing_embedding_reuse_and_partial_recovery():
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from sqlalchemy.pool import StaticPool
    from app.db.base import Base

    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    db = Session()

    user_id = uuid4()
    doc_id = uuid4()
    pipeline_version = DEFAULT_PIPELINE_VERSION

    user = User(
        id=user_id,
        email="test@example.com",
        password_hash="pw",
        full_name="Test User",
        is_active=True,
    )
    doc = Document(
        id=doc_id,
        user_id=user_id,
        original_filename="test.docx",
        storage_key="test/key",
        file_size_bytes=100,
        mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        file_extension="docx",
        processing_status="completed",
    )
    db.add_all([user, doc])

    c1 = DocumentChunk(id="c" + "1" * 63, document_id=doc_id, pipeline_version=pipeline_version, ordinal=0, text="First paragraph")
    c2 = DocumentChunk(id="c" + "2" * 63, document_id=doc_id, pipeline_version=pipeline_version, ordinal=1, text="Second paragraph")
    c3 = DocumentChunk(id="c" + "3" * 63, document_id=doc_id, pipeline_version=pipeline_version, ordinal=2, text="Third paragraph")
    db.add_all([c1, c2, c3])
    db.flush()

    for c in [c1, c2, c3]:
        src = DocumentChunkSource(
            chunk_id=c.id,
            document_id=doc_id,
            source_segment_id=uuid4(),
            ordinal=0,
            source_kind="paragraph",
            source_index=1,
            page_number=1,
        )
        db.add(src)

    job = DocumentIndexingJob(
        document_id=doc_id,
        pipeline_version=pipeline_version,
        status="processing",
        claim_token=uuid4(),
    )
    db.add(job)
    db.commit()

    claim = JobClaim(job.id, doc_id, pipeline_version, 1, job.claim_token)

    # Chunk 1 was already indexed in Chroma
    mock_store = MockVectorStoreWithExisting(existing_ids={c1.id})

    # Mock embedding provider
    mock_provider = MagicMock()
    mock_provider.embed_documents.return_value = [[0.1] * 768, [0.2] * 768]

    res = index_dense_job(
        db,
        claim,
        owner_id=user_id,
        provider=mock_provider,
        store=mock_store,
        settings=Settings(embedding_batch_size=10),
    )

    assert res.status == "indexed"
    # Verify mock_provider was only asked to embed missing chunks (c2, c3), reusing c1
    mock_provider.embed_documents.assert_called_once_with(["Second paragraph", "Third paragraph"])
    # Verify mock_store only upserted c2 and c3
    assert len(mock_store.upserted_records) == 2
    assert {r.chunk_id for r in mock_store.upserted_records} == {c2.id, c3.id}

    db.close()
    Base.metadata.drop_all(engine)
    engine.dispose()
