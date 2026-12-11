"""Configurable transactional email delivery adapter for DocuMind AI.

Supports:
- EMAIL_PROVIDER=resend (Resend API https://api.resend.com/emails)
- EMAIL_PROVIDER=brevo (Brevo API https://api.brevo.com/v3/smtp/email)
- EMAIL_PROVIDER=apps_script (Google Apps Script Web App with HMAC-SHA256)
- EMAIL_PROVIDER=mock (In-memory testing inbox)

Features:
- Conservative daily quota budgeting:
    * Apps Script: 80 emails/day total (60 max reminders, 20 reserved for auth)
    * Brevo/Resend: 250 emails/day default (50 reserved for auth)
- Provider-specific idempotency & duplicate prevention:
    * Resend: Idempotency-Key header (24h retention)
    * Brevo: custom headers + idempotency tags
    * Apps Script: HMAC-SHA256 canonical signing + timestamp + nonce + persistent delivery_id
- Secure Google Apps Script redirect handling (allows GET echo only on script.googleusercontent.com)
- Safe exception wrapping (never logs secrets, signatures, reset tokens, or email content)
"""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import re
import secrets
import socket
import time
from collections import deque
from html import escape
from threading import Lock
from time import monotonic
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import uuid4

from pydantic import EmailStr, TypeAdapter

from app.core.config import Settings

logger = logging.getLogger(__name__)


class EmailUnavailable(Exception):
    pass


class EmailQuotaExceeded(EmailUnavailable):
    pass


class EmailAmbiguousDelivery(EmailUnavailable):
    """Raised when provider delivery outcome is uncertain and blind retry is unsafe."""


class EmailPermanentFailure(EmailUnavailable):
    """Raised on non-retryable rejection (e.g. invalid signature, schema, or recipient)."""


class EmailQuotaTracker:
    """Thread-safe rolling 24-hour quota tracker to enforce application email budgets."""

    def __init__(self) -> None:
        self._auth_timestamps: deque[float] = deque()
        self._reminder_timestamps: deque[float] = deque()
        self._lock = Lock()

    def check_and_record(self, category: str, daily_budget: int, auth_reserved: int) -> None:
        """Checks if sending an email is within budget and records it.

        Args:
            category: "auth" (password resets) or "reminder" (scheduled alerts)
            daily_budget: Total allowed emails per 24 hours
            auth_reserved: Capacity exclusively reserved for auth emails
        """
        now = monotonic()
        window = 86400.0  # 24 hours

        with self._lock:
            while self._auth_timestamps and self._auth_timestamps[0] <= now - window:
                self._auth_timestamps.popleft()
            while self._reminder_timestamps and self._reminder_timestamps[0] <= now - window:
                self._reminder_timestamps.popleft()

            total_used = len(self._auth_timestamps) + len(self._reminder_timestamps)
            if total_used >= daily_budget:
                raise EmailQuotaExceeded(f"Daily email quota of {daily_budget} reached.")

            if category == "reminder":
                reminder_budget = max(0, daily_budget - auth_reserved)
                if len(self._reminder_timestamps) >= reminder_budget:
                    raise EmailQuotaExceeded(
                        f"Daily reminder email quota of {reminder_budget} reached "
                        f"(reserving {auth_reserved} for auth)."
                    )
                self._reminder_timestamps.append(now)
            else:
                self._auth_timestamps.append(now)

    def reset(self) -> None:
        with self._lock:
            self._auth_timestamps.clear()
            self._reminder_timestamps.clear()


# Global in-process quota tracker
quota_tracker = EmailQuotaTracker()


_APPS_SCRIPT_PATH_RE = re.compile(
    r"^/(?:a/macros/[^/?#\s]+/|a/[^/?#\s]+/macros/|macros/)s/[A-Za-z0-9._-]+/(?:exec|dev)$"
)


