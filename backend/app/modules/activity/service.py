from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import ActivityEvent

EVENT_TITLES = {
    "document_uploaded": "Document uploaded",
    "document_processing_completed": "Document processing completed",
    "document_processing_failed": "Document processing failed",
    "document_deleted": "Document deleted",
}


def record_document_event(
    db: Session, *, user_id: UUID, document_id: UUID, document_name: str, event_type: str
) -> ActivityEvent:
    """Record a document event once, even if a processing callback is repeated."""
    if event_type not in EVENT_TITLES:
        raise ValueError(f"Unsupported activity event type: {event_type}")
    existing = db.scalar(
        select(ActivityEvent).where(
            ActivityEvent.user_id == user_id,
            ActivityEvent.document_id == document_id,
            ActivityEvent.event_type == event_type,
        )
    )
    if existing is not None:
        return existing

    event = ActivityEvent(
        user_id=user_id,
        document_id=document_id,
        document_name=document_name,
        event_type=event_type,
    )
    try:
        with db.begin_nested():
            db.add(event)
            db.flush()
    except IntegrityError:
        existing = db.scalar(
            select(ActivityEvent).where(
                ActivityEvent.user_id == user_id,
                ActivityEvent.document_id == document_id,
                ActivityEvent.event_type == event_type,
            )
        )
        if existing is None:
            raise
        return existing
    return event
