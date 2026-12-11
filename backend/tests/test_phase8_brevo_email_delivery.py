"""Deterministic unit and integration tests for Phase 8.3.1: Brevo and Multi-User Transactional Email Delivery.

Tests:
1. Brevo transactional email payloads (headers, sender, recipient, tags).
2. Brevo delivery to different registered recipients (e.g. Gmail vs Outlook).
3. Provider selection: "resend", "brevo", "mock".
4. Missing or invalid credentials fail safely with EmailUnavailable.
5. Application-wide email daily budget and auth-reserved quota protection.
6. Password reset delivery routing through configured provider.
7. Reminder delivery routing through configured provider with idempotency metadata.
8. Preservation of existing Resend provider behavior.
"""

import json
from unittest.mock import MagicMock, patch

import pytest
from app.core.config import Settings
from app.modules.email_delivery import (
    MOCK_EMAIL_INBOX,
    EmailQuotaExceeded,
    EmailUnavailable,
    quota_tracker,
    send_reminder_email,
    send_reset_email,
    validate_email_config,
)


@pytest.fixture(autouse=True)
def reset_inbox_and_quota():
    MOCK_EMAIL_INBOX.clear()
    quota_tracker.reset()
    yield
    MOCK_EMAIL_INBOX.clear()
    quota_tracker.reset()


def test_brevo_transactional_payload_and_idempotency_headers():
    """Verifies that Brevo payload formats correctly with sender, recipient, and idempotency headers."""
    settings = Settings(
        app_env="production",
        email_provider="brevo",
        brevo_api_key="xkeysib-mock-brevo-api-key-12345",
        brevo_sender_email="alerts@documind.ai",
        brevo_sender_name="DocuMind Notifications",
        frontend_origin="https://app.documind.ai",
        password_reset_url="https://app.documind.ai/reset-password",
    )

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_response = MagicMock()
        mock_response.status = 201
        mock_response.read.return_value = b'{"messageId": "<brevo-msg-unique-123@smtp-relay.mailin.fr>"}'
        mock_opener.return_value.open.return_value.__enter__.return_value = mock_response

        result = send_reminder_email(
            settings,
            "student_recipient@outlook.com",
            title="Final Project Deadline",
            due_date_str="Dec 20, 2026 at 05:00 PM IST",
            document_name="Syllabus.pdf",
            idempotency_key="rem:sha256_mock_brevo_key_456",
        )

        assert result["status"] == "sent"
        assert result["id"] == "<brevo-msg-unique-123@smtp-relay.mailin.fr>"
        assert result["provider"] == "brevo"
        assert result["recipient"] == "student_recipient@outlook.com"

        called_request = mock_opener.return_value.open.call_args[0][0]
        assert called_request.full_url == "https://api.brevo.com/v3/smtp/email"
        assert called_request.headers["Api-key"] == "xkeysib-mock-brevo-api-key-12345"

        body = json.loads(called_request.data.decode("utf-8"))
        assert body["sender"]["email"] == "alerts@documind.ai"
        assert body["sender"]["name"] == "DocuMind Notifications"
        assert body["to"] == [{"email": "student_recipient@outlook.com"}]
        assert body["subject"] == "Reminder: Final Project Deadline [DocuMind AI]"
        assert body["headers"]["X-Idempotency-Key"] == "rem:sha256_mock_brevo_key_456"
        assert body["headers"]["X-Mailin-Custom"] == "rem:sha256_mock_brevo_key_456"
        assert "tags" in body


def test_brevo_password_reset_delivery_to_arbitrary_recipient():
    """Verifies that Brevo routes password reset emails to any valid user email (e.g. Gmail)."""
    settings = Settings(
        app_env="production",
        email_provider="brevo",
        brevo_api_key="xkeysib-mock-brevo-api-key-12345",
        brevo_sender_email="auth@documind.ai",
        frontend_origin="https://app.documind.ai",
        password_reset_url="https://app.documind.ai/reset-password",
    )

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_response = MagicMock()
        mock_response.status = 201
        mock_response.read.return_value = b'{"messageId": "<brevo-reset-msg-999@smtp.mailin.fr>"}'
        mock_opener.return_value.open.return_value.__enter__.return_value = mock_response

        send_reset_email(settings, "registered_user@gmail.com", "mock_reset_token_secret_12345")

        called_request = mock_opener.return_value.open.call_args[0][0]
        body = json.loads(called_request.data.decode("utf-8"))
        assert body["to"] == [{"email": "registered_user@gmail.com"}]
        assert "Reset password" in body["htmlContent"]
        assert "token=mock_reset_token_secret_12345" in body["htmlContent"]