def validate_email_config(settings: Settings) -> None:
    """Validates configuration for the active EMAIL_PROVIDER."""
    provider = (settings.email_provider or "resend").lower()

    if provider == "mock":
        return

    try:
        url = urlsplit(settings.password_reset_url or "")
        origin = urlsplit(settings.frontend_origin)
        local = settings.app_env == "development" and url.hostname in {
            "localhost",
            "127.0.0.1",
            "::1",
        }
        if (url.scheme != "https" and not (local and url.scheme == "http")) or (
            url.scheme,
            url.netloc,
        ) != (origin.scheme, origin.netloc):
            raise ValueError("Invalid password_reset_url origin")
        if (
            url.path != "/reset-password"
            or url.query
            or url.fragment
            or url.username
            or url.password
        ):
            raise ValueError("Invalid password_reset_url path or format")

        if provider == "apps_script":
            raw_script_url = (settings.apps_script_email_url or "").strip()
            if not raw_script_url:
                raise ValueError("APPS_SCRIPT_EMAIL_URL is not configured")
            if any(ch.isspace() for ch in raw_script_url):
                raise ValueError("Invalid APPS_SCRIPT_EMAIL_URL: unexpected internal whitespace")
            script_url = urlsplit(raw_script_url)
            if script_url.scheme != "https" or script_url.hostname != "script.google.com":
                raise ValueError("Invalid APPS_SCRIPT_EMAIL_URL: must use https://script.google.com")
            if not _APPS_SCRIPT_PATH_RE.fullmatch(script_url.path):
                raise ValueError("Invalid APPS_SCRIPT_EMAIL_URL: unexpected deployment path")
            if (
                script_url.query
                or script_url.fragment
                or script_url.username
                or script_url.password
            ):
                raise ValueError("Invalid APPS_SCRIPT_EMAIL_URL: unexpected query, fragment, or userinfo")
            if (
                not settings.apps_script_email_secret
                or not settings.apps_script_email_secret.get_secret_value().strip()
            ):
                raise ValueError("APPS_SCRIPT_EMAIL_SECRET is not configured")
        elif provider == "brevo":
            if not settings.brevo_api_key or not settings.brevo_api_key.get_secret_value().strip():
                raise ValueError("BREVO_API_KEY is not configured")
            if not settings.brevo_sender_email:
                raise ValueError("BREVO_SENDER_EMAIL is not configured")
            TypeAdapter(EmailStr).validate_python(settings.brevo_sender_email)
        elif provider == "resend":
            if not settings.resend_api_key or not settings.resend_api_key.get_secret_value().strip():
                raise ValueError("RESEND_API_KEY is not configured")
            if not settings.email_from:
                raise ValueError("EMAIL_FROM is not configured")
            TypeAdapter(EmailStr).validate_python(settings.email_from)
        else:
            raise ValueError(f"Unknown EMAIL_PROVIDER: {settings.email_provider}")

    except (ValueError, TypeError) as exc:
        raise EmailUnavailable(f"Email delivery is not configured: {exc}") from None


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class AppsScriptRedirectHandler(HTTPRedirectHandler):
    """Allows only Google Apps Script 301/302/303 ContentService echo redirects.

    Never follows 307/308 redirects, never redirects outside script.googleusercontent.com,
    never downgrades from HTTPS, and strips all request body/secret fields via GET.
    """

    ALLOWED_REDIRECT_HOSTS = frozenset({"script.googleusercontent.com"})
    MAX_REDIRECTS = 2

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if code not in (301, 302, 303):
            return None
        visited = getattr(req, "redirect_dict", None) or {}
        if len(visited) >= self.MAX_REDIRECTS:
            return None
        parsed = urlsplit(newurl)
        if parsed.scheme != "https" or parsed.hostname not in self.ALLOWED_REDIRECT_HOSTS:
            return None
        return Request(
            newurl,
            headers={
                "User-Agent": "DocuMindAI/1.0",
                "Accept": "application/json",
            },
            method="GET",
        )


