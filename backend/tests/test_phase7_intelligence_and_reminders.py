"""Deterministic unit and integration tests for Phase 7 Document Intelligence and Reminders.

Covers:
- Explicit and relative date extraction
- Ambiguous dates & confirmation requirements
- Deadline vs ordinary date vs event classification
- Multilingual extraction (English, Telugu, Hindi)
- Multiple reminders per deadline
- Timezone conversions (Asia/Kolkata to UTC)
- Persistent scheduler atomic job claiming
- Duplicate delivery prevention
- Restart recovery
- Email failure and bounded retry handling
- Overdue catch-up policy
- Authorization & cross-user isolation
"""

from datetime import UTC, datetime, timedelta
from uuid import uuid4
from zoneinfo import ZoneInfo

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import Settings
from app.db.base import Base
from app.models import (
    Document,
    DocumentChunk,
    ExtractedItem,
    ScheduledReminder,
    User,
)
from app.modules.email_delivery import MOCK_EMAIL_INBOX, EmailUnavailable
from app.modules.intelligence.extraction import (
    DocumentIntelligenceService,
    extract_document_intelligence,
)
from app.modules.rag.generation import MockGenerationProvider
from app.modules.reminders.scheduler import (
    ReminderScheduler,
    compute_reminder_time,
)
from app.modules.reminders.worker import ReminderWorker


@pytest.fixture
def db_session():
    """In-memory SQLite session with all tables created."""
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
def test_user(db_session):
    user = User(
        id=uuid4(),
        email="student@example.com",
        password_hash="hashed_pw",
        full_name="Hasini K",
        is_active=True,
    )
    db_session.add(user)
    db_session.commit()
    return user


@pytest.fixture
def other_user(db_session):
    user = User(
        id=uuid4(),
        email="other@example.com",
        password_hash="hashed_pw",
        full_name="Other User",
        is_active=True,
    )
    db_session.add(user)
    db_session.commit()
    return user


@pytest.fixture
def test_document(db_session, test_user):
    doc = Document(
        id=uuid4(),
        user_id=test_user.id,
        original_filename="Case_Study_Report.pdf",
        storage_key="test/case_study.pdf",
        file_size_bytes=1024,
        mime_type="application/pdf",
        file_extension="pdf",
        processing_status="completed",
    )
    db_session.add(doc)
    db_session.commit()
    return doc


def test_deadline_vs_ordinary_date_vs_event_classification(db_session, test_user, test_document):
    """Verifies that explicit deadlines, historical dates, and scheduled events are classified accurately."""
    chunks = [
        DocumentChunk(
            id="c" + "1" * 63,
            document_id=test_document.id,
            pipeline_version="v1",
            ordinal=0,
            text=(
                "Department was founded in 1995. The Annual Engineering Symposium is scheduled for June 12, 2026. "
                "Final project submission deadline: May 28, 2026 before 5:00 PM."
            ),
        )
    ]
    db_session.add_all(chunks)
    db_session.commit()

    service = DocumentIntelligenceService(MockGenerationProvider())
    items = service.extract_from_document(db_session, test_document, test_user.id)

    types = {it.item_type for it in items}
    assert "deadline" in types
    assert "date" in types
    assert "event" in types

    deadline_item = next(it for it in items if it.item_type == "deadline")
    assert "May 28, 2026" in (deadline_item.raw_date_str or "")
    assert deadline_item.normalized_date is not None
    assert not deadline_item.is_ambiguous
    assert not deadline_item.requires_confirmation

    date_item = next(it for it in items if it.item_type == "date")
    assert "1995" in (date_item.raw_date_str or "")


def test_relative_date_requires_confirmation(db_session, test_user, test_document):
    """Verifies that relative dates without an explicit baseline date in the document are flagged as ambiguous."""
    chunks = [
        DocumentChunk(
            id="c" + "2" * 63,
            document_id=test_document.id,
            pipeline_version="v1",
            ordinal=0,
            text="The team must submit the compliance report within 14 days.",
        )
    ]
    db_session.add_all(chunks)
    db_session.commit()

    service = DocumentIntelligenceService(MockGenerationProvider())
    items = service.extract_from_document(db_session, test_document, test_user.id)

    assert len(items) >= 1
    rel_item = next(it for it in items if "within 14 days" in (it.raw_date_str or "").lower())
    assert rel_item.is_ambiguous is True
    assert rel_item.requires_confirmation is True
    assert "relative date" in (rel_item.ambiguity_reason or "").lower()
    assert rel_item.is_confirmed is False