def test_missing_or_invalid_brevo_credentials_fails_safely():
    """Verifies that production fails safely with EmailUnavailable if Brevo credentials are incomplete."""
    # Missing API key
    settings_no_key = Settings(
        app_env="production",
        email_provider="brevo",
        brevo_api_key=None,
        brevo_sender_email="auth@documind.ai",
        password_reset_url="https://app.documind.ai/reset-password",
        frontend_origin="https://app.documind.ai",
    )
    with pytest.raises(EmailUnavailable) as exc1:
        validate_email_config(settings_no_key)
    assert "BREVO_API_KEY is not configured" in str(exc1.value)

    # Missing sender email
    settings_no_sender = Settings(
        app_env="production",
        email_provider="brevo",
        brevo_api_key="mock_key",
        brevo_sender_email=None,
        password_reset_url="https://app.documind.ai/reset-password",
        frontend_origin="https://app.documind.ai",
    )
    with pytest.raises(EmailUnavailable) as exc2:
        validate_email_config(settings_no_sender)
    assert "BREVO_SENDER_EMAIL is not configured" in str(exc2.value)


def test_resend_provider_preservation():
    """Verifies that selecting email_provider='resend' continues to deliver via Resend."""
    settings = Settings(
        app_env="production",
        email_provider="resend",
        resend_api_key="re_mock_test_key_123456789012345",
        email_from="onboarding@resend.dev",
        password_reset_url="https://app.documind.ai/reset-password",
        frontend_origin="https://app.documind.ai",
    )

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.read.return_value = b'{"id": "msg_resend_preserved"}'
        mock_opener.return_value.open.return_value.__enter__.return_value = mock_response

        res = send_reminder_email(
            settings,
            "owner@gmail.com",
            title="Exam Reminder",
            due_date_str="Dec 15, 2026",
            document_name="Notice.pdf",
            idempotency_key="rem:resend_test_key",
        )

        assert res["provider"] == "resend"
        assert res["id"] == "msg_resend_preserved"
        called_request = mock_opener.return_value.open.call_args[0][0]
        assert called_request.full_url == "https://api.resend.com/emails"
        assert called_request.headers["Idempotency-key"] == "rem:resend_test_key"


def test_mock_provider_records_into_inbox():
    """Verifies that email_provider='mock' appends to MOCK_EMAIL_INBOX without HTTP calls."""
    settings = Settings(
        app_env="production",
        email_provider="mock",
        frontend_origin="https://app.documind.ai",
        password_reset_url="https://app.documind.ai/reset-password",
    )

    validate_email_config(settings)  # Should not raise

    res = send_reminder_email(
        settings,
        "mock_user@example.com",
        title="Mock Reminder",
        due_date_str="Dec 25, 2026",
        document_name="Schedule.txt",
    )

    assert res["status"] == "mock_delivered"
    assert len(MOCK_EMAIL_INBOX) == 1
    assert MOCK_EMAIL_INBOX[0]["recipient"] == "mock_user@example.com"


def test_application_quota_budget_enforcement():
    """Verifies that daily budget and auth-reserved capacity prevent quota exhaustion."""
    settings = Settings(
        app_env="test",
        email_provider="mock",
        email_daily_budget=5,
        email_auth_reserved_budget=2,  # Only 3 reminders allowed, 2 kept for auth
    )

    # Send 3 reminders (max reminder budget = 5 - 2 = 3)
    for i in range(3):
        send_reminder_email(
            settings,
            f"user_{i}@example.com",
            title=f"Reminder {i}",
            due_date_str="Dec 15",
            document_name="Doc.txt",
        )

    # 4th reminder should raise EmailQuotaExceeded to protect auth reserve
    with pytest.raises(EmailQuotaExceeded) as exc:
        send_reminder_email(
            settings,
            "user_overflow@example.com",
            title="Overflow Reminder",
            due_date_str="Dec 15",
            document_name="Doc.txt",
        )
    assert "reserving 2 for auth" in str(exc.value)

    # But password reset emails CAN still be sent using the reserved capacity!
    send_reset_email(settings, "auth_user_1@example.com", "token_1")
    send_reset_email(settings, "auth_user_2@example.com", "token_2")

    # Now total emails = 5 (3 reminders + 2 resets). Total daily budget exhausted.
    with pytest.raises(EmailQuotaExceeded) as exc_total:
        send_reset_email(settings, "auth_user_3@example.com", "token_3")
    assert "Daily email quota of 5 reached" in str(exc_total.value)
