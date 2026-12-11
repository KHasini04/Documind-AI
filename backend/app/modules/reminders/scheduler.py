"""Reminder scheduling service for DocuMind AI.

Calculates reminder dispatch times, creates idempotent database records,
handles lead time options, timezone transformations, and reschedule/cancellation flows.
"""

from __future__ import annotations

import hashlib
import logging
from datetime import UTC, datetime, timedelta
from typing import Literal
from uuid import UUID
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.intelligence import ExtractedItem
from app.models.reminder import ScheduledReminder
from app.models.user import User

logger = logging.getLogger(__name__)

LeadTimeOption = Literal["7_days", "3_days", "1_day", "same_day", "custom"]


def _build_idempotency_key(
    user_id: UUID,
    document_id: UUID,
    extracted_item_id: UUID | None,
    title: str,
    lead_time_option: str,
    reminder_time_utc: datetime,
) -> str:
    """Constructs a deterministic SHA-256 idempotency key that strictly fits in VARCHAR(128)."""
    time_slot = int(reminder_time_utc.timestamp())
    item_slug = str(extracted_item_id) if extracted_item_id else title.strip().lower()
    raw = f"rem:{user_id}:{document_id}:{item_slug}:{lead_time_option}:{time_slot}"
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return f"rem:{digest}"


def compute_reminder_time(
    due_date_utc: datetime,
    lead_time_option: LeadTimeOption,
    *,
    custom_time_utc: datetime | None = None,
    user_timezone_str: str = "Asia/Kolkata",
    notification_time: str | None = "09:00",
) -> datetime:
    """Computes the UTC datetime when a reminder notification should be triggered.
    
    If notification_time is provided (e.g. '09:00'), aligns the notification to the
    user's requested time in the user's timezone.
    If notification_time is None, computes strict timedelta offset from due_date_utc.
    """
    if lead_time_option == "custom":
        if custom_time_utc is None:
            raise ValueError("custom_time_utc is required when lead_time_option is 'custom'")
        return custom_time_utc

    if notification_time is None:
        if lead_time_option == "7_days":
            return due_date_utc - timedelta(days=7)
        if lead_time_option == "3_days":
            return due_date_utc - timedelta(days=3)
        if lead_time_option == "1_day":
            return due_date_utc - timedelta(days=1)
        if lead_time_option == "same_day":
            return due_date_utc
        raise ValueError(f"Unknown lead_time_option: {lead_time_option}")

    try:
        tz = ZoneInfo(user_timezone_str)
    except Exception:
        tz = ZoneInfo("Asia/Kolkata")

    # Convert due_date to user timezone to determine target local calendar date
    local_due = due_date_utc.astimezone(tz)

    try:
        parts = notification_time.split(":")
        h = int(parts[0])
        m = int(parts[1]) if len(parts) > 1 else 0
    except Exception:
        h, m = 9, 0

    if lead_time_option == "7_days":
        target_date = local_due.date() - timedelta(days=7)
    elif lead_time_option == "3_days":
        target_date = local_due.date() - timedelta(days=3)
    elif lead_time_option == "1_day":
        target_date = local_due.date() - timedelta(days=1)
    elif lead_time_option == "same_day":
        target_date = local_due.date()
    else:
        raise ValueError(f"Unknown lead_time_option: {lead_time_option}")

    from datetime import time
    local_dt = datetime.combine(target_date, time(h, m, 0, 0), tzinfo=tz)
    return local_dt.astimezone(UTC)


