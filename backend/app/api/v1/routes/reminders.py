"""Authenticated reminder management routes."""

from datetime import UTC, datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import get_current_user
from app.db.session import get_db
from app.models.document import Document
from app.models.intelligence import ExtractedItem
from app.models.reminder import ScheduledReminder
from app.models.user import User
from app.modules.reminders.scheduler import ReminderScheduler, compute_reminder_time
from app.schemas.reminder import (
    BatchReminderResponse,
    CreateBatchRemindersPayload,
    CreateReminderPayload,
    ReminderListResponse,
    ReminderResponse,
    UpdateReminderPayload,
)

router = APIRouter(prefix="/reminders")


def _reminder_to_response(reminder: ScheduledReminder, doc_name: str | None = None) -> ReminderResponse:
    return ReminderResponse(
        id=reminder.id,
        user_id=reminder.user_id,
        document_id=reminder.document_id,
        document_name=doc_name or (reminder.document.original_filename if reminder.document else None),
        extracted_item_id=reminder.extracted_item_id,
        title=reminder.title,
        description=reminder.description,
        action_required=reminder.action_required,
        due_date_utc=reminder.due_date_utc,
        reminder_time_utc=reminder.reminder_time_utc,
        lead_time_option=reminder.lead_time_option,
        timezone=reminder.timezone,
        delivery_status=reminder.delivery_status,
        attempt_count=reminder.attempt_count,
        sent_at=reminder.sent_at,
        next_retry_at=reminder.next_retry_at,
        failure_reason=reminder.failure_reason,
        created_at=reminder.created_at,
    )


@router.post("", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
def create_reminder_endpoint(
    payload: CreateReminderPayload,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ReminderResponse:
    """Creates a new scheduled email reminder for a confirmed deadline or event."""
    document = db.scalar(
        select(Document).where(Document.id == payload.document_id, Document.user_id == user.id)
    )
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found or access denied.",
        )

    if payload.extracted_item_id:
        item = db.scalar(
            select(ExtractedItem).where(
                ExtractedItem.id == payload.extracted_item_id,
                ExtractedItem.user_id == user.id,
                ExtractedItem.document_id == document.id,
            )
        )
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Extracted intelligence item not found.",
            )

    scheduler = ReminderScheduler(default_tz=payload.timezone)
    try:
        reminder = scheduler.create_reminder(
            db,
            user_id=user.id,
            document_id=document.id,
            extracted_item_id=payload.extracted_item_id,
            title=payload.title,
            due_date_utc=payload.due_date_utc,
            lead_time_option=payload.lead_time_option,
            custom_time_utc=payload.custom_time_utc,
            user_timezone=payload.timezone,
            notification_time=payload.notification_time,
            description=payload.description,
            action_required=payload.action_required,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return _reminder_to_response(reminder, document.original_filename)


@router.post("/batch", response_model=BatchReminderResponse, status_code=status.HTTP_201_CREATED)
def create_batch_reminders_endpoint(
    payload: CreateBatchRemindersPayload,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> BatchReminderResponse:
    """Atomically schedules multiple reminders (e.g. 7 days, 3 days, 1 day) for a deadline."""
    document = db.scalar(
        select(Document).where(Document.id == payload.document_id, Document.user_id == user.id)
    )
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found or access denied.",
        )

    if payload.extracted_item_id:
        item = db.scalar(
            select(ExtractedItem).where(
                ExtractedItem.id == payload.extracted_item_id,
                ExtractedItem.user_id == user.id,
                ExtractedItem.document_id == document.id,
            )
        )
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Extracted intelligence item not found.",
            )

    scheduler = ReminderScheduler(default_tz=payload.timezone)
    created, skipped = scheduler.create_batch_reminders(
        db,
        user_id=user.id,
        document_id=document.id,
        extracted_item_id=payload.extracted_item_id,
        title=payload.title,
        due_date_utc=payload.due_date_utc,
        lead_time_options=payload.lead_time_options,
        custom_time_utc=payload.custom_time_utc,
        user_timezone=payload.timezone,
        notification_time=payload.notification_time,
        description=payload.description,
        action_required=payload.action_required,
    )

    return BatchReminderResponse(
        created=[_reminder_to_response(r, document.original_filename) for r in created],
        skipped=skipped,
        total_created=len(created),
    )