def test_ambiguous_numeric_date_format():
    """Verifies that ambiguous numeric date formats (e.g. 04/05/2026) are detected and flagged."""
    service = DocumentIntelligenceService(MockGenerationProvider())
    dt_utc, has_time, is_amb, req_conf, reason = service.parse_and_normalize_date(
        "04/05/2026", None, timezone_str="Asia/Kolkata"
    )
    assert dt_utc is not None
    assert is_amb is True
    assert req_conf is True
    assert "ambiguous date format" in (reason or "").lower()


def test_multilingual_extraction_telugu_and_hindi(db_session, test_user, test_document):
    """Verifies multilingual deadline extraction for Telugu and Hindi documents."""
    chunks = [
        DocumentChunk(
            id="c" + "3" * 63,
            document_id=test_document.id,
            pipeline_version="v1",
            ordinal=0,
            text="దరఖాస్తు సమర్పించడానికి ఆఖరి తేదీ: మే 28, 2026. రైతులకు సబ్సిడీ అందుతుంది.",
        ),
        DocumentChunk(
            id="c" + "4" * 63,
            document_id=test_document.id,
            pipeline_version="v1",
            ordinal=1,
            text="परियोजना प्रस्ताव जमा करने की अंतिम तिथि: 15 अगस्त 2026 निर्धारित की गई है।",
        ),
    ]
    db_session.add_all(chunks)
    db_session.commit()

    service = DocumentIntelligenceService(MockGenerationProvider())
    items = service.extract_from_document(db_session, test_document, test_user.id)

    telugu_item = next((it for it in items if "ఆఖరి తేదీ" in it.title or "మే 28" in (it.raw_date_str or "")), None)
    assert telugu_item is not None
    assert telugu_item.item_type == "deadline"

    hindi_item = next((it for it in items if "अंतिम तिथि" in it.title or "15 अगस्त" in (it.raw_date_str or "")), None)
    assert hindi_item is not None
    assert hindi_item.item_type == "deadline"


def test_multiple_reminders_per_deadline_and_lead_times(db_session, test_user, test_document):
    """Verifies that multiple reminders (7 days, 1 day, same day) can be scheduled for one deadline."""
    due_utc = datetime(2027, 5, 28, 12, 30, tzinfo=UTC)

    # 1. Compute lead times (with notification_time=None for strict delta)
    time_7d = compute_reminder_time(due_utc, "7_days", notification_time=None)
    time_1d = compute_reminder_time(due_utc, "1_day", notification_time=None)
    time_same = compute_reminder_time(due_utc, "same_day", user_timezone_str="Asia/Kolkata", notification_time=None)

    assert time_7d == due_utc - timedelta(days=7)
    assert time_1d == due_utc - timedelta(days=1)
    assert time_same <= due_utc

    # 2. Schedule multiple reminders for one deadline
    scheduler = ReminderScheduler()
    r1 = scheduler.create_reminder(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Project Submission - 7 Days Notice",
        due_date_utc=due_utc,
        lead_time_option="7_days",
    )
    r2 = scheduler.create_reminder(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Project Submission - 1 Day Notice",
        due_date_utc=due_utc,
        lead_time_option="1_day",
    )

    assert r1.id != r2.id
    assert r1.reminder_time_utc != r2.reminder_time_utc

    # 3. Idempotency check: creating the exact same reminder again returns the existing record
    r1_duplicate = scheduler.create_reminder(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Project Submission - 7 Days Notice",
        due_date_utc=due_utc,
        lead_time_option="7_days",
    )
    assert r1_duplicate.id == r1.id


def test_atomic_job_claiming_and_duplicate_delivery_prevention(db_session, test_user, test_document):
    """Verifies atomic job claiming prevents duplicate claims across workers."""
    now = datetime(2026, 5, 20, 10, 0, tzinfo=UTC)
    due = datetime(2026, 5, 21, 10, 0, tzinfo=UTC)

    # Reminder ready for delivery
    scheduler = ReminderScheduler()
    r = scheduler.create_reminder(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Immediate Task",
        due_date_utc=due,
        lead_time_option="1_day",
        allow_past=True,
    )
    # Ensure reminder_time_utc <= now
    r.reminder_time_utc = now - timedelta(minutes=5)
    db_session.commit()

    worker1 = ReminderWorker(worker_id="worker-alpha")
    worker2 = ReminderWorker(worker_id="worker-beta")

    # Worker 1 claims
    claimed1 = worker1.claim_pending_reminders(db_session, now)
    assert len(claimed1) == 1
    assert claimed1[0].delivery_status == "claimed"
    assert claimed1[0].claim_token.startswith("worker-alpha")

    # Worker 2 attempts to claim concurrently -> receives 0 (already claimed)
    claimed2 = worker2.claim_pending_reminders(db_session, now)
    assert len(claimed2) == 0


