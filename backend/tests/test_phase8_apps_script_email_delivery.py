"""Deterministic unit & integration tests for Phase 8.3.1: Google Apps Script Email Delivery.

Covers:
1. Apps Script provider selection & automatic conservative quota defaults (80 total, 20 auth reserved).
2. Python <-> Google Apps Script (Code.gs) HMAC-SHA256 signature compatibility (ASCII & Unicode).
3. Incorrect signatures, expired timestamps (>5 min), and nonce replay attacks.
4. Persistent delivery_id duplicate prevention and pre-send state tracking.
5. Concurrent request lock protection.
6. Multi-recipient delivery (Gmail, Outlook, corporate domains).
7. Shared quota enforcement (80 total, 60 max reminders, 20 reserved auth) & MailApp quota checks.
8. Secure redirect handling (allows 302 -> script.googleusercontent.com via GET; blocks 307/308 & external hosts).
9. HTTP 200 with JSON success:false failure handling.
10. Ambiguous delivery outcomes (MailApp uncertain errors & network timeouts block blind resending).
11. Forgot-password delivery integration & token log safety.
12. 7-day, 3-day, and 1-day scheduled reminder delivery without Resend's 24h assumption.
13. Mock vs real Apps Script submission status distinction.
"""

from __future__ import annotations

import json
import subprocess
import time
from datetime import UTC, datetime, timedelta
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError
from urllib.request import Request
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import Settings
from app.db.base import Base
from app.models import Document, ScheduledReminder, User
from app.modules.email_delivery import (
    MOCK_EMAIL_INBOX,
    AppsScriptRedirectHandler,
    EmailAmbiguousDelivery,
    EmailPermanentFailure,
    EmailQuotaExceeded,
    EmailUnavailable,
    build_apps_script_signature,
    quota_tracker,
    send_reminder_email,
    send_reset_email,
    validate_email_config,
)
from app.modules.password_reset import deliver_one, request_reset
from app.modules.reminders.scheduler import ReminderScheduler
from app.modules.reminders.worker import ReminderWorker

REPO_ROOT = Path(__file__).resolve().parents[2]
CODE_GS_PATH = REPO_ROOT / "integrations" / "google-apps-script" / "Code.gs"
TEST_SECRET = "synthetic-apps-script-hmac-secret-never-use-in-prod-987654"
TEST_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbSyntheticDeploymentId/exec"


@pytest.fixture(autouse=True)
def reset_state():
    MOCK_EMAIL_INBOX.clear()
    quota_tracker.reset()
    yield
    MOCK_EMAIL_INBOX.clear()
    quota_tracker.reset()


@pytest.fixture
def isolated_db():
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


def _apps_script_settings(**overrides) -> Settings:
    base = {
        "app_env": "production",
        "email_provider": "apps_script",
        "apps_script_email_url": TEST_SCRIPT_URL,
        "apps_script_email_secret": TEST_SECRET,
        "frontend_origin": "https://app.documind.ai",
        "password_reset_url": "https://app.documind.ai/reset-password",
        "auth_secret_key": "synthetic-jwt-secret-key-for-tests-1234567890123456",
    }
    base.update(overrides)
    return Settings(**base)