def build_apps_script_signature(
    secret: str,
    *,
    timestamp: int,
    nonce: str,
    delivery_id: str,
    category: str,
    to: str,
    subject: str,
    text_body: str,
    html_body: str,
) -> str:
    """Builds canonical HMAC-SHA256 signature compatible with Google Apps Script Code.gs."""
    subject_hash = hashlib.sha256(subject.encode("utf-8")).hexdigest()
    text_hash = hashlib.sha256(text_body.encode("utf-8")).hexdigest()
    html_hash = hashlib.sha256(html_body.encode("utf-8")).hexdigest()
    canonical = "\n".join(
        [
            str(timestamp),
            nonce,
            delivery_id,
            category,
            to,
            subject_hash,
            text_hash,
            html_hash,
        ]
    )
    return hmac.new(
        secret.encode("utf-8"),
        canonical.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


# In-memory mock delivery inbox for tests and dry-runs
MOCK_EMAIL_INBOX: list[dict] = []


def _send_via_resend(
    settings: Settings,
    recipient: str,
    subject: str,
    html: str,
    text: str,
    *,
    idempotency_key: str | None = None,
) -> str:
    """Delivers email via Resend API."""
    req_headers = {
        "Authorization": f"Bearer {settings.resend_api_key.get_secret_value()}",
        "Content-Type": "application/json",
        "User-Agent": "DocuMindAI/1.0",
    }
    if idempotency_key:
        req_headers["Idempotency-Key"] = idempotency_key

    request = Request(
        "https://api.resend.com/emails",
        data=json.dumps(
            {
                "from": settings.email_from,
                "to": [recipient],
                "subject": subject,
                "html": html,
                "text": text,
            }
        ).encode(),
        headers=req_headers,
        method="POST",
    )
    with build_opener(NoRedirect()).open(
        request, timeout=settings.email_timeout_seconds
    ) as response:
        if response.status not in (200, 201):
            raise EmailUnavailable(f"Resend returned status {response.status}")
        data = json.loads(response.read(8192))
        res_id = data.get("id")
        if not res_id:
            raise EmailUnavailable("Resend did not return message id")
        return str(res_id)


def _send_via_brevo(
    settings: Settings,
    recipient: str,
    subject: str,
    html: str,
    text: str,
    *,
    idempotency_key: str | None = None,
) -> str:
    """Delivers email via Brevo API v3."""
    req_headers = {
        "api-key": settings.brevo_api_key.get_secret_value(),
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "DocuMindAI/1.0",
    }

    custom_headers: dict[str, str] = {}
    if idempotency_key:
        custom_headers["X-Idempotency-Key"] = idempotency_key
        custom_headers["X-Mailin-Custom"] = idempotency_key

    sender_name = settings.brevo_sender_name or "DocuMind AI"
    payload: dict = {
        "sender": {"name": sender_name, "email": settings.brevo_sender_email},
        "to": [{"email": recipient}],
        "subject": subject,
        "htmlContent": html,
        "textContent": text,
    }
    if custom_headers:
        payload["headers"] = custom_headers
    if idempotency_key:
        payload["tags"] = [f"idemp-{idempotency_key[:20]}"]

    request = Request(
        "https://api.brevo.com/v3/smtp/email",
        data=json.dumps(payload).encode(),
        headers=req_headers,
        method="POST",
    )
    with build_opener(NoRedirect()).open(
        request, timeout=settings.email_timeout_seconds
    ) as response:
        if response.status not in (200, 201):
            raise EmailUnavailable(f"Brevo returned status {response.status}")
        data = json.loads(response.read(8192))
        message_id = data.get("messageId")
        if not message_id:
            raise EmailUnavailable("Brevo did not return messageId")
        return str(message_id)


def _send_via_apps_script(
    settings: Settings,
    recipient: str,
    subject: str,
    html: str,
    text: str,
    *,
    category: str,
    delivery_id: str,
) -> str:
    """Delivers email via authenticated Google Apps Script Web App."""
    clean_recipient = recipient.strip()
    secret = settings.apps_script_email_secret.get_secret_value()
    timestamp = int(time.time())
    nonce = secrets.token_hex(16)

    signature = build_apps_script_signature(
        secret,
        timestamp=timestamp,
        nonce=nonce,
        delivery_id=delivery_id,
        category=category,
        to=clean_recipient,
        subject=subject,
        text_body=text,
        html_body=html,
    )

    body_dict = {
        "timestamp": timestamp,
        "nonce": nonce,
        "delivery_id": delivery_id,
        "category": category,
        "to": clean_recipient,
        "subject": subject,
        "text_body": text,
        "html_body": html,
        "signature": signature,
    }

    request = Request(
        settings.apps_script_email_url.strip(),
        data=json.dumps(body_dict).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "DocuMindAI/1.0",
        },
        method="POST",
    )

    try:
        with build_opener(AppsScriptRedirectHandler()).open(
            request, timeout=settings.email_timeout_seconds
        ) as response:
            if response.status != 200:
                raise EmailUnavailable(f"Apps Script returned status {response.status}")
            raw = response.read(16384)
    except HTTPError as exc:
        if exc.code in (301, 302, 303, 307, 308):
            raise EmailPermanentFailure("Apps Script redirect rejected as unsafe.") from None
        raise EmailUnavailable(f"Apps Script HTTP error {exc.code}") from None
    except (TimeoutError, socket.timeout) as exc:
        raise EmailAmbiguousDelivery(
            "Apps Script request timed out; delivery outcome is uncertain."
        ) from None
    except URLError as exc:
        reason = str(getattr(exc, "reason", ""))
        if "timed out" in reason.lower():
            raise EmailAmbiguousDelivery(
                "Apps Script connection timed out; delivery outcome is uncertain."
            ) from None
        raise EmailUnavailable("Apps Script network error occurred.") from None

    try:
        data = json.loads(raw.decode("utf-8"))
    except Exception:
        raise EmailAmbiguousDelivery(
            "Apps Script returned invalid JSON response; delivery outcome is uncertain."
        ) from None

    if not isinstance(data, dict):
        raise EmailAmbiguousDelivery("Apps Script returned unexpected response structure.")

    # Even with HTTP 200, Apps Script encodes failures in JSON payload
    if data.get("success") is not True:
        code = str(data.get("code") or "unknown")
        status_val = str(data.get("status") or "")
        retryable = bool(data.get("retryable", False))

        if code == "ambiguous_delivery" or status_val == "ambiguous":
            raise EmailAmbiguousDelivery(
                "Apps Script reported an uncertain delivery outcome; resend blocked."
            )
        if code in {"quota_exceeded", "google_quota_exhausted", "google_quota_reserved"}:
            raise EmailQuotaExceeded(f"Apps Script quota limit reached: {code}")
        if not retryable or code in {
            "unauthorized",
            "misconfigured",
            "invalid_schema",
            "invalid_request",
            "invalid_json",
            "payload_too_large",
            "replay_detected",
            "expired_request",
        }:
            raise EmailPermanentFailure(f"Apps Script rejected request: {code}")
        raise EmailUnavailable(f"Apps Script transient failure: {code}")

    status_val = str(data.get("status") or "")
    if status_val not in {"submitted", "sent"}:
        raise EmailAmbiguousDelivery(f"Apps Script returned unexpected success status: {status_val}")

    return str(data.get("delivery_id") or delivery_id)