def test_restart_recovery_of_stale_claims(db_session, test_user, test_document):
    """Verifies that reminders stuck in 'claimed' status after a crash/restart are recovered."""
    now = datetime(2026, 5, 20, 10, 0, tzinfo=UTC)
    stale_time = now - timedelta(minutes=15)

    reminder = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_document.id,
        title="Crashed Job",
        due_date_utc=now + timedelta(days=1),
        reminder_time_utc=stale_time,
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        claim_token="old-worker-crashed",
        claimed_at=stale_time,
        idempotency_key="stale-test-key-1",
    )
    db_session.add(reminder)
    db_session.commit()

    worker = ReminderWorker(stale_claim_minutes=5)
    recovered_count = worker.recover_stale_claims(db_session, now)
    assert recovered_count == 1

    db_session.refresh(reminder)
    assert reminder.delivery_status == "pending"
    assert reminder.claim_token is None
    assert reminder.claimed_at is None


def test_email_failure_and_bounded_retry_handling(db_session, test_user, test_document, monkeypatch):
    """Verifies bounded exponential retries on transient email failures."""
    now = datetime(2026, 5, 20, 10, 0, tzinfo=UTC)
    reminder = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_document.id,
        title="Retry Test",
        due_date_utc=now + timedelta(days=1),
        reminder_time_utc=now - timedelta(minutes=1),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        max_attempts=3,
        idempotency_key="retry-test-key-1",
    )
    db_session.add(reminder)
    db_session.commit()

    # Simulate email failure
    def mock_send_fail(*args, **kwargs):
        raise EmailUnavailable("Resend API 429 rate limit")

    monkeypatch.setattr("app.modules.reminders.worker.send_reminder_email", mock_send_fail)

    worker = ReminderWorker()

    # Attempt 1: Transient failure -> status remains pending with next_retry_at scheduled
    success = worker.process_reminder(db_session, reminder, now)
    assert success is False
    assert reminder.attempt_count == 1
    assert reminder.delivery_status == "pending"
    assert reminder.next_retry_at is not None
    assert reminder.next_retry_at > now
    assert "Resend API 429" in (reminder.failure_reason or "")

    # Advance to attempt 3 (max attempts reached)
    reminder.attempt_count = 2
    reminder.delivery_status = "claimed"
    db_session.commit()

    success3 = worker.process_reminder(db_session, reminder, now)
    assert success3 is False
    assert reminder.attempt_count == 3
    assert reminder.delivery_status == "failed"
    assert "Max attempts reached" in (reminder.failure_reason or "")


def test_successful_mock_email_delivery(db_session, test_user, test_document):
    """Verifies successful delivery updates status to sent and records timestamp."""
    now = datetime(2026, 5, 20, 10, 0, tzinfo=UTC)
    reminder = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_document.id,
        title="Delivery Success Test",
        due_date_utc=now + timedelta(days=1),
        reminder_time_utc=now - timedelta(minutes=1),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        idempotency_key="delivery-success-key",
    )
    db_session.add(reminder)
    db_session.commit()

    initial_inbox_len = len(MOCK_EMAIL_INBOX)
    settings = Settings(app_env="test")
    worker = ReminderWorker(settings=settings)

    success = worker.process_reminder(db_session, reminder, now)
    assert success is True
    assert reminder.delivery_status == "sent"
    assert reminder.sent_at == now
    assert reminder.failure_reason is None
    assert len(MOCK_EMAIL_INBOX) == initial_inbox_len + 1
    assert MOCK_EMAIL_INBOX[-1]["recipient"] == test_user.email
    assert MOCK_EMAIL_INBOX[-1]["status"] == "mock_delivered"