def _run_code_gs(commands: list[dict], *, initial_props: dict | None = None, google_quota: int = 100, mail_behavior: str = "ok", lock_succeeds: bool = True) -> dict:
    """Executes the real integrations/google-apps-script/Code.gs inside Node.js vm with mocked GAS APIs."""
    harness = r"""
const fs = require("fs");
const vm = require("vm");
const crypto = require("crypto");

const input = JSON.parse(fs.readFileSync(0, "utf8"));
const code = fs.readFileSync(input.codePath, "utf8");

let propsStore = Object.assign({}, input.initialProps || {});
let googleQuota = input.googleQuota;
const sentEmails = [];

const sandbox = {
  Date,
  Math,
  Number,
  String,
  Boolean,
  Object,
  Array,
  JSON,
  RegExp,
  Error,
  isFinite,
  Utilities: {
    Charset: { UTF_8: "UTF-8" },
    DigestAlgorithm: { SHA_256: "SHA-256" },
    computeDigest: function (alg, val) {
      const buf = crypto.createHash("sha256").update(Buffer.from(String(val), "utf8")).digest();
      return Array.from(buf, (b) => (b > 127 ? b - 256 : b));
    },
    computeHmacSha256Signature: function (val, key) {
      const buf = crypto
        .createHmac("sha256", Buffer.from(String(key), "utf8"))
        .update(Buffer.from(String(val), "utf8"))
        .digest();
      return Array.from(buf, (b) => (b > 127 ? b - 256 : b));
    },
    formatDate: function (d, tz, fmt) {
      const iso = d.toISOString();
      if (fmt === "yyyy-MM-dd") return iso.slice(0, 10);
      return iso;
    },
  },
  PropertiesService: {
    getScriptProperties: function () {
      return {
        getProperty: (k) => (Object.prototype.hasOwnProperty.call(propsStore, k) ? propsStore[k] : null),
        setProperty: (k, v) => { propsStore[k] = String(v); },
        deleteProperty: (k) => { delete propsStore[k]; },
        getKeys: () => Object.keys(propsStore),
        getProperties: () => Object.assign({}, propsStore),
      };
    },
  },
  LockService: {
    getScriptLock: function () {
      return {
        tryLock: () => Boolean(input.lockSucceeds),
        releaseLock: () => {},
      };
    },
  },
  MailApp: {
    getRemainingDailyQuota: () => googleQuota,
    sendEmail: (opts) => {
      if (input.mailBehavior === "throw_ambiguous") {
        throw new Error("Internal backend timeout after dispatch");
      }
      if (input.mailBehavior === "throw_rejected") {
        throw new Error("Limit Exceeded: Service invoked too many times");
      }
      googleQuota = Math.max(0, googleQuota - 1);
      sentEmails.push(opts);
    },
  },
  ContentService: {
    MimeType: { JSON: "JSON" },
    createTextOutput: (txt) => ({
      _txt: txt,
      setMimeType: function () { return this; },
      getContent: function () { return this._txt; },
    }),
  },
};

vm.createContext(sandbox);
vm.runInContext(code, sandbox);

const results = [];
for (const cmd of input.commands) {
  if (cmd.method === "GET") {
    const out = sandbox.doGet({});
    results.push(JSON.parse(out.getContent()));
  } else {
    const raw = typeof cmd.body === "string" ? cmd.body : JSON.stringify(cmd.body);
    const out = sandbox.doPost({ postData: { contents: raw } });
    results.push(JSON.parse(out.getContent()));
  }
}

process.stdout.write(JSON.stringify({
  results,
  sentEmails,
  propsStore,
  googleQuota,
}));
"""
    payload = json.dumps(
        {
            "codePath": str(CODE_GS_PATH),
            "commands": commands,
            "initialProps": initial_props if initial_props is not None else {"DOCUMIND_EMAIL_SECRET": TEST_SECRET},
            "googleQuota": google_quota,
            "mailBehavior": mail_behavior,
            "lockSucceeds": lock_succeeds,
        }
    )
    proc = subprocess.run(
        ["node", "-e", harness],
        input=payload,
        text=True,
        capture_output=True,
        check=True,
        timeout=15,
    )
    return json.loads(proc.stdout)


def _signed_payload(
    *,
    to: str = "student@outlook.com",
    subject: str = "Deadline Notice",
    text_body: str = "Submit before Dec 15.",
    html_body: str = "<p>Submit before Dec 15.</p>",
    category: str = "reminder",
    delivery_id: str | None = None,
    nonce: str | None = None,
    timestamp: int | None = None,
    secret: str = TEST_SECRET,
) -> dict:
    ts = int(time.time()) if timestamp is None else timestamp
    nc = nonce or uuid4().hex
    did = delivery_id or f"rem:{uuid4().hex}"
    sig = build_apps_script_signature(
        secret,
        timestamp=ts,
        nonce=nc,
        delivery_id=did,
        category=category,
        to=to,
        subject=subject,
        text_body=text_body,
        html_body=html_body,
    )
    return {
        "timestamp": ts,
        "nonce": nc,
        "delivery_id": did,
        "category": category,
        "to": to,
        "subject": subject,
        "text_body": text_body,
        "html_body": html_body,
        "signature": sig,
    }


def test_apps_script_provider_selection_and_quota_defaults():
    """Verifies EMAIL_PROVIDER=apps_script sets conservative 80 total / 20 auth reserved budgets."""
    settings = _apps_script_settings()
    assert settings.email_provider == "apps_script"
    assert settings.email_daily_budget == 80
    assert settings.email_auth_reserved_budget == 20
    validate_email_config(settings)

    # Missing URL or secret fails safely
    with pytest.raises(EmailUnavailable):
        validate_email_config(_apps_script_settings(apps_script_email_url=None))
    with pytest.raises(EmailUnavailable):
        validate_email_config(_apps_script_settings(apps_script_email_secret=None))
    with pytest.raises(EmailUnavailable):
        validate_email_config(
            _apps_script_settings(apps_script_email_url="https://evil.example.com/macros/s/abc/exec")
        )