class ReminderScheduler:
    """Manages reminder persistence, rescheduling, and status modifications."""

    def __init__(self, default_tz: str = "Asia/Kolkata") -> None:
        self.default_tz = default_tz

    def create_reminder(
        self,
        db: Session,
        *,
        user_id: UUID,
        document_id: UUID,
        extracted_item_id: UUID | None = None,
        title: str,
        due_date_utc: datetime,
        lead_time_option: LeadTimeOption = "1_day",
        custom_time_utc: datetime | None = None,
        user_timezone: str | None = None,
        notification_time: str | None = "09:00",
        description: str | None = None,
        action_required: str | None = None,
        allow_past: bool = False,
    ) -> ScheduledReminder:
        """Schedules a new reminder with atomic idempotency and validation."""
        tz_name = user_timezone or self.default_tz
        reminder_time_utc = compute_reminder_time(
            due_date_utc,
            lead_time_option,
            custom_time_utc=custom_time_utc,
            user_timezone_str=tz_name,
            notification_time=notification_time,
        )

        now_utc = datetime.now(UTC)
        if not allow_past and reminder_time_utc <= now_utc:
            raise ValueError(f"Reminder time ({reminder_time_utc.isoformat()}) has already passed.")

        # Build stable idempotency key that strictly fits in VARCHAR(128)
        idempotency_key = _build_idempotency_key(
            user_id, document_id, extracted_item_id, title, lead_time_option, reminder_time_utc
        )

        existing = db.scalar(
            select(ScheduledReminder).where(ScheduledReminder.idempotency_key == idempotency_key)
        )
        if existing:
            return existing

        reminder = ScheduledReminder(
            user_id=user_id,
            document_id=document_id,
            extracted_item_id=extracted_item_id,
            title=title[:255],
            description=description,
            action_required=action_required,
            due_date_utc=due_date_utc,
            reminder_time_utc=reminder_time_utc,
            lead_time_option=lead_time_option,
            timezone=tz_name,
            delivery_status="pending",
            idempotency_key=idempotency_key,
        )
        db.add(reminder)
        db.commit()
        db.refresh(reminder)
        return reminder

    def create_batch_reminders(
        self,
        db: Session,
        *,
        user_id: UUID,
        document_id: UUID,
        extracted_item_id: UUID | None = None,
        title: str,
        due_date_utc: datetime,
        lead_time_options: list[LeadTimeOption],
        custom_time_utc: datetime | None = None,
        user_timezone: str | None = None,
        notification_time: str = "09:00",
        description: str | None = None,
        action_required: str | None = None,
    ) -> tuple[list[ScheduledReminder], list[str]]:
        """Atomically schedules multiple reminders, skipping past timestamps and deduplicating."""
        tz_name = user_timezone or self.default_tz
        now_utc = datetime.now(UTC)
        created: list[ScheduledReminder] = []
        skipped: list[str] = []

        # Deduplicate lead time options while preserving order
        unique_options: list[LeadTimeOption] = []
        for opt in lead_time_options:
            if opt not in unique_options:
                unique_options.append(opt)

        for opt in unique_options:
            try:
                rem_dt = compute_reminder_time(
                    due_date_utc,
                    opt,
                    custom_time_utc=custom_time_utc,
                    user_timezone_str=tz_name,
                    notification_time=notification_time,
                )
            except ValueError as e:
                skipped.append(f"Option '{opt}' invalid: {e}")
                continue

            # Skip options whose reminder timestamp has already passed
            if rem_dt <= now_utc:
                label = opt.replace("_", " ").capitalize()
                skipped.append(f"{label} alert ({rem_dt.strftime('%b %d, %Y %H:%M UTC')}) has already passed and was skipped.")
                continue

            idempotency_key = _build_idempotency_key(
                user_id, document_id, extracted_item_id, title, opt, rem_dt
            )

            existing = db.scalar(
                select(ScheduledReminder).where(ScheduledReminder.idempotency_key == idempotency_key)
            )
            if existing:
                created.append(existing)
                continue

            reminder = ScheduledReminder(
                user_id=user_id,
                document_id=document_id,
                extracted_item_id=extracted_item_id,
                title=title[:255],
                description=description,
                action_required=action_required,
                due_date_utc=due_date_utc,
                reminder_time_utc=rem_dt,
                lead_time_option=opt,
                timezone=tz_name,
                delivery_status="pending",
                idempotency_key=idempotency_key,
            )
            db.add(reminder)
            created.append(reminder)

        db.commit()
        for r in created:
            db.refresh(r)
        return created, skipped

    def reschedule_reminder(
        self,
        db: Session,
        reminder: ScheduledReminder,
        *,
        new_reminder_time_utc: datetime,
        new_due_date_utc: datetime | None = None,
    ) -> ScheduledReminder:
        """Updates the reminder delivery time and resets status to pending."""
        reminder.reminder_time_utc = new_reminder_time_utc
        if new_due_date_utc:
            reminder.due_date_utc = new_due_date_utc
        reminder.delivery_status = "pending"
        reminder.attempt_count = 0
        reminder.next_retry_at = None
        reminder.failure_reason = None
        reminder.sent_at = None
        # Update idempotency key with new slot using deterministic safe SHA-256 hash
        reminder.idempotency_key = _build_idempotency_key(
            reminder.user_id,
            reminder.document_id,
            reminder.extracted_item_id,
            reminder.title,
            "resched",
            new_reminder_time_utc,
        )
        db.commit()
        db.refresh(reminder)
        return reminder

    def dismiss_reminder(self, db: Session, reminder: ScheduledReminder) -> ScheduledReminder:
        """Marks reminder as dismissed so no notifications will be delivered."""
        reminder.delivery_status = "dismissed"
        db.commit()
        db.refresh(reminder)
        return reminder

    def cancel_reminder(self, db: Session, reminder: ScheduledReminder) -> ScheduledReminder:
        """Marks reminder as cancelled."""
        reminder.delivery_status = "cancelled"
        db.commit()
        db.refresh(reminder)
        return reminder