def test_overdue_catch_up_policy(db_session, test_user, test_document):
    """Verifies that reminders overdue by more than 48h are marked failed, while recent ones are delivered."""
    now = datetime(2026, 5, 20, 10, 0, tzinfo=UTC)
    settings = Settings(app_env="test")
    worker = ReminderWorker(settings=settings, overdue_threshold_hours=48)

    # 1. Moderately overdue (2 hours past scheduled time) -> delivered successfully
    recent_overdue = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_document.id,
        title="Recent Overdue Alert",
        due_date_utc=now + timedelta(days=1),
        reminder_time_utc=now - timedelta(hours=2),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        idempotency_key="recent-overdue-key",
    )
    db_session.add(recent_overdue)
    db_session.commit()

    success_recent = worker.process_reminder(db_session, recent_overdue, now)
    assert success_recent is True
    assert recent_overdue.delivery_status == "sent"

    # 2. Severely overdue (50 hours past scheduled time) -> marked failed
    stale_overdue = ScheduledReminder(
        user_id=test_user.id,
        document_id=test_document.id,
        title="Severely Overdue Alert",
        due_date_utc=now - timedelta(hours=2),
        reminder_time_utc=now - timedelta(hours=50),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        idempotency_key="stale-overdue-key",
    )
    db_session.add(stale_overdue)
    db_session.commit()

    success_stale = worker.process_reminder(db_session, stale_overdue, now)
    assert success_stale is False
    assert stale_overdue.delivery_status == "failed"
    assert "Missed delivery window" in (stale_overdue.failure_reason or "")


def test_cross_user_isolation(db_session, test_user, other_user, test_document):
    """Verifies strict cross-user isolation on reminders and intelligence items."""
    other_doc = Document(
        id=uuid4(),
        user_id=other_user.id,
        original_filename="Other_Document.pdf",
        storage_key="test/other.pdf",
        file_size_bytes=500,
        mime_type="application/pdf",
        file_extension="pdf",
        processing_status="completed",
    )
    db_session.add(other_doc)
    db_session.commit()

    scheduler = ReminderScheduler()
    r = scheduler.create_reminder(
        db_session,
        user_id=other_user.id,
        document_id=other_doc.id,
        title="Other User Secret Deadline",
        due_date_utc=datetime(2027, 6, 1, 10, 0, tzinfo=UTC),
    )

    # Querying reminders for test_user should not include other_user's reminder
    user_reminders = db_session.scalars(
        select(ScheduledReminder).where(ScheduledReminder.user_id == test_user.id)
    ).all()
    assert r.id not in [item.id for item in user_reminders]


def test_llm_batch_extraction_document_chunk_has_no_attribute_page_number_regression(test_document):
    """Regression test: verifies _llm_batch_extraction does not throw AttributeError on DocumentChunk."""
    from unittest.mock import MagicMock
    chunk = DocumentChunk(
        id="c" + "9" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text="Students must complete examination registration by December 15, 2026.",
    )
    # Ensure chunk object truly does NOT have page_number attribute
    assert not hasattr(chunk, "page_number")

    mock_llm_response = """```json
[
  {
    "item_type": "deadline",
    "title": "Examination Registration Deadline",
    "description": "Complete registration on portal",
    "raw_date_str": "December 15, 2026",
    "normalized_iso_date": "2026-12-15",
    "has_explicit_time": false,
    "action_required": "Complete registration",
    "entities": [],
    "is_ambiguous": false,
    "requires_confirmation": false,
    "ambiguity_reason": null,
    "passage_index": 1,
    "supporting_quote": "Students must complete examination registration by December 15, 2026."
  }
]
```"""
    provider = MagicMock()
    provider.generate_grounded_answer.return_value = mock_llm_response

    service = DocumentIntelligenceService(provider)
    # This must NOT raise AttributeError: 'DocumentChunk' object has no attribute 'page_number'
    results = service._llm_batch_extraction([chunk])
    assert len(results) == 1
    assert results[0].item_type == "deadline"
    assert results[0].raw_date_str == "December 15, 2026"