def test_apps_script_realistic_deployment_url_validation():
    """Verifies realistic personal & Workspace deployment URLs pass and unsafe URLs fail."""
    realistic_personal = (
        "  https://script.google.com/macros/s/"
        "AKfycbzSyntheticRealisticDeploymentId_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ/exec  "
    )
    realistic_workspace = (
        "https://script.google.com/a/macros/example.edu/s/"
        "AKfycbzWorkspaceDeploymentId_0123456789abcdef/exec"
    )
    validate_email_config(_apps_script_settings(apps_script_email_url=realistic_personal))
    validate_email_config(_apps_script_settings(apps_script_email_url=realistic_workspace))

    unsafe_urls = [
        "http://script.google.com/macros/s/AKfycbzSynthetic/exec",
        "https://script.google.com/macros/",
        "https://script.google.com/macros/s/AKfycbzSynthetic/exec?foo=bar",
        "https://script.google.com/macros/s/AKfycbzSynthetic/exec#frag",
        "https://script.google.com/macros/s/AKfycbz Synthetic/exec",
        '"https://script.google.com/macros/s/AKfycbzSynthetic/exec"',
    ]
    for bad_url in unsafe_urls:
        with pytest.raises(EmailUnavailable):
            validate_email_config(_apps_script_settings(apps_script_email_url=bad_url))


def test_code_gs_health_check_and_python_js_hmac_compatibility():
    """Verifies Code.gs doGet healthcheck and Python<->JS HMAC compatibility (including Unicode)."""
    payload = _signed_payload(
        to="telugu.user@gmail.com",
        subject="పరీక్ష నమోదు గడువు — Registration",
        text_body="దరఖాస్తు సమర్పించండి.",
        html_body="<p>దరఖాస్తు సమర్పించండి.</p>",
    )
    out = _run_code_gs([{"method": "GET"}, {"method": "POST", "body": payload}])

    health = out["results"][0]
    assert health["success"] is True
    assert health["status"] == "healthy"
    assert health["configured"] is True
    assert health["app_quota"]["total_budget"] == 80
    assert health["app_quota"]["reminder_max"] == 60
    assert health["app_quota"]["auth_reserved"] == 20

    post_res = out["results"][1]
    assert post_res["success"] is True
    assert post_res["status"] == "submitted"
    assert post_res["duplicate"] is False
    assert len(out["sentEmails"]) == 1
    assert out["sentEmails"][0]["to"] == "telugu.user@gmail.com"


def test_code_gs_rejects_bad_signature_expired_timestamp_and_replay():
    """Verifies Code.gs blocks forged signatures, expired requests (>5 min), and nonce replays."""
    bad_sig = _signed_payload()
    bad_sig["signature"] = "0" * 64

    expired = _signed_payload(timestamp=int(time.time()) - 400)

    valid = _signed_payload(to="user2@outlook.com")
    replay = dict(valid)
    replay["delivery_id"] = f"rem:{uuid4().hex}"  # Same nonce, different delivery_id -> still replay!
    # Recompute valid signature for replay payload using same nonce
    replay["signature"] = build_apps_script_signature(
        TEST_SECRET,
        timestamp=replay["timestamp"],
        nonce=replay["nonce"],
        delivery_id=replay["delivery_id"],
        category=replay["category"],
        to=replay["to"],
        subject=replay["subject"],
        text_body=replay["text_body"],
        html_body=replay["html_body"],
    )

    out = _run_code_gs(
        [
            {"method": "POST", "body": bad_sig},
            {"method": "POST", "body": expired},
            {"method": "POST", "body": valid},
            {"method": "POST", "body": replay},
        ]
    )

    assert out["results"][0]["success"] is False
    assert out["results"][0]["code"] == "unauthorized"
    assert out["results"][1]["success"] is False
    assert out["results"][1]["code"] == "expired_request"
    assert out["results"][2]["success"] is True
    assert out["results"][3]["success"] is False
    assert out["results"][3]["code"] == "replay_detected"
    assert len(out["sentEmails"]) == 1