@router.get("", response_model=ReminderListResponse, status_code=status.HTTP_200_OK)
def list_reminders(
    status_filter: str | None = Query(None, alias="status"),
    document_id: UUID | None = Query(None),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ReminderListResponse:
    """Lists all reminders owned by the authenticated user with optional status filter."""
    stmt = (
        select(ScheduledReminder, Document.original_filename)
        .join(Document, Document.id == ScheduledReminder.document_id)
        .where(ScheduledReminder.user_id == user.id)
    )
    if status_filter:
        stmt = stmt.where(ScheduledReminder.delivery_status == status_filter)
    if document_id:
        stmt = stmt.where(ScheduledReminder.document_id == document_id)

    stmt = stmt.order_by(ScheduledReminder.reminder_time_utc.asc())
    rows = db.execute(stmt).all()

    items = [_reminder_to_response(r, doc_name) for r, doc_name in rows]
    return ReminderListResponse(items=items, total=len(items))


@router.get("/{reminder_id}", response_model=ReminderResponse, status_code=status.HTTP_200_OK)
def get_reminder(
    reminder_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ReminderResponse:
    """Retrieves single reminder details."""
    row = db.execute(
        select(ScheduledReminder, Document.original_filename)
        .join(Document, Document.id == ScheduledReminder.document_id)
        .where(ScheduledReminder.id == reminder_id, ScheduledReminder.user_id == user.id)
    ).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found.")
    reminder, doc_name = row
    return _reminder_to_response(reminder, doc_name)


@router.patch("/{reminder_id}", response_model=ReminderResponse, status_code=status.HTTP_200_OK)
def update_reminder(
    reminder_id: UUID,
    payload: UpdateReminderPayload,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ReminderResponse:
    """Updates or reschedules an existing reminder."""
    row = db.execute(
        select(ScheduledReminder, Document.original_filename)
        .join(Document, Document.id == ScheduledReminder.document_id)
        .where(ScheduledReminder.id == reminder_id, ScheduledReminder.user_id == user.id)
    ).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found.")
    reminder, doc_name = row
    scheduler = ReminderScheduler()

    if payload.title is not None:
        reminder.title = payload.title[:255]
    if payload.action_required is not None:
        reminder.action_required = payload.action_required
    if payload.timezone is not None:
        reminder.timezone = payload.timezone

    if payload.delivery_status == "dismissed":
        scheduler.dismiss_reminder(db, reminder)
    elif payload.delivery_status == "cancelled":
        scheduler.cancel_reminder(db, reminder)
    elif payload.reminder_time_utc or payload.due_date_utc or payload.lead_time_option:
        due_date = payload.due_date_utc or reminder.due_date_utc
        lead_time = payload.lead_time_option or reminder.lead_time_option
        if payload.reminder_time_utc:
            new_reminder_time = payload.reminder_time_utc
        else:
            new_reminder_time = compute_reminder_time(
                due_date,
                lead_time,
                user_timezone_str=reminder.timezone,
            )
        scheduler.reschedule_reminder(
            db,
            reminder,
            new_reminder_time_utc=new_reminder_time,
            new_due_date_utc=due_date,
        )
    else:
        db.commit()
        db.refresh(reminder)

    return _reminder_to_response(reminder, doc_name)


@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reminder(
    reminder_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> None:
    """Permanently deletes a reminder."""
    reminder = db.scalar(
        select(ScheduledReminder).where(
            ScheduledReminder.id == reminder_id, ScheduledReminder.user_id == user.id
        )
    )
    if not reminder:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found.")
    db.delete(reminder)
    db.commit()