def test_llm_batch_extraction_handles_dict_wrapper_and_empty_fallback(test_document):
    """Verifies that dict-wrapped JSON response or empty LLM output falls back to heuristic extraction."""
    from unittest.mock import MagicMock
    chunk = DocumentChunk(
        id="c" + "8" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text="The examination fee must be paid by December 18, 2026.",
    )

    # 1. Dict with "items" wrapper
    provider = MagicMock()
    provider.generate_grounded_answer.return_value = '{"items": [{"item_type": "deadline", "title": "Fee Payment", "raw_date_str": "December 18, 2026", "passage_index": 1, "supporting_quote": "paid by December 18, 2026."}]}'
    service = DocumentIntelligenceService(provider)
    res1 = service._llm_batch_extraction([chunk])
    assert len(res1) == 1
    assert res1[0].title == "Fee Payment"

    # 2. Empty LLM output triggers heuristic fallback
    provider_empty = MagicMock()
    provider_empty.generate_grounded_answer.return_value = "I found nothing."
    service_empty = DocumentIntelligenceService(provider_empty)
    res2 = service_empty._llm_batch_extraction([chunk])
    assert len(res2) >= 1
    assert any("December 18, 2026" in (it.raw_date_str or "") for it in res2)
    assert res2.extraction_method == "heuristic_fallback"


def test_exam_notification_obligation_deadlines_classified_as_deadline(
    db_session, test_user, test_document
):
    """Regression test ensuring mandatory obligations ('must ... by') are classified as DEADLINE not DATE.
    
    Also tests:
    - Commencement of exams is classified as EVENT
    - Non-actionable circular date is classified as DATE
    - Action item without date is classified as ACTION_ITEM
    - Department name is classified as ENTITY
    - Set reminder eligibility for deadlines, events, and dates
    """
    exam_text = (
        "COLLEGE EXAMINATION NOTIFICATION\n\n"
        "Issued on November 29, 2026.\n\n"
        "Students must complete examination registration by December 15, 2026.\n\n"
        "The examination fee must be paid by December 18, 2026.\n\n"
        "Semester examinations will commence on January 5, 2027.\n\n"
        "Students must collect their hall tickets from the Examination Department."
    )
    chunk = DocumentChunk(
        id="c" + "9" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text=exam_text,
    )
    db_session.add(chunk)
    db_session.commit()

    service = DocumentIntelligenceService(MockGenerationProvider())
    items = service.extract_from_document(db_session, test_document, test_user.id)

    # Check extraction provenance
    assert items.extraction_method == "mock"
    assert items.extraction_notes is not None

    by_type = {}
    for it in items:
        by_type.setdefault(it.item_type, []).append(it)

    # 1. Deadlines
    assert "deadline" in by_type
    deadlines = by_type["deadline"]
    assert len(deadlines) >= 2
    deadline_titles = [d.title for d in deadlines]
    assert any("registration" in t.lower() for t in deadline_titles)
    assert any("fee" in t.lower() for t in deadline_titles)
    # Check normalized date
    reg_deadline = next(d for d in deadlines if "registration" in d.title.lower())
    assert "December 15, 2026" in (reg_deadline.raw_date_str or "")
    assert reg_deadline.normalized_date is not None
    fee_deadline = next(d for d in deadlines if "fee" in d.title.lower())
    assert "December 18, 2026" in (fee_deadline.raw_date_str or "")
    assert fee_deadline.normalized_date is not None

    # 2. Events
    assert "event" in by_type
    events = by_type["event"]
    assert len(events) >= 1
    assert any("January 5, 2027" in (e.raw_date_str or "") for e in events)

    # 3. Dates
    assert "date" in by_type
    dates = by_type["date"]
    assert any("November 29, 2026" in (d.raw_date_str or "") for d in dates)

    # 4. Action items
    assert "action_item" in by_type
    actions = by_type["action_item"]
    assert any("hall tickets" in a.title.lower() for a in actions)

    # 5. Entity
    assert "entity" in by_type
    entities = by_type["entity"]
    assert any("Examination Department" in e.title for e in entities)


def test_llm_date_reconciliation_to_deadline(test_document):
    """Verifies that if an LLM labels a mandatory cutoff obligation as 'date',
    the service automatically reconciles it to 'deadline'."""
    from unittest.mock import MagicMock
    chunk = DocumentChunk(
        id="c" + "a" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text="Students must complete examination registration by December 15, 2026.",
    )

    provider = MagicMock()
    # LLM mistakenly labeled it as "date"
    provider.generate_grounded_answer.return_value = (
        '[{"item_type": "date", "title": "Registration", "description": "Students must complete examination registration by December 15, 2026.", "raw_date_str": "December 15, 2026", "passage_index": 1, "supporting_quote": "registration by December 15, 2026."}]'
    )
    service = DocumentIntelligenceService(provider)
    results = service._llm_batch_extraction([chunk])
    assert len(results) == 1
    # Reconciliation must promote it to deadline
    assert results[0].item_type == "deadline"
    assert results.extraction_method == "gemini"


