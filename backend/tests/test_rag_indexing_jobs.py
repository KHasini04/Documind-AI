import os
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from uuid import UUID, uuid4

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models import Document, DocumentIndexingJob, User
from app.modules.rag.indexing_jobs import (
    claim_next_job,
    complete_job,
    fail_job,
    recover_stale_jobs,
    retry_failed_job,
)


@pytest.fixture
def job_engine():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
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


def add_job(
    db: Session, *, pipeline_version: str = "chunk-v1", status: str = "pending"
) -> DocumentIndexingJob:
    user = User(
        email=f"{uuid4().hex}@example.test",
        full_name="Synthetic Indexing Test",
        password_hash="test-hash",
    )
    document = Document(
        user=user,
        original_filename="index-test.txt",
        storage_key=f"{uuid4().hex}.txt",
        file_extension="txt",
        mime_type="text/plain",
        file_size_bytes=12,
    )
    job = DocumentIndexingJob(
        document=document,
        pipeline_version=pipeline_version,
        status=status,
    )
    db.add(job)
    db.flush()
    return job


def test_claiming_pending_job_increments_attempt_only_on_claim(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        job_id, document_id = job.id, job.document_id

        claim = claim_next_job(db, max_attempts=3)
        assert claim is not None
        assert claim.job_id == job_id
        assert claim.document_id == document_id
        assert claim.pipeline_version == "chunk-v1"
        assert claim.attempt_count == 1
        assert claim.claim_token
        db.commit()

        persisted = db.get(DocumentIndexingJob, job_id)
        assert persisted.status == "processing"
        assert persisted.attempt_count == 1
        assert persisted.claim_token == claim.claim_token


def test_two_claimers_cannot_claim_the_same_job_sequentially(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        job_id = job.id

    with Session(job_engine) as first_db, Session(job_engine) as second_db:
        first_claim = claim_next_job(first_db)
        first_db.commit()
        second_claim = claim_next_job(second_db)
        second_db.commit()

    assert first_claim is not None
    assert second_claim is None
    with Session(job_engine) as db:
        assert db.get(DocumentIndexingJob, job_id).attempt_count == 1


def test_successful_completion_requires_the_current_claim(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        claim = claim_next_job(db)
        db.commit()

        assert claim is not None
        assert not complete_job(db, job_id=claim.job_id, claim_token=uuid4())
        db.commit()
        assert complete_job(db, job_id=claim.job_id, claim_token=claim.claim_token)
        db.commit()

        completed = db.get(DocumentIndexingJob, job.id)
        assert completed.status == "indexed"
        assert completed.attempt_count == 1
        assert completed.completed_at is not None
        assert completed.claim_token is None
        assert not complete_job(db, job_id=claim.job_id, claim_token=claim.claim_token)


def test_failure_then_retry_increments_attempt_when_reclaimed(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        first_claim = claim_next_job(db, max_attempts=3)
        db.commit()
        assert first_claim is not None

        assert fail_job(
            db,
            job_id=first_claim.job_id,
            claim_token=first_claim.claim_token,
            error_code="provider_unavailable",
        )
        db.commit()
        failed = db.get(DocumentIndexingJob, job.id)
        assert failed.status == "failed"
        assert failed.last_error == "provider_unavailable"
        assert failed.claim_token is None

        assert retry_failed_job(db, job_id=job.id, max_attempts=3)
        db.commit()
        assert db.get(DocumentIndexingJob, job.id).status == "pending"
        second_claim = claim_next_job(db, max_attempts=3)
        db.commit()
        assert second_claim is not None
        assert second_claim.attempt_count == 2
        assert second_claim.claim_token != first_claim.claim_token


def test_max_attempts_blocks_claim_and_manual_retry(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        claim = claim_next_job(db, max_attempts=1)
        db.commit()
        assert claim is not None
        assert fail_job(
            db,
            job_id=claim.job_id,
            claim_token=claim.claim_token,
            error_code="indexing_failed",
        )
        db.commit()

        assert not retry_failed_job(db, job_id=job.id, max_attempts=1)
        assert claim_next_job(db, max_attempts=1) is None
        assert db.get(DocumentIndexingJob, job.id).attempt_count == 1


def test_duplicate_claim_and_duplicate_active_job_are_blocked(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        first = claim_next_job(db)
        db.commit()
        duplicate = claim_next_job(db)
        assert first is not None
        assert duplicate is None

        db.add(
            DocumentIndexingJob(
                document_id=job.document_id,
                pipeline_version=job.pipeline_version,
                status="pending",
            )
        )
        with pytest.raises(IntegrityError):
            db.commit()


def test_stale_job_is_requeued_and_old_claim_is_fenced(job_engine) -> None:
    old_start = datetime.now(UTC) - timedelta(hours=1)
    cutoff = datetime.now(UTC) - timedelta(minutes=30)
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        claim = claim_next_job(db, now=old_start, max_attempts=3)
        db.commit()
        assert claim is not None

        assert recover_stale_jobs(db, stale_before=cutoff, max_attempts=3) == 1
        db.commit()
        recovered = db.get(DocumentIndexingJob, job.id)
        assert recovered.status == "pending"
        assert recovered.attempt_count == 1
        assert recovered.last_error == "stale_claim_recovered"
        assert recovered.claim_token is None
        assert not complete_job(db, job_id=job.id, claim_token=claim.claim_token)

        replacement = claim_next_job(db, max_attempts=3)
        db.commit()
        assert replacement is not None
        assert replacement.attempt_count == 2
        assert replacement.claim_token != claim.claim_token
        assert not fail_job(
            db,
            job_id=job.id,
            claim_token=claim.claim_token,
            error_code="late_failure",
        )


def test_stale_job_at_max_attempts_becomes_failed(job_engine) -> None:
    old_start = datetime.now(UTC) - timedelta(hours=1)
    cutoff = datetime.now(UTC) - timedelta(minutes=30)
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        claim = claim_next_job(db, max_attempts=1, now=old_start)
        db.commit()
        assert claim is not None

        assert recover_stale_jobs(db, stale_before=cutoff, max_attempts=1) == 1
        db.commit()
        recovered = db.get(DocumentIndexingJob, job.id)
        assert recovered.status == "failed"
        assert recovered.attempt_count == 1
        assert recovered.last_error == "stale_claim_max_attempts"
        assert recovered.completed_at is not None


def test_invalid_state_transitions_and_error_codes_are_rejected(job_engine) -> None:
    with Session(job_engine) as db:
        job = add_job(db)
        db.commit()
        assert not complete_job(db, job_id=job.id, claim_token=uuid4())
        with pytest.raises(ValueError, match="lowercase safe error code"):
            fail_job(
                db,
                job_id=job.id,
                claim_token=uuid4(),
                error_code="secret=do-not-store",
            )
        with pytest.raises(ValueError, match="at least one"):
            claim_next_job(db, max_attempts=0)


def test_pipeline_version_filtering_claims_only_matching_job(job_engine) -> None:
    with Session(job_engine) as db:
        first = add_job(db, pipeline_version="chunk-v1")
        second = add_job(db, pipeline_version="chunk-v2")
        db.commit()

        claim = claim_next_job(db, pipeline_version="chunk-v2")
        db.commit()
        assert claim is not None
        assert claim.job_id == second.id
        assert claim.pipeline_version == "chunk-v2"
        assert db.get(DocumentIndexingJob, first.id).status == "pending"


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="Set TEST_POSTGRES_URL to an isolated PostgreSQL database at the latest migration head",
)
def test_postgresql_concurrent_workers_claim_distinct_jobs() -> None:
    """Real concurrent-row-lock check; intentionally opt-in for an isolated PG test DB."""

    engine = create_engine(os.environ["TEST_POSTGRES_URL"], pool_pre_ping=True)
    user_id = uuid4()
    doc_id = uuid4()
    barrier = Barrier(2)
    try:
        with Session(engine) as db:
            user = User(
                id=user_id,
                email=f"{user_id.hex}@indexing-test.example",
                full_name="Synthetic concurrency test",
                password_hash="not-a-real-password-hash",
            )
            db.add(user)
            document = Document(
                id=doc_id,
                user_id=user_id,
                original_filename="concurrent.txt",
                storage_key=f"{uuid4().hex}.txt",
                file_extension="txt",
                mime_type="text/plain",
                file_size_bytes=1,
            )
            db.add(document)
            db.flush()
            db.add(DocumentIndexingJob(document_id=document.id, pipeline_version="concurrency-v1"))
            db.commit()

        def worker_claim() -> UUID | None:
            with Session(engine) as db:
                barrier.wait(timeout=10)
                claim = claim_next_job(db, pipeline_version="concurrency-v1")
                db.commit()
                return claim.job_id if claim else None

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _index: worker_claim(), range(2)))
        claimed_ids = [job_id for job_id in results if job_id is not None]
        assert len(claimed_ids) == 1
        assert claimed_ids[0] is not None
    finally:
        with Session(engine) as db:
            user = db.get(User, user_id)
            if user is not None:
                db.delete(user)
                db.commit()
        engine.dispose()