def send_reminder_email(
    settings: Settings,
    recipient: str,
    *,
    title: str,
    due_date_str: str,
    document_name: str,
    action_required: str | None = None,
    dashboard_url: str | None = None,
    idempotency_key: str | None = None,
    is_mock: bool = False,
) -> dict:
    """Delivers a structured deadline or event reminder email via the active provider."""
    provider = (settings.email_provider or "resend").lower()

    if not (is_mock or provider == "mock" or settings.app_env == "test"):
        validate_email_config(settings)

    # Check application-level quota budget for reminders
    quota_tracker.check_and_record(
        "reminder",
        daily_budget=settings.email_daily_budget,
        auth_reserved=settings.email_auth_reserved_budget,
    )

    if dashboard_url is None:
        dashboard_url = f"{settings.frontend_origin}/app/reminders"

    action_text = f"\nAction Required: {action_required}" if action_required else ""
    action_html = (
        f'<p style="margin:8px 0;color:#334155;"><strong>Action Required:</strong> {escape(action_required)}</p>'
        if action_required
        else ""
    )

    text = (
        f"DocuMind AI — Reminder: {title}\n\n"
        f"This is an automated reminder for an upcoming deadline/event extracted from your document.\n\n"
        f"Item: {title}\n"
        f"Due Date: {due_date_str}\n"
        f"Source Document: {document_name}{action_text}\n\n"
        f"Review in your DocuMind AI workspace: {dashboard_url}\n"
    )

    html = (
        '<div style="font-family:Arial,Helvetica,sans-serif;max-width:580px;margin:auto;'
        'color:#172033;padding:24px;border:1px solid #e2e8f0;border-radius:12px;background:#ffffff;">'
        '<div style="display:flex;align-items:center;margin-bottom:16px;">'
        '<span style="font-size:18px;font-weight:700;color:#0f172a;letter-spacing:-0.02em;">DocuMind AI</span>'
        '<span style="margin-left:8px;padding:2px 8px;font-size:11px;font-weight:600;color:#2563eb;'
        'background:#eff6ff;border-radius:4px;border:1px solid #bfdbfe;">Reminder</span>'
        '</div>'
        f'<h1 style="font-size:20px;font-weight:600;color:#0f172a;margin:0 0 16px 0;">{escape(title)}</h1>'
        '<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin-bottom:20px;">'
        f'<p style="margin:0 0 8px 0;color:#334155;"><strong>Due Date:</strong> <span style="color:#b91c1c;font-weight:600;">{escape(due_date_str)}</span></p>'
        f'<p style="margin:0 0 8px 0;color:#334155;"><strong>Source Document:</strong> {escape(document_name)}</p>'
        f'{action_html}'
        '</div>'
        f'<p style="margin:24px 0 16px 0;"><a style="background:#2563eb;color:#ffffff;text-decoration:none;'
        f'padding:10px 18px;border-radius:6px;font-size:14px;font-weight:500;display:inline-block;" '
        f'href="{escape(dashboard_url, quote=True)}">Open Reminder Dashboard</a></p>'
        '<p style="font-size:12px;color:#64748b;margin-top:24px;border-top:1px solid #f1f5f9;padding-top:12px;">'
        'This reminder was scheduled from your DocuMind AI workspace. Manage your alerts in the reminders tab.</p>'
        '</div>'
    )

    subject = f"Reminder: {title} [DocuMind AI]"

    if is_mock or provider == "mock" or settings.app_env == "test":
        entry = {
            "status": "mock_delivered",
            "provider": provider,
            "recipient": recipient,
            "title": title,
            "due_date_str": due_date_str,
            "document_name": document_name,
            "html": html,
            "text": text,
            "idempotency_key": idempotency_key,
            "confirmed_inbox_delivery": False,
        }
        MOCK_EMAIL_INBOX.append(entry)
        return entry

    try:
        if provider == "apps_script":
            delivery_id = idempotency_key or f"rem-{uuid4().hex}"
            msg_id = _send_via_apps_script(
                settings,
                recipient,
                subject,
                html,
                text,
                category="reminder",
                delivery_id=delivery_id,
            )
            return {
                "status": "submitted",
                "id": msg_id,
                "recipient": recipient,
                "provider": provider,
                "confirmed_inbox_delivery": False,
            }
        if provider == "brevo":
            msg_id = _send_via_brevo(
                settings, recipient, subject, html, text, idempotency_key=idempotency_key
            )
            return {"status": "sent", "id": msg_id, "recipient": recipient, "provider": provider}
        if provider == "resend":
            msg_id = _send_via_resend(
                settings, recipient, subject, html, text, idempotency_key=idempotency_key
            )
            return {"status": "sent", "id": msg_id, "recipient": recipient, "provider": provider}
        raise EmailUnavailable(f"Unsupported provider: {provider}")
    except EmailUnavailable:
        raise
    except Exception as exc:
        raise EmailUnavailable(f"Email delivery failed: {type(exc).__name__}") from None


