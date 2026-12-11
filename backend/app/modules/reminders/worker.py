"""Persistent database-backed reminder worker.

Handles atomic job claiming, concurrency protection, idempotency,
bounded retries, overdue catch-up policies, and delivery via Resend.
"""

from __future__ import annotations

import logging
import time
from datetime import UTC, datetime, timedelta
from typing import Callable
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo

from sqlalchemy import or_, select, update
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.db.session import engine
from app.models.document import Document
from app.models.reminder import ScheduledReminder
from app.models.user import User
from app.modules.email_delivery import (
    EmailAmbiguousDelivery,
    EmailPermanentFailure,
    EmailUnavailable,
    send_reminder_email,
)

logger = logging.getLogger(__name__)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class ReminderWorker:
    def __init__(
        self,
        settings: Settings | None = None,
        db_factory: Callable[[], Session] | None = None,
        *,
        worker_id: str | None = None,
        stale_claim_minutes: int = 5,
        overdue_threshold_hours: int = 48,
    ) -> None:
        self.settings = settings or get_settings()
        self.db_factory = db_factory or SessionLocal
        self.worker_id = worker_id or f"worker-{uuid4().hex[:8]}"
        self.stale_claim_minutes = stale_claim_minutes
        self.overdue_threshold_hours = overdue_threshold_hours

    def recover_stale_claims(self, db: Session, now: datetime) -> int:
        """Recovers reminders stuck in 'claimed' status following worker restarts."""
        stale_cutoff = now - timedelta(minutes=self.stale_claim_minutes)
        stale_records = db.scalars(
            select(ScheduledReminder).where(
                ScheduledReminder.delivery_status == "claimed",
                ScheduledReminder.claimed_at < stale_cutoff,
            )
        ).all()
        for rem in stale_records:
            rem.delivery_status = "pending"
            rem.claim_token = None
            rem.claimed_at = None
        if stale_records:
            db.commit()
            logger.info("Recovered %d stale reminder claims.", len(stale_records))
        return len(stale_records)

    def claim_pending_reminders(
        self, db: Session, now: datetime, batch_size: int = 20
    ) -> list[ScheduledReminder]:
        """Atomically claims ready pending/retryable reminders."""
        # Find candidates ready for dispatch
        stmt = (
            select(ScheduledReminder)
            .where(
                ScheduledReminder.delivery_status.in_(["pending", "failed"]),
                ScheduledReminder.attempt_count < ScheduledReminder.max_attempts,
                ScheduledReminder.reminder_time_utc <= now,
                or_(
                    ScheduledReminder.next_retry_at.is_(None),
                    ScheduledReminder.next_retry_at <= now,
                ),
            )
            .order_by(ScheduledReminder.reminder_time_utc)
            .limit(batch_size)
        )
        candidates = db.scalars(stmt).all()
        if not candidates:
            return []

        claimed_ids = [c.id for c in candidates]
        claim_token = f"{self.worker_id}:{uuid4().hex[:6]}"

        # Claim them atomically
        db.execute(
            update(ScheduledReminder)
            .where(ScheduledReminder.id.in_(claimed_ids))
            .values(
                delivery_status="claimed",
                claim_token=claim_token,
                claimed_at=now,
            )
        )
        db.commit()

        # Re-fetch claimed items
        return db.scalars(
            select(ScheduledReminder).where(ScheduledReminder.claim_token == claim_token)
        ).all()

    def process_reminder(self, db: Session, reminder: ScheduledReminder, now: datetime) -> bool:
        """Executes delivery for one claimed reminder and records outcome."""
        user = db.get(User, reminder.user_id)
        document = db.get(Document, reminder.document_id)

        if not user or not user.is_active:
            reminder.delivery_status = "failed"
            reminder.failure_reason = "User account not found or inactive."
            db.commit()
            return False

        doc_name = document.original_filename if document else "Document"

        provider = (self.settings.email_provider or "resend").lower()

        # Check overdue catch-up policy
        overdue_limit = now - timedelta(hours=self.overdue_threshold_hours)
        rem_time = (
            reminder.reminder_time_utc
            if reminder.reminder_time_utc.tzinfo
            else reminder.reminder_time_utc.replace(tzinfo=UTC)
        )
        if rem_time < overdue_limit:
            reminder.delivery_status = "failed"
            reminder.failure_reason = (
                f"Missed delivery window: overdue by more than {self.overdue_threshold_hours}h."
            )
            db.commit()
            return False

        # Guard against retrying after Resend's 24-hour idempotency retention window
        # (Resend-specific; Google Apps Script uses persistent delivery_id & ambiguous-state tracking)
        if provider == "resend" and reminder.attempt_count > 0 and reminder.claimed_at:
            claimed_at_utc = (
                reminder.claimed_at
                if reminder.claimed_at.tzinfo
                else reminder.claimed_at.replace(tzinfo=UTC)
            )
            if now - claimed_at_utc > timedelta(hours=24):
                reminder.delivery_status = "failed"
                reminder.failure_reason = "Expired: exceeded 24-hour delivery idempotency window."
                db.commit()
                return False

        # Format readable due date string in user's timezone
        try:
            tz = ZoneInfo(reminder.timezone)
        except Exception:
            tz = ZoneInfo("Asia/Kolkata")
        local_due = reminder.due_date_utc.astimezone(tz)
        due_str = local_due.strftime("%b %d, %Y at %I:%M %p %Z")

        reminder.attempt_count += 1
        try:
            delivery_result = send_reminder_email(
                self.settings,
                user.email,
                title=reminder.title,
                due_date_str=due_str,
                document_name=doc_name,
                action_required=reminder.action_required,
                dashboard_url=f"{self.settings.frontend_origin}/app/reminders",
                idempotency_key=reminder.idempotency_key,
            )
            reminder.delivery_status = "sent"
            reminder.sent_at = now
            reminder.failure_reason = None
            db.commit()
            logger.info(
                "Reminder %s processed via provider=%s status=%s confirmed_inbox_delivery=%s",
                reminder.id,
                provider,
                delivery_result.get("status", "sent"),
                delivery_result.get("confirmed_inbox_delivery", True),
            )
            return True
        except EmailAmbiguousDelivery as exc:
            # Uncertain outcome: block automatic retries to avoid duplicate emails
            reminder.delivery_status = "failed"
            reminder.failure_reason = f"Ambiguous delivery (resend blocked): {str(exc)[:210]}"
            db.commit()
            return False
        except EmailPermanentFailure as exc:
            # Non-retryable rejection (e.g. invalid signature/schema/recipient)
            reminder.delivery_status = "failed"
            reminder.failure_reason = f"Permanent rejection: {str(exc)[:225]}"
            db.commit()
            return False
        except EmailUnavailable as exc:
            # Transient delivery failure: retry if attempts remaining
            err_msg = str(exc)[:250]
            if reminder.attempt_count < reminder.max_attempts:
                # Exponential backoff: 1m, 3m, 9m
                delay_sec = 60 * (3 ** (reminder.attempt_count - 1))
                reminder.delivery_status = "pending"
                reminder.next_retry_at = now + timedelta(seconds=delay_sec)
                reminder.failure_reason = f"Transient error: {err_msg}"
            else:
                reminder.delivery_status = "failed"
                reminder.failure_reason = f"Max attempts reached: {err_msg}"
            db.commit()
            return False
        except Exception as exc:
            # Permanent error
            reminder.delivery_status = "failed"
            reminder.failure_reason = f"Unexpected failure: {str(exc)[:240]}"
            db.commit()
            return False

    def run_once(self, now_utc: datetime | None = None) -> int:
        """Executes one round of recovery, claiming, and dispatching.

        Returns the number of reminders successfully processed.
        """
        now = now_utc or datetime.now(UTC)
        db = self.db_factory()
        try:
            self.recover_stale_claims(db, now)
            claimed = self.claim_pending_reminders(db, now)
            count = 0
            for rem in claimed:
                success = self.process_reminder(db, rem, now)
                if success:
                    count += 1
            return count
        finally:
            db.close()

    def start_loop(self, poll_interval_seconds: float = 10.0, stop_event: Any | None = None) -> None:
        """Runs the continuous scheduler loop."""
        logger.info("Starting ReminderWorker [%s] (interval=%ss)...", self.worker_id, poll_interval_seconds)
        while stop_event is None or not stop_event.is_set():
            try:
                self.run_once()
            except Exception as e:
                logger.error("ReminderWorker iteration error: %s", e)
            if stop_event and stop_event.wait(poll_interval_seconds):
                break
            time.sleep(poll_interval_seconds)


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    worker = ReminderWorker()
    try:
        worker.start_loop(poll_interval_seconds=10.0)
    except KeyboardInterrupt:
        logger.info("ReminderWorker stopped by user.")
        sys.exit(0)
