"""Transactional lifecycle operations for persistent document indexing jobs."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentIndexingJob

_SAFE_ERROR_CODE = re.compile(r"[a-z][a-z0-9_]{0,63}\Z")


@dataclass(frozen=True, slots=True)
class JobClaim:
    """Claim payload for an internal worker; claim_token fences stale workers."""

    job_id: UUID
    document_id: UUID
    pipeline_version: str
    attempt_count: int
    claim_token: UUID


def claim_next_job(
    db: Session,
    *,
    max_attempts: int = 3,
    pipeline_version: str | None = None,
    document_id: UUID | None = None,
    owner_id: UUID | None = None,
    now: datetime | None = None,
) -> JobClaim | None:
    """Atomically claim the oldest eligible pending job.

    PostgreSQL uses ``FOR UPDATE SKIP LOCKED`` to let concurrent workers claim
    different rows. The conditional UPDATE is an additional state guard and
    provides safe single-writer behavior on SQLite. This function does not
    commit: the caller must commit the claim before doing external work so the
    row lock is released and the processing status is durable.
    """

    _validate_max_attempts(max_attempts)
    timestamp = now or datetime.now(UTC)
    candidate = select(DocumentIndexingJob.id).where(
        DocumentIndexingJob.status == "pending",
        DocumentIndexingJob.attempt_count < max_attempts,
    )
    if owner_id is not None:
        candidate = candidate.join(
            Document, Document.id == DocumentIndexingJob.document_id
        ).where(Document.user_id == owner_id)
    if pipeline_version is not None:
        candidate = candidate.where(DocumentIndexingJob.pipeline_version == pipeline_version)
    if document_id is not None:
        candidate = candidate.where(DocumentIndexingJob.document_id == document_id)
    candidate = (
        candidate.order_by(DocumentIndexingJob.created_at, DocumentIndexingJob.id)
        .limit(1)
        .with_for_update(skip_locked=True)
    )
    job_id = db.scalar(candidate)
    if job_id is None:
        return None

    claim_token = uuid4()
    claimed = db.execute(
        update(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.id == job_id,
            DocumentIndexingJob.status == "pending",
            DocumentIndexingJob.attempt_count < max_attempts,
        )
        .values(
            status="processing",
            attempt_count=DocumentIndexingJob.attempt_count + 1,
            started_at=timestamp,
            completed_at=None,
            updated_at=timestamp,
            last_error=None,
            claim_token=claim_token,
        )
        .returning(
            DocumentIndexingJob.id,
            DocumentIndexingJob.document_id,
            DocumentIndexingJob.pipeline_version,
            DocumentIndexingJob.attempt_count,
        )
    ).one_or_none()
    if claimed is None:
        return None
    return JobClaim(
        job_id=claimed.id,
        document_id=claimed.document_id,
        pipeline_version=claimed.pipeline_version,
        attempt_count=claimed.attempt_count,
        claim_token=claim_token,
    )


def claim_document_job(
    db: Session,
    *,
    document_id: UUID,
    owner_id: UUID | None = None,
    pipeline_version: str | None = None,
    max_attempts: int = 3,
    now: datetime | None = None,
) -> JobClaim | None:
    """Atomically claim an eligible pending indexing job strictly for one document."""
    return claim_next_job(
        db,
        max_attempts=max_attempts,
        pipeline_version=pipeline_version,
        document_id=document_id,
        owner_id=owner_id,
        now=now,
    )


def complete_job(
    db: Session,
    *,
    job_id: UUID,
    claim_token: UUID,
    now: datetime | None = None,
) -> bool:
    """Mark a currently claimed job indexed, rejecting stale claim tokens."""

    timestamp = now or datetime.now(UTC)
    result = db.execute(
        update(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.id == job_id,
            DocumentIndexingJob.status == "processing",
            DocumentIndexingJob.claim_token == claim_token,
        )
        .values(
            status="indexed",
            completed_at=timestamp,
            updated_at=timestamp,
            last_error=None,
            claim_token=None,
        )
    )
    return result.rowcount == 1


def fail_job(
    db: Session,
    *,
    job_id: UUID,
    claim_token: UUID,
    error_code: str,
    now: datetime | None = None,
) -> bool:
    """Record a safe failure code for the matching active claim only."""

    if not _SAFE_ERROR_CODE.fullmatch(error_code):
        raise ValueError("error_code must be a lowercase safe error code")
    timestamp = now or datetime.now(UTC)
    result = db.execute(
        update(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.id == job_id,
            DocumentIndexingJob.status == "processing",
            DocumentIndexingJob.claim_token == claim_token,
        )
        .values(
            status="failed",
            completed_at=timestamp,
            updated_at=timestamp,
            last_error=error_code,
            claim_token=None,
        )
    )
    return result.rowcount == 1


def retry_failed_job(
    db: Session,
    *,
    job_id: UUID,
    max_attempts: int = 3,
    now: datetime | None = None,
) -> bool:
    """Requeue a failed job if another attempt remains under its limit."""

    _validate_max_attempts(max_attempts)
    timestamp = now or datetime.now(UTC)
    result = db.execute(
        update(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.id == job_id,
            DocumentIndexingJob.status == "failed",
            DocumentIndexingJob.attempt_count < max_attempts,
        )
        .values(
            status="pending",
            started_at=None,
            completed_at=None,
            updated_at=timestamp,
            last_error=None,
            claim_token=None,
        )
    )
    return result.rowcount == 1


def recover_stale_jobs(
    db: Session,
    *,
    stale_before: datetime,
    max_attempts: int = 3,
    now: datetime | None = None,
) -> int:
    """Requeue stale claims or fail those that have exhausted attempts.

    Recovery clears the lease token. A worker finishing after recovery cannot
    mutate the job because completion/failure requires the old token and the
    row is no longer processing. The caller controls the surrounding commit.
    """

    _validate_max_attempts(max_attempts)
    timestamp = now or datetime.now(UTC)
    stale = (
        DocumentIndexingJob.status == "processing",
        DocumentIndexingJob.started_at.is_not(None),
        DocumentIndexingJob.started_at <= stale_before,
    )
    requeued = db.execute(
        update(DocumentIndexingJob)
        .where(
            *stale,
            DocumentIndexingJob.attempt_count < max_attempts,
        )
        .values(
            status="pending",
            started_at=None,
            completed_at=None,
            updated_at=timestamp,
            last_error="stale_claim_recovered",
            claim_token=None,
        )
    )
    exhausted = db.execute(
        update(DocumentIndexingJob)
        .where(
            *stale,
            DocumentIndexingJob.attempt_count >= max_attempts,
        )
        .values(
            status="failed",
            completed_at=timestamp,
            updated_at=timestamp,
            last_error="stale_claim_max_attempts",
            claim_token=None,
        )
    )
    return (requeued.rowcount or 0) + (exhausted.rowcount or 0)


def _validate_max_attempts(max_attempts: int) -> None:
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least one")