def test_llm_distinguishes_clean_empty_from_error(test_document):
    """Verifies that clean empty JSON '[]' from LLM is preserved as gemini empty extraction,
    whereas LLM generation errors trigger heuristic fallback."""
    from unittest.mock import MagicMock
    chunk = DocumentChunk(
        id="c" + "b" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text="The examination fee must be paid by December 18, 2026.",
    )

    # 1. Clean valid empty response
    provider_clean = MagicMock()
    provider_clean.generate_grounded_answer.return_value = "[]"
    service_clean = DocumentIntelligenceService(provider_clean)
    res_clean = service_clean._llm_batch_extraction([chunk])
    assert len(res_clean) == 0
    assert res_clean.extraction_method == "gemini"
    assert "successfully" in (res_clean.extraction_notes or "").lower()

    # 2. Generation error triggers fallback
    provider_err = MagicMock()
    provider_err.generate_grounded_answer.side_effect = RuntimeError("Quota exhausted or API timeout")
    service_err = DocumentIntelligenceService(provider_err)
    res_err = service_err._llm_batch_extraction([chunk])
    assert len(res_err) >= 1
    assert res_err.extraction_method == "heuristic_fallback"
    assert "Quota exhausted" in (res_err.extraction_notes or "")


def test_gemini_variant_json_keys_normalization(test_document):
    """Regression test ensuring that when Gemini outputs variant JSON keys (category instead of
    item_type, action instead of action_required, uncertain instead of is_ambiguous),
    RawIntelligenceItem normalizes and validates them without failing into heuristic fallback."""
    from unittest.mock import MagicMock
    chunk = DocumentChunk(
        id="c" + "c" * 63,
        document_id=test_document.id,
        pipeline_version="v1",
        ordinal=0,
        text="The examination fee must be paid by December 18, 2026.",
    )

    gemini_json_output = """```json
[
  {
    "category": "deadline",
    "title": "Examination Fee Payment",
    "description": "The examination fee must be paid by December 18, 2026.",
    "normalized_iso_date": "2026-12-18",
    "time": null,
    "action": "Pay examination fee",
    "entities": [{"name": "Examination Department", "role": "department"}],
    "uncertain": false,
    "uncertainty_reason": null,
    "passage_index": 1,
    "supporting_quote": "The examination fee must be paid by December 18, 2026."
  },
  {
    "category": "date",
    "title": "Notification Issuance Date",
    "description": "Issued on November 29, 2026.",
    "normalized_iso_date": "2026-11-29",
    "time": null,
    "action": null,
    "entities": [],
    "uncertain": false,
    "uncertainty_reason": null,
    "passage_index": 1,
    "supporting_quote": "Issued on November 29, 2026."
  }
]
```"""
    provider = MagicMock()
    provider.generate_grounded_answer.return_value = gemini_json_output
    service = DocumentIntelligenceService(provider)

    results = service._llm_batch_extraction([chunk])
    assert len(results) == 2
    assert results.extraction_method == "gemini"
    assert "Gemini AI" in (results.extraction_notes or "")

    # Check deadline normalization
    deadline = results[0]
    assert deadline.item_type == "deadline"
    assert deadline.title == "Examination Fee Payment"
    assert deadline.action_required == "Pay examination fee"
    assert deadline.entities == [{"name": "Examination Department", "role_or_type": "department"}]
    assert deadline.supporting_quote == "The examination fee must be paid by December 18, 2026."

    # Check date normalization
    date_item = results[1]
    assert date_item.item_type == "date"
    assert date_item.title == "Notification Issuance Date"


def test_settings_generation_api_key_sync():
    """Verifies that Settings cross-populates generation_api_key and embedding_api_key."""
    from app.core.config import Settings
    from pydantic import SecretStr

    # 1. When only embedding_api_key is given
    s1 = Settings(embedding_api_key=SecretStr("test-key-123"), generation_api_key=None)
    assert s1.generation_api_key is not None
    assert s1.generation_api_key.get_secret_value() == "test-key-123"

    # 2. When only generation_api_key is given
    s2 = Settings(generation_api_key=SecretStr("gen-key-456"), embedding_api_key=None)
    assert s2.embedding_api_key is not None
    assert s2.embedding_api_key.get_secret_value() == "gen-key-456"