def test_code_gs_duplicate_delivery_id_prevents_double_send():
    """Verifies identical delivery_id with a new nonce/timestamp returns already_sent without resending."""
    did = f"rem:{uuid4().hex}"
    first = _signed_payload(delivery_id=did, to="user@yahoo.com")
    second = _signed_payload(delivery_id=did, to="user@yahoo.com")

    out = _run_code_gs([{"method": "POST", "body": first}, {"method": "POST", "body": second}])

    assert out["results"][0]["success"] is True
    assert out["results"][0]["code"] == "submitted"
    assert out["results"][1]["success"] is True
    assert out["results"][1]["code"] == "already_sent"
    assert out["results"][1]["duplicate"] is True
    assert len(out["sentEmails"]) == 1


def test_code_gs_shared_quota_and_auth_reservation():
    """Verifies Code.gs caps reminders at 60 while preserving 20 reserved slots for auth."""
    today = datetime.now(UTC).strftime("%Y-%m-%d")
    initial_props = {
        "DOCUMIND_EMAIL_SECRET": TEST_SECRET,
        "DOCUMIND_QUOTA_STATE": json.dumps({"date": today, "total": 60, "auth": 0, "reminder": 60}),
    }

    reminder_61 = _signed_payload(category="reminder", to="rem61@gmail.com")
    auth_1 = _signed_payload(category="auth", to="reset1@outlook.com", delivery_id=f"reset-{uuid4().hex}")

    out = _run_code_gs(
        [{"method": "POST", "body": reminder_61}, {"method": "POST", "body": auth_1}],
        initial_props=initial_props,
        google_quota=40,
    )

    assert out["results"][0]["success"] is False
    assert out["results"][0]["code"] == "quota_exceeded"
    assert out["results"][1]["success"] is True
    assert out["results"][1]["category"] == "auth"
    assert len(out["sentEmails"]) == 1
    assert out["sentEmails"][0]["to"] == "reset1@outlook.com"


def test_code_gs_ambiguous_failure_blocks_blind_resend_and_concurrent_lock():
    """Verifies uncertain MailApp failure records ambiguous state and blocks subsequent resend."""
    did = f"rem:{uuid4().hex}"
    req1 = _signed_payload(delivery_id=did)
    out1 = _run_code_gs([{"method": "POST", "body": req1}], mail_behavior="throw_ambiguous")

    assert out1["results"][0]["success"] is False
    assert out1["results"][0]["code"] == "ambiguous_delivery"
    assert out1["results"][0]["retryable"] is False

    # Retry with same delivery_id even when MailApp would succeed -> blocked!
    req2 = _signed_payload(delivery_id=did)
    out2 = _run_code_gs(
        [{"method": "POST", "body": req2}],
        initial_props=out1["propsStore"],
        mail_behavior="ok",
    )
    assert out2["results"][0]["success"] is False
    assert out2["results"][0]["code"] == "ambiguous_delivery"
    assert len(out2["sentEmails"]) == 0

    # Lock failure returns busy + retryable: true
    out_busy = _run_code_gs([{"method": "POST", "body": _signed_payload()}], lock_succeeds=False)
    assert out_busy["results"][0]["success"] is False
    assert out_busy["results"][0]["code"] == "busy"
    assert out_busy["results"][0]["retryable"] is True


def test_apps_script_redirect_handler_security():
    """Verifies ContentService 302 redirect to script.googleusercontent.com works via GET without body,
    while 307/308 or arbitrary external redirects are blocked."""
    handler = AppsScriptRedirectHandler()
    orig_req = Request(TEST_SCRIPT_URL, data=b'{"secret":"x"}', method="POST")

    # 1. Valid 302 to script.googleusercontent.com -> converted to GET with NO body
    safe_redirect = handler.redirect_request(
        orig_req,
        None,
        302,
        "Found",
        {},
        "https://script.googleusercontent.com/macros/echo?user_content_key=abc",
    )
    assert safe_redirect is not None
    assert safe_redirect.get_method() == "GET"
    assert safe_redirect.data is None

    # 2. 307 redirect (which preserves POST body) -> blocked!
    assert (
        handler.redirect_request(
            orig_req,
            None,
            307,
            "Temporary Redirect",
            {},
            "https://script.googleusercontent.com/macros/echo",
        )
        is None
    )

    # 3. External host -> blocked!
    assert (
        handler.redirect_request(
            orig_req, None, 302, "Found", {}, "https://attacker.example.com/steal"
        )
        is None
    )

    # 4. HTTP downgrade -> blocked!
    assert (
        handler.redirect_request(
            orig_req,
            None,
            302,
            "Found",
            {},
            "http://script.googleusercontent.com/macros/echo",
        )
        is None
    )


