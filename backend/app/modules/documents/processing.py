from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import select, update

from app.core.config import get_settings
from app.db.session import SessionLocal
from app.models import Document, DocumentSegment
from app.modules.activity.service import record_document_event
from app.modules.documents.errors import EmptyDocumentError, ExtractionError
from app.modules.documents.extractors import extract_document
from app.modules.documents.storage import create_document_storage
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.orchestration import enqueue_indexing_job


def process_document(document_id: UUID, owner_id: UUID) -> None:
    """Claim and extract once; safe to replace with a durable queue worker later."""
    settings = get_settings()
    with SessionLocal() as db:
        claim = db.execute(
            update(Document)
            .where(
                Document.id == document_id,
                Document.user_id == owner_id,
                Document.processing_status == "uploaded",
            )
            .values(processing_status="processing", processing_error=None)
        )
        if claim.rowcount != 1:
            db.rollback()
            return
        db.commit()
        document = db.scalar(
            select(Document).where(Document.id == document_id, Document.user_id == owner_id)
        )
        if document is None:
            return
        storage_key = document.storage_key
        extension = document.file_extension

    try:
        storage = create_document_storage(settings)
        with storage.materialize(storage_key) as local_path:
            extracted = extract_document(local_path, extension)
        with SessionLocal() as db:
            document = db.scalar(
                select(Document).where(
                    Document.id == document_id,
                    Document.user_id == owner_id,
                    Document.processing_status == "processing",
                )
            )
            if document is None:
                return
            db.add_all(
                [
                    DocumentSegment(
                        document_id=document_id,
                        ordinal=segment.ordinal,
                        text=segment.text,
                        source_kind=segment.source_kind,
                        source_index=segment.source_index,
                        page_number=segment.page_number,
                    )
                    for segment in extracted
                ]
            )
            document.processing_status = "completed"
            document.processing_error = None
            document.processed_at = datetime.now(UTC)
            record_document_event(
                db,
                user_id=owner_id,
                document_id=document_id,
                document_name=document.original_filename,
                event_type="document_processing_completed",
            )
            # Enqueue and execute relational chunking for retrieval
            enqueue_indexing_job(
                db,
                document_id=document_id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            db.commit()

            from app.modules.rag.indexing_jobs import claim_document_job
            from app.modules.rag.orchestration import index_claimed_job

            claim = claim_document_job(
                db,
                document_id=document_id,
                owner_id=owner_id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            if claim:
                db.commit()
                index_claimed_job(db, claim)
                db.commit()
    except (EmptyDocumentError, ExtractionError) as error:
        _mark_failed(document_id, owner_id, str(error))
    except Exception:
        _mark_failed(document_id, owner_id, "The document could not be processed.")


def _mark_failed(document_id: UUID, owner_id: UUID, message: str) -> None:
    with SessionLocal() as db:
        document = db.scalar(
            select(Document).where(
                Document.id == document_id,
                Document.user_id == owner_id,
                Document.processing_status == "processing",
            )
        )
        if document is None:
            return
        document.processing_status = "failed"
        document.processing_error = message[:500]
        document.processed_at = datetime.now(UTC)
        record_document_event(
            db,
            user_id=owner_id,
            document_id=document_id,
            document_name=document.original_filename,
            event_type="document_processing_failed",
        )
        db.commit()