def test_idempotency_key_strictly_fits_postgres_varchar_128(test_user, test_document):
    """Regression test ensuring idempotency keys never exceed PostgreSQL VARCHAR(128)."""
    from app.modules.reminders.scheduler import _build_idempotency_key

    extracted_item_id = uuid4()
    title = "A" * 255  # Max length title
    due_utc = datetime(2026, 12, 15, 18, 0, tzinfo=UTC)

    key = _build_idempotency_key(
        test_user.id,
        test_document.id,
        extracted_item_id,
        title,
        "7_days",
        due_utc,
    )
    assert len(key) <= 128
    assert key.startswith("rem:")


def test_three_default_reminders_atomic_creation(db_session, test_user, test_document):
    """Verifies that 1 deadline schedules 3 distinct reminders (7 days, 3 days, 1 day) at 9:00 AM."""
    item = ExtractedItem(
        id=uuid4(),
        user_id=test_user.id,
        document_id=test_document.id,
        item_type="deadline",
        title="Students must complete examination registration by December 15, 2026",
        raw_date_str="December 15, 2026",
        normalized_date=datetime(2026, 12, 15, 12, 30, tzinfo=UTC),  # 18:00 IST
        supporting_quote="registration by December 15, 2026",
    )
    db_session.add(item)
    db_session.commit()

    scheduler = ReminderScheduler(default_tz="Asia/Kolkata")
    created, skipped = scheduler.create_batch_reminders(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        extracted_item_id=item.id,
        title=item.title,
        due_date_utc=item.normalized_date,
        lead_time_options=["7_days", "3_days", "1_day"],
        notification_time="09:00",
        user_timezone="Asia/Kolkata",
    )

    assert len(created) == 3
    assert len(skipped) == 0

    lead_times = {r.lead_time_option: r for r in created}
    assert "7_days" in lead_times
    assert "3_days" in lead_times
    assert "1_day" in lead_times

    tz = ZoneInfo("Asia/Kolkata")
    def to_ist(dt):
        return (dt if dt.tzinfo else dt.replace(tzinfo=UTC)).astimezone(tz)

    # 7 days before Dec 15 -> Dec 8 at 09:00 AM local
    r_7 = to_ist(lead_times["7_days"].reminder_time_utc)
    assert r_7.year == 2026 and r_7.month == 12 and r_7.day == 8
    assert r_7.hour == 9 and r_7.minute == 0

    # 3 days before Dec 15 -> Dec 12 at 09:00 AM local
    r_3 = to_ist(lead_times["3_days"].reminder_time_utc)
    assert r_3.year == 2026 and r_3.month == 12 and r_3.day == 12
    assert r_3.hour == 9 and r_3.minute == 0

    # 1 day before Dec 15 -> Dec 14 at 09:00 AM local
    r_1 = to_ist(lead_times["1_day"].reminder_time_utc)
    assert r_1.year == 2026 and r_1.month == 12 and r_1.day == 14
    assert r_1.hour == 9 and r_1.minute == 0

    # Check persistence in database
    db_rows = db_session.scalars(
        select(ScheduledReminder).where(ScheduledReminder.extracted_item_id == item.id)
    ).all()
    assert len(db_rows) == 3
    for row in db_rows:
        assert row.delivery_status == "pending"
        assert len(row.idempotency_key) <= 128


def test_duplicate_scheduling_prevention(db_session, test_user, test_document):
    """Verifies that clicking Set Reminder repeatedly does not produce duplicate records."""
    item = ExtractedItem(
        id=uuid4(),
        user_id=test_user.id,
        document_id=test_document.id,
        item_type="deadline",
        title="Fee Payment Deadline",
        raw_date_str="December 18, 2026",
        normalized_date=datetime(2026, 12, 18, 12, 30, tzinfo=UTC),
    )
    db_session.add(item)
    db_session.commit()

    scheduler = ReminderScheduler()
    # First batch call
    created_1, _ = scheduler.create_batch_reminders(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        extracted_item_id=item.id,
        title=item.title,
        due_date_utc=item.normalized_date,
        lead_time_options=["7_days", "3_days", "1_day"],
    )
    assert len(created_1) == 3

    # Second identical batch call
    created_2, _ = scheduler.create_batch_reminders(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        extracted_item_id=item.id,
        title=item.title,
        due_date_utc=item.normalized_date,
        lead_time_options=["7_days", "3_days", "1_day"],
    )
    assert len(created_2) == 3
    assert [r.id for r in created_1] == [r.id for r in created_2]

    # Total records in DB must still be exactly 3
    total = db_session.scalars(
        select(ScheduledReminder).where(ScheduledReminder.extracted_item_id == item.id)
    ).all()
    assert len(total) == 3