def test_python_client_handles_success_false_timeout_and_status_distinction():
    """Verifies Python client treats HTTP 200 success:false as failure and timeout as ambiguous."""
    settings = _apps_script_settings()

    # 1. HTTP 200 with success:false quota_exceeded -> EmailQuotaExceeded
    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        resp = MagicMock()
        resp.status = 200
        resp.read.return_value = json.dumps(
            {"success": False, "code": "quota_exceeded", "retryable": True}
        ).encode()
        mock_opener.return_value.open.return_value.__enter__.return_value = resp

        with pytest.raises(EmailQuotaExceeded):
            send_reminder_email(
                settings,
                "user@outlook.com",
                title="Test",
                due_date_str="Dec 15",
                document_name="Doc.pdf",
            )

    # 2. HTTP 200 with ambiguous_delivery -> EmailAmbiguousDelivery
    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        resp = MagicMock()
        resp.status = 200
        resp.read.return_value = json.dumps(
            {"success": False, "code": "ambiguous_delivery", "status": "ambiguous", "retryable": False}
        ).encode()
        mock_opener.return_value.open.return_value.__enter__.return_value = resp

        with pytest.raises(EmailAmbiguousDelivery):
            send_reminder_email(
                settings,
                "user@outlook.com",
                title="Test",
                due_date_str="Dec 15",
                document_name="Doc.pdf",
            )

    # 3. Network timeout -> EmailAmbiguousDelivery
    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_opener.return_value.open.side_effect = TimeoutError("read timed out")
        with pytest.raises(EmailAmbiguousDelivery):
            send_reminder_email(
                settings,
                "user@outlook.com",
                title="Test",
                due_date_str="Dec 15",
                document_name="Doc.pdf",
            )

    # 4. Successful submission distinguishes MailApp submission from confirmed inbox delivery
    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        resp = MagicMock()
        resp.status = 200
        resp.read.return_value = json.dumps(
            {"success": True, "code": "submitted", "status": "submitted", "delivery_id": "rem:123"}
        ).encode()
        mock_opener.return_value.open.return_value.__enter__.return_value = resp

        res = send_reminder_email(
            settings,
            "user@outlook.com",
            title="Test",
            due_date_str="Dec 15",
            document_name="Doc.pdf",
            idempotency_key="rem:123",
        )
        assert res["status"] == "submitted"
        assert res["confirmed_inbox_delivery"] is False
        assert res["provider"] == "apps_script"

    # 5. Mock provider returns mock_delivered
    mock_settings = _apps_script_settings(email_provider="mock")
    mock_res = send_reminder_email(
        mock_settings,
        "user@outlook.com",
        title="Mock",
        due_date_str="Dec 15",
        document_name="Doc.pdf",
    )
    assert mock_res["status"] == "mock_delivered"


def test_forgot_password_and_three_reminders_end_to_end_via_apps_script(isolated_db, caplog):
    """Verifies password reset and 7d/3d/1d reminders route to registered user via Apps Script."""
    settings = _apps_script_settings()

    user = User(
        id=uuid4(),
        email="different.student@outlook.com",
        password_hash="hashed_pw",
        full_name="Different Student",
        is_active=True,
    )
    doc = Document(
        id=uuid4(),
        user_id=user.id,
        original_filename="Exam_Schedule.pdf",
        storage_key="test/exam.pdf",
        file_size_bytes=2048,
        mime_type="application/pdf",
        file_extension="pdf",
        processing_status="completed",
    )
    isolated_db.add_all([user, doc])
    isolated_db.commit()

    # 1. Forgot-password delivery routed through Apps Script
    request_reset(isolated_db, user.email, settings)
    isolated_db.commit()

    captured_posts: list[dict] = []

    def fake_open(req, timeout=10):
        body = json.loads(req.data.decode("utf-8"))
        captured_posts.append(body)
        # Execute real Code.gs validation & send on this exact Python-signed payload!
        gs_out = _run_code_gs([{"method": "POST", "body": body}])
        resp = MagicMock()
        resp.status = 200
        resp.read.return_value = json.dumps(gs_out["results"][0]).encode("utf-8")
        cm = MagicMock()
        cm.__enter__.return_value = resp
        return cm

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_opener.return_value.open.side_effect = fake_open
        result = deliver_one(isolated_db, settings, send_reset_email)
        isolated_db.commit()

    assert result == "accepted"
    assert len(captured_posts) == 1
    assert captured_posts[0]["to"] == "different.student@outlook.com"
    assert captured_posts[0]["category"] == "auth"
    assert "#token=" in captured_posts[0]["html_body"]
    assert TEST_SECRET not in caplog.text

    # 2. Schedule 7-day, 3-day, and 1-day reminders and deliver via ReminderWorker
    due_utc = datetime.now(UTC) + timedelta(days=20)
    scheduler = ReminderScheduler()
    created, skipped = scheduler.create_batch_reminders(
        isolated_db,
        user_id=user.id,
        document_id=doc.id,
        title="Exam Registration",
        due_date_utc=due_utc,
        lead_time_options=["7_days", "3_days", "1_day"],
    )
    assert len(created) == 3 and len(skipped) == 0

    # Advance simulation time to trigger all 3 reminders one by one using Apps Script worker
    worker_session_factory = sessionmaker(
        bind=isolated_db.get_bind(), autoflush=False, expire_on_commit=False
    )
    worker = ReminderWorker(settings=settings, db_factory=worker_session_factory)
    for rem in created:
        rem.reminder_time_utc = datetime.now(UTC) - timedelta(minutes=1)
    isolated_db.commit()

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_opener.return_value.open.side_effect = fake_open
        sent_count = worker.run_once(now_utc=datetime.now(UTC))

    assert sent_count == 3
    assert len(captured_posts) == 4  # 1 reset + 3 reminders
    for rem in created:
        isolated_db.refresh(rem)
        assert rem.delivery_status == "sent"
        assert rem.failure_reason is None