def send_reset_email(settings: Settings, recipient: str, token: str) -> None:
    """Delivers a secure password reset link via the configured provider."""
    provider = (settings.email_provider or "resend").lower()

    validate_email_config(settings)

    # Check application-level quota budget for authentication emails
    quota_tracker.check_and_record(
        "auth",
        daily_budget=settings.email_daily_budget,
        auth_reserved=settings.email_auth_reserved_budget,
    )

    # Fragments are not sent in HTTP requests, referrers, or web-server access logs.
    link = f"{settings.password_reset_url}#token={token}"
    text = (
        "DocuMind AI — Reset your password\n\n"
        f"Use this link to choose a new password: {link}\n\n"
        f"This single-use link expires within {settings.password_reset_minutes} minutes. "
        "Only the most recently requested link works. "
        "If you did not request this, ignore this email. Your password has not changed."
    )
    html = (
        '<div style="font-family:Arial,sans-serif;max-width:560px;margin:auto;color:#172033">'
        "<h2>DocuMind AI</h2><h1>Reset your password</h1>"
        "<p>Choose a new password to return to your document workspace.</p>"
        f'<p><a style="background:#2953ce;color:white;padding:12px 20px;border-radius:8px;'
        f'display:inline-block" href="{escape(link, quote=True)}">Reset password</a></p>'
        f"<p>This single-use link expires within {settings.password_reset_minutes} minutes. "
        "Only the most recently requested link works.</p>"
        "<p>If you did not request this, ignore this email. "
        "Your password has not changed.</p></div>"
    )

    subject = "Reset your DocuMind AI password"

    if provider == "mock" or settings.app_env == "test":
        MOCK_EMAIL_INBOX.append(
            {
                "status": "mock_delivered",
                "provider": provider,
                "recipient": recipient,
                "subject": subject,
                "token": token,
                "link": link,
            }
        )
        return

    try:
        if provider == "apps_script":
            _send_via_apps_script(
                settings,
                recipient,
                subject,
                html,
                text,
                category="auth",
                delivery_id=f"reset-{uuid4().hex}",
            )
        elif provider == "brevo":
            _send_via_brevo(settings, recipient, subject, html, text)
        elif provider == "resend":
            _send_via_resend(settings, recipient, subject, html, text)
        else:
            raise EmailUnavailable(f"Unsupported provider: {provider}")
    except EmailUnavailable:
        raise
    except Exception as exc:
        raise EmailUnavailable(f"Email delivery failed: {type(exc).__name__}") from None
