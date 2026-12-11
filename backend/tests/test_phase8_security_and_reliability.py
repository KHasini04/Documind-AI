"""Phase 8.2 & 8.3 Security, Reliability, and Provider-Idempotency Tests.

Tests:
1. Resend email delivery includes Idempotency-Key header when provided.
2. Different reminders generate distinct Idempotency-Keys.
3. 24-hour idempotency window expiration stops blind retries.
4. Reminder rescheduling updates idempotency key with deterministic SHA-256 hash <= 128 chars.
5. Allowed origins configuration parses comma-separated lists and enforces CORS / verify_origin safely.
6. verify_origin allows authorized production origins and blocks unauthorized origins.
"""

from datetime import UTC, datetime, timedelta
from unittest.mock import MagicMock, patch
from uuid import uuid4

import pytest
from fastapi import HTTPException, Request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.v1.routes.auth import verify_origin
from app.core.config import Settings
from app.db.base import Base
from app.models import Document, ScheduledReminder, User
from app.modules.email_delivery import send_reminder_email
from app.modules.reminders.scheduler import ReminderScheduler, _build_idempotency_key
from app.modules.reminders.worker import ReminderWorker


@pytest.fixture
def local_session():
    """Isolated in-memory SQLite session with all tables created."""
    engine = create_engine(
        "sqlite://",
        poolclass=StaticPool,
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    session = Session()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def test_user(local_session):
    user = User(
        id=uuid4(),
        email="test_user@example.com",
        password_hash="hashed_pw",
        full_name="Phase8 User",
        is_active=True,
    )
    local_session.add(user)
    local_session.commit()
    return user


@pytest.fixture
def test_doc(local_session, test_user):
    doc = Document(
        id=uuid4(),
        user_id=test_user.id,
        original_filename="Phase8_Doc.pdf",
        storage_key="test/phase8.pdf",
        file_size_bytes=1000,
        mime_type="application/pdf",
        file_extension="pdf",
        processing_status="completed",
    )
    local_session.add(doc)
    local_session.commit()
    return doc


def test_send_reminder_email_includes_idempotency_key_in_headers():
    """Verifies that send_reminder_email passes Idempotency-Key to Resend API when provided."""
    settings = Settings(
        app_env="production",
        resend_api_key="re_mock_test_key_123456789012345",
        email_from="onboarding@resend.dev",
        password_reset_url="https://app.documind.ai/reset-password",
        frontend_origin="https://app.documind.ai",
    )

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.read.return_value = b'{"id": "msg_resend_12345"}'
        mock_opener.return_value.open.return_value.__enter__.return_value = mock_response

        # Call with idempotency_key
        result = send_reminder_email(
            settings,
            "user@example.com",
            title="Registration Deadline",
            due_date_str="Dec 15, 2026",
            document_name="Exam Notification",
            idempotency_key="rem:sha256_mock_idempotency_key",
        )

        assert result["status"] == "sent"
        assert result["id"] == "msg_resend_12345"

        # Check request headers passed to urlopen
        called_request = mock_opener.return_value.open.call_args[0][0]
        assert called_request.headers["Idempotency-key"] == "rem:sha256_mock_idempotency_key"
        assert called_request.headers["Content-type"] == "application/json"


def test_distinct_reminders_have_distinct_idempotency_keys():
    """Verifies that distinct reminders or distinct trigger slots produce distinct SHA-256 keys."""
    user1 = uuid4()
    doc1 = uuid4()
    dt1 = datetime(2026, 12, 8, 3, 30, tzinfo=UTC)
    dt2 = datetime(2026, 12, 12, 3, 30, tzinfo=UTC)

    key_7d = _build_idempotency_key(user1, doc1, None, "Exam Deadline", "7_days", dt1)
    key_3d = _build_idempotency_key(user1, doc1, None, "Exam Deadline", "3_days", dt2)

    assert key_7d != key_3d
    assert len(key_7d) <= 128
    assert len(key_3d) <= 128
    assert key_7d.startswith("rem:")
    assert key_3d.startswith("rem:")


def test_reschedule_updates_idempotency_key_with_safe_hash(local_session, test_user, test_doc):
    """Verifies that rescheduling updates idempotency key using SHA-256 format strictly <= 128 chars."""
    scheduler = ReminderScheduler()
    due_utc = datetime(2027, 6, 1, 10, 0, tzinfo=UTC)
    reminder = scheduler.create_reminder(
        local_session,
        user_id=test_user.id,
        document_id=test_doc.id,
        title="Project Submission",
        due_date_utc=due_utc,
        lead_time_option="1_day",
    )
    old_key = reminder.idempotency_key

    # Reschedule to a new future date
    new_time = datetime(2027, 5, 31, 15, 0, tzinfo=UTC)
    rescheduled = scheduler.reschedule_reminder(
        local_session, reminder, new_reminder_time_utc=new_time
    )

    tz_aware_rescheduled = (
        rescheduled.reminder_time_utc
        if rescheduled.reminder_time_utc.tzinfo
        else rescheduled.reminder_time_utc.replace(tzinfo=UTC)
    )
    assert tz_aware_rescheduled == new_time
    assert rescheduled.idempotency_key != old_key
    assert len(rescheduled.idempotency_key) <= 128
    assert rescheduled.idempotency_key.startswith("rem:")


def test_worker_24_hour_idempotency_expiration_guard(local_session, test_user, test_doc):
    """Verifies that attempts older than 24 hours are aborted rather than blindly retried."""
    now = datetime(2026, 5, 25, 12, 0, tzinfo=UTC)
    initial_claim_time = now - timedelta(hours=25)  # 25 hours ago

    reminder = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_doc.id,
        title="Expired Retention Reminder",
        due_date_utc=now + timedelta(days=2),
        reminder_time_utc=now - timedelta(hours=2),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        attempt_count=1,
        claimed_at=initial_claim_time,
        idempotency_key="expired-retention-test-key",
    )
    local_session.add(reminder)
    local_session.commit()

    worker = ReminderWorker(settings=Settings(email_provider="resend"))
    success = worker.process_reminder(local_session, reminder, now)

    assert success is False
    assert reminder.delivery_status == "failed"
    assert "24-hour delivery idempotency window" in (reminder.failure_reason or "")