def test_past_reminder_timestamps_skipped(db_session, test_user, test_document):
    """Verifies that reminder dates in the past are skipped without raising errors."""
    # Deadline is 2 days from now
    near_due = datetime.now(UTC) + timedelta(days=2)
    scheduler = ReminderScheduler()

    # 7_days before is 5 days ago (past)
    # 3_days before is 1 day ago (past)
    # same_day is future
    created, skipped = scheduler.create_batch_reminders(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Near Deadline",
        due_date_utc=near_due,
        lead_time_options=["7_days", "3_days", "same_day"],
        notification_time="23:59",  # late night so same_day is in future
    )
    # 7_days and 3_days skipped because they are in the past
    assert len(skipped) >= 2
    assert any("7 days" in s.lower() for s in skipped)
    assert any("3 days" in s.lower() for s in skipped)


def test_reminder_creation_works_when_worker_is_stopped(db_session, test_user, test_document):
    """Verifies that scheduling reminders succeeds and records pending state even when worker is offline."""
    scheduler = ReminderScheduler()
    future_due = datetime.now(UTC) + timedelta(days=30)

    # Worker is not running / instantiated
    reminder = scheduler.create_reminder(
        db_session,
        user_id=test_user.id,
        document_id=test_document.id,
        title="Offline worker test",
        due_date_utc=future_due,
        lead_time_option="1_day",
    )
    assert reminder.delivery_status == "pending"
    assert reminder.id is not None


def test_presentation_without_deadlines_returns_clean_entities_and_single_batch(db_session, test_user, test_document):
    """Verifies a 14-chunk presentation (~6k chars) runs in 1 Gemini batch and preserves entities with 0 deadlines."""
    from unittest.mock import MagicMock

    slide_chunks = [
        DocumentChunk(
            id=f"p{i:063d}",
            document_id=test_document.id,
            pipeline_version="v1",
            ordinal=i,
            text=f"Slide {i + 1}: DocuMind AI architecture uses Gemini Embedding 2 and ChromaDB for RAG. " * 4,
        )
        for i in range(14)
    ]
    db_session.add_all(slide_chunks)
    db_session.commit()

    provider = MagicMock()
    provider.generate_grounded_answer.return_value = """[
      {
        "item_type": "entity",
        "title": "DocuMind AI",
        "description": "Document assistant platform",
        "raw_date_str": null,
        "normalized_iso_date": null,
        "has_explicit_time": false,
        "action_required": null,
        "entities": [{"name": "DocuMind AI", "role_or_type": "system"}],
        "is_ambiguous": false,
        "requires_confirmation": false,
        "ambiguity_reason": null,
        "passage_index": 1,
        "supporting_quote": "DocuMind AI architecture uses Gemini Embedding 2 and ChromaDB for RAG."
      }
    ]"""

    service = DocumentIntelligenceService(provider)
    items = service.extract_from_document(db_session, test_document, test_user.id)

    # All 14 short chunks (~4.5k chars) must run in 1 single batch instead of 4 sequential round trips
    assert provider.generate_grounded_answer.call_count == 1
    assert getattr(items, "extraction_method", None) == "gemini"
    assert len(items) == 1
    assert items[0].item_type == "entity"
    assert [it for it in items if it.item_type == "deadline"] == []


def test_on_demand_chunking_when_completed_document_has_segments_only(db_session, test_user, test_document):
    """Verifies extraction chunks segments on demand when a completed document has 0 pre-indexed chunks."""
    from unittest.mock import MagicMock
    from app.models.document import DocumentSegment

    db_session.add(
        DocumentSegment(
            document_id=test_document.id,
            ordinal=0,
            text="MVSR Engineering College presented the DocuMind AI architecture overview.",
            source_kind="pdf_page",
            source_index=1,
            page_number=1,
        )
    )
    db_session.commit()

    provider = MagicMock()
    provider.generate_grounded_answer.return_value = "[]"

    service = DocumentIntelligenceService(provider)
    items = service.extract_from_document(db_session, test_document, test_user.id)

    assert items == []
    assert getattr(items, "extraction_method", None) == "gemini"
    assert provider.generate_grounded_answer.call_count == 1
    created_chunks = db_session.scalars(
        select(DocumentChunk).where(DocumentChunk.document_id == test_document.id)
    ).all()
    assert len(created_chunks) >= 1