def test_worker_does_not_apply_resend_24h_cutoff_to_apps_script_and_blocks_ambiguous_retry(isolated_db):
    """Verifies Apps Script worker ignores Resend 24h window and halts retries on ambiguous delivery."""
    settings = _apps_script_settings()
    user = User(
        id=uuid4(),
        email="retry.user@gmail.com",
        password_hash="hashed_pw",
        full_name="Retry User",
        is_active=True,
    )
    doc = Document(
        id=uuid4(),
        user_id=user.id,
        original_filename="Notice.pdf",
        storage_key="test/notice.pdf",
        file_size_bytes=512,
        mime_type="application/pdf",
        file_extension="pdf",
        processing_status="completed",
    )
    isolated_db.add_all([user, doc])
    isolated_db.commit()

    now = datetime(2027, 6, 10, 12, 0, tzinfo=UTC)
    # Claimed 30 hours ago (would expire under Resend 24h rule, but valid for Apps Script)
    rem_retry = ScheduledReminder(
        user_id=user.id,
        document_id=doc.id,
        title="Apps Script Retry",
        due_date_utc=now + timedelta(days=5),
        reminder_time_utc=now - timedelta(hours=1),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        attempt_count=1,
        claimed_at=now - timedelta(hours=30),
        idempotency_key=f"rem:{uuid4().hex}",
    )
    isolated_db.add(rem_retry)
    isolated_db.commit()

    worker = ReminderWorker(settings=settings)
    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        resp = MagicMock()
        resp.status = 200
        resp.read.return_value = json.dumps(
            {"success": True, "code": "submitted", "status": "submitted", "delivery_id": rem_retry.idempotency_key}
        ).encode()
        mock_opener.return_value.open.return_value.__enter__.return_value = resp

        assert worker.process_reminder(isolated_db, rem_retry, now) is True
        assert rem_retry.delivery_status == "sent"

    # Now test ambiguous response -> must mark failed immediately without scheduling retry
    rem_ambig = ScheduledReminder(
        user_id=user.id,
        document_id=doc.id,
        title="Ambiguous Apps Script",
        due_date_utc=now + timedelta(days=5),
        reminder_time_utc=now - timedelta(minutes=5),
        lead_time_option="1_day",
        timezone="Asia/Kolkata",
        delivery_status="claimed",
        attempt_count=0,
        max_attempts=3,
        idempotency_key=f"rem:{uuid4().hex}",
    )
    isolated_db.add(rem_ambig)
    isolated_db.commit()

    with patch("app.modules.email_delivery.build_opener") as mock_opener:
        mock_opener.return_value.open.side_effect = TimeoutError("socket timed out")
        assert worker.process_reminder(isolated_db, rem_ambig, now) is False
        assert rem_ambig.delivery_status == "failed"
        assert rem_ambig.next_retry_at is None
        assert "Ambiguous delivery" in (rem_ambig.failure_reason or "")