def test_cors_and_allowed_origins_configuration():
    """Verifies that allowed_origins property handles comma-separated list of production origins."""
    settings = Settings(
        frontend_origin="http://localhost:5173",
        allowed_origins="https://documind.vercel.app, https://preview.documind.ai/",
    )

    origins = settings.cors_origins
    assert "http://localhost:5173" in origins
    assert "https://documind.vercel.app" in origins
    assert "https://preview.documind.ai" in origins
    # Trailing slash stripped
    assert not any(o.endswith("/") for o in origins)


def test_verify_origin_enforces_allowed_origins():
    """Verifies verify_origin allows authorized production origins and blocks unauthorized origins."""
    settings = Settings(
        frontend_origin="http://localhost:5173",
        allowed_origins="https://documind.vercel.app",
    )

    # 1. Allowed primary origin
    req_allowed_1 = MagicMock(spec=Request)
    req_allowed_1.headers.get.return_value = "http://localhost:5173"
    verify_origin(req_allowed_1, settings)  # Does not raise

    # 2. Allowed secondary origin
    req_allowed_2 = MagicMock(spec=Request)
    req_allowed_2.headers.get.return_value = "https://documind.vercel.app"
    verify_origin(req_allowed_2, settings)  # Does not raise

    # 3. Blocked malicious origin
    req_blocked = MagicMock(spec=Request)
    req_blocked.headers.get.return_value = "https://evil-attacker.com"
    with pytest.raises(HTTPException) as exc_info:
        verify_origin(req_blocked, settings)
    assert exc_info.value.status_code == 403
