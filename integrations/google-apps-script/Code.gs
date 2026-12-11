/**
 * DocuMind AI — Secure Transactional Email Service (Google Apps Script)
 *
 * Deployment configuration:
 *   - Execute as: Me
 *   - Who has access: Anyone (requests are strictly authenticated via HMAC-SHA256)
 *
 * Required Script Property:
 *   - DOCUMIND_EMAIL_SECRET : Shared high-entropy HMAC secret matching APPS_SCRIPT_EMAIL_SECRET
 *
 * Managed Script Properties (created automatically):
 *   - DOCUMIND_QUOTA_STATE  : Persistent daily application quota counters (UTC day)
 *   - DOCUMIND_REPLAY_NONCES: Short-lived nonces for 5-minute replay protection
 *   - DLV_<hash>            : Bounded delivery state records for duplicate & ambiguous-send protection
 *
 * Security & Reliability Guarantees:
 *   - Single-recipient delivery only (no public relay, no CC/BCC, no multiple recipients).
 *   - HMAC-SHA256 signature verification over canonical request fields.
 *   - 5-minute timestamp window + single-use nonce replay rejection.
 *   - Script-wide LockService serialization across backend & reminder worker processes.
 *   - Shared daily quota budget: 80 total (60 max reminders, 20 reserved for auth).
 *   - Checks MailApp.getRemainingDailyQuota() prior to every submission.
 *   - Records "sending" state before MailApp.sendEmail and marks uncertain failures "ambiguous"
 *     to prevent blind resending.
 *   - Never logs secrets, reset tokens, signatures, or email content.
 */

var SERVICE_NAME = "DocuMind AI Email Service";
var SECRET_PROPERTY_KEY = "DOCUMIND_EMAIL_SECRET";
var QUOTA_PROPERTY_KEY = "DOCUMIND_QUOTA_STATE";
var NONCE_PROPERTY_KEY = "DOCUMIND_REPLAY_NONCES";
var DELIVERY_KEY_PREFIX = "DLV_";

// Conservative budgets within Google Apps Script personal account limit (100/day)
var DAILY_TOTAL_BUDGET = 80;
var AUTH_RESERVED_BUDGET = 20;
var REMINDER_MAX_BUDGET = 60; // DAILY_TOTAL_BUDGET - AUTH_RESERVED_BUDGET

// Strict request & payload bounds
var MAX_REQUEST_BYTES = 65536;
var MAX_SUBJECT_CHARS = 200;
var MAX_TEXT_BODY_CHARS = 20000;
var MAX_HTML_BODY_CHARS = 40000;
var MAX_SKEW_SECONDS = 300; // 5 minutes
var NONCE_TTL_SECONDS = 600; // 10 minutes retention
var MAX_STORED_NONCES = 150;
var DELIVERY_RETENTION_SECONDS = 72 * 3600; // 72 hours
var MAX_DELIVERY_RECORDS = 150;
var LOCK_TIMEOUT_MS = 10000;

/**
 * Health check endpoint (HTTPS GET).
 * Returns service status and non-sensitive quota availability without exposing secrets or PII.
 */
function doGet(e) {
  var props = PropertiesService.getScriptProperties();
  var secret = props.getProperty(SECRET_PROPERTY_KEY);
  var configured = Boolean(secret && String(secret).trim().length > 0);
  var todayUtc = getTodayUtc();
  var quota = loadQuotaState(props, todayUtc);

  var googleRemaining = null;
  try {
    googleRemaining = MailApp.getRemainingDailyQuota();
  } catch (err) {
    googleRemaining = null;
  }

  return jsonOutput({
    success: true,
    service: SERVICE_NAME,
    status: configured ? "healthy" : "misconfigured",
    configured: configured,
    remaining_google_quota: googleRemaining,
    app_quota: {
      date: quota.date,
      total_used: quota.total,
      total_budget: DAILY_TOTAL_BUDGET,
      reminder_used: quota.reminder,
      reminder_max: REMINDER_MAX_BUDGET,
      auth_used: quota.auth,
      auth_reserved: AUTH_RESERVED_BUDGET
    }
  });
}

/**
 * Authenticated transactional email delivery endpoint (HTTPS POST).
 */
function doPost(e) {
  if (!e || !e.postData || typeof e.postData.contents !== "string") {
    return errorOutput("invalid_request", "Missing request body.", false);
  }

  var rawBody = e.postData.contents;
  if (rawBody.length === 0 || rawBody.length > MAX_REQUEST_BYTES) {
    return errorOutput("payload_too_large", "Request body size outside allowed bounds.", false);
  }

  var payload;
  try {
    payload = JSON.parse(rawBody);
  } catch (parseErr) {
    return errorOutput("invalid_json", "Malformed JSON request.", false);
  }

  if (!payload || typeof payload !== "object" || Array.isArray(payload)) {
    return errorOutput("invalid_request", "Request body must be a JSON object.", false);
  }

  // Strict schema & content validation
  var validationError = validatePayloadSchema(payload);
  if (validationError) {
    return errorOutput("invalid_schema", validationError, false);
  }

  var props = PropertiesService.getScriptProperties();
  var secret = props.getProperty(SECRET_PROPERTY_KEY);
  if (!secret || String(secret).trim().length === 0) {
    return errorOutput("misconfigured", "Email service secret is not configured.", false);
  }

  var nowSec = Math.floor(Date.now() / 1000);
  if (Math.abs(nowSec - payload.timestamp) > MAX_SKEW_SECONDS) {
    return errorOutput("expired_request", "Request timestamp is outside the 5-minute validity window.", false);
  }

  // Verify HMAC-SHA256 signature before acquiring lock
  var expectedSignature = computeRequestSignature(String(secret), payload);
  if (!constantTimeEquals(expectedSignature, payload.signature)) {
    return errorOutput("unauthorized", "Request authentication failed.", false);
  }

  // Serialize replay check, duplicate detection, quota accounting, and send state transitions
  var lock = LockService.getScriptLock();
  if (!lock.tryLock(LOCK_TIMEOUT_MS)) {
    return errorOutput("busy", "Email service is busy processing concurrent requests.", true);
  }

  try {
    // 1. Replay protection via nonce tracking
    var nonceCheck = checkAndRecordNonce(props, payload.nonce, nowSec);
    if (!nonceCheck.ok) {
      return errorOutput("replay_detected", "Duplicate request nonce rejected.", false);
    }

    // 2. Duplicate delivery check via persistent delivery_id state
    var deliveryKey = DELIVERY_KEY_PREFIX + sha256Hex(payload.delivery_id).slice(0, 24);
    var existingRaw = props.getProperty(deliveryKey);
    if (existingRaw) {
      var existing = safeJsonParse(existingRaw);
      if (existing && existing.st === "sent") {
        return jsonOutput({
          success: true,
          code: "already_sent",
          status: "sent",
          duplicate: true,
          delivery_id: payload.delivery_id,
          category: payload.category,
          message: "Email already submitted for this delivery_id."
        });
      }
      if (existing && (existing.st === "sending" || existing.st === "ambiguous")) {
        return jsonOutput({
          success: false,
          code: "ambiguous_delivery",
          status: "ambiguous",
          duplicate: true,
          retryable: false,
          delivery_id: payload.delivery_id,
          message: "Previous send attempt had an uncertain outcome; blind resend blocked."
        });
      }
    }

    // 3. Shared persistent application quota + Google MailApp quota verification
    var todayUtc = getTodayUtc();
    var quotaResult = loadQuotaStateWithRollover(props, todayUtc, nowSec);
    var quota = quotaResult.quota;

    if (quota.total >= DAILY_TOTAL_BUDGET) {
      return errorOutput(
        "quota_exceeded",
        "Daily application email budget (" + DAILY_TOTAL_BUDGET + ") exhausted.",
        true
      );
    }
    if (payload.category === "reminder" && quota.reminder >= REMINDER_MAX_BUDGET) {
      return errorOutput(
        "quota_exceeded",
        "Daily reminder budget (" + REMINDER_MAX_BUDGET + ") exhausted; remaining capacity reserved for authentication.",
        true
      );
    }

    var googleRemaining = MailApp.getRemainingDailyQuota();
    if (googleRemaining < 1) {
      return errorOutput(
        "google_quota_exhausted",
        "Google MailApp daily quota exhausted.",
        true
      );
    }
    if (payload.category === "reminder" && googleRemaining <= 5) {
      return errorOutput(
        "google_quota_reserved",
        "Remaining Google MailApp quota reserved for critical authentication emails.",
        true
      );
    }

    // 4. Record persistent "sending" state BEFORE calling MailApp.sendEmail
    props.setProperty(
      deliveryKey,
      JSON.stringify({ st: "sending", ts: nowSec, cat: payload.category })
    );

    // 5. Perform MailApp single-recipient delivery
    try {
      var mailOptions = {
        to: payload.to,
        subject: payload.subject,
        body: payload.text_body,
        name: "DocuMind AI"
      };
      if (payload.html_body && payload.html_body.length > 0) {
        mailOptions.htmlBody = payload.html_body;
      }
      MailApp.sendEmail(mailOptions);

      // Update state to "sent" and persist quota increment
      props.setProperty(
        deliveryKey,
        JSON.stringify({ st: "sent", ts: nowSec, cat: payload.category })
      );
      quota.total += 1;
      if (payload.category === "auth") {
        quota.auth += 1;
      } else {
        quota.reminder += 1;
      }
      props.setProperty(QUOTA_PROPERTY_KEY, JSON.stringify(quota));

      // Keep Script Properties bounded
      if (props.getKeys().length > MAX_DELIVERY_RECORDS + 15) {
        cleanupDeliveryRecords(props, nowSec);
      }

      var remainingAppQuota =
        payload.category === "reminder"
          ? Math.min(DAILY_TOTAL_BUDGET - quota.total, REMINDER_MAX_BUDGET - quota.reminder)
          : DAILY_TOTAL_BUDGET - quota.total;

      return jsonOutput({
        success: true,
        code: "submitted",
        status: "submitted",
        duplicate: false,
        delivery_id: payload.delivery_id,
        category: payload.category,
        remaining_app_quota: Math.max(0, remainingAppQuota),
        remaining_google_quota: Math.max(0, googleRemaining - 1),
        message: "Email submitted to Google MailApp."
      });
    } catch (sendErr) {
      var errMsg = String(sendErr && sendErr.message ? sendErr.message : sendErr);
      if (isPreSendRejectionError(errMsg)) {
        props.setProperty(
          deliveryKey,
          JSON.stringify({ st: "failed", ts: nowSec, cat: payload.category })
        );
        return errorOutput(
          "send_rejected",
          "MailApp rejected email submission prior to dispatch.",
          isRetryableMailAppError(errMsg)
        );
      }

      // Uncertain outcome during MailApp call: mark ambiguous to prevent duplicate resends
      props.setProperty(
        deliveryKey,
        JSON.stringify({ st: "ambiguous", ts: nowSec, cat: payload.category })
      );
      return jsonOutput({
        success: false,
        code: "ambiguous_delivery",
        status: "ambiguous",
        retryable: false,
        delivery_id: payload.delivery_id,
        message: "MailApp send outcome uncertain; resend blocked to prevent duplicate delivery."
      });
    }
  } finally {
    lock.releaseLock();
  }
}

/**
 * Validates strict schema, types, character restrictions, and size limits.
 */
function validatePayloadSchema(p) {
  if (typeof p.timestamp !== "number" || !isFinite(p.timestamp) || Math.floor(p.timestamp) !== p.timestamp) {
    return "Invalid timestamp.";
  }
  if (typeof p.nonce !== "string" || p.nonce.length < 16 || p.nonce.length > 128 || !/^[A-Za-z0-9_-]+$/.test(p.nonce)) {
    return "Invalid nonce.";
  }
  if (typeof p.delivery_id !== "string" || p.delivery_id.length < 8 || p.delivery_id.length > 128 || !/^[A-Za-z0-9:._-]+$/.test(p.delivery_id)) {
    return "Invalid delivery_id.";
  }
  if (p.category !== "auth" && p.category !== "reminder") {
    return "Invalid category.";
  }
  if (!isValidSingleEmail(p.to)) {
    return "Invalid recipient email address.";
  }
  if (typeof p.subject !== "string" || p.subject.length === 0 || p.subject.length > MAX_SUBJECT_CHARS || /[\r\n]/.test(p.subject)) {
    return "Invalid subject.";
  }
  if (typeof p.text_body !== "string" || p.text_body.length === 0 || p.text_body.length > MAX_TEXT_BODY_CHARS) {
    return "Invalid text_body.";
  }
  if (typeof p.html_body !== "string" || p.html_body.length > MAX_HTML_BODY_CHARS) {
    return "Invalid html_body.";
  }
  if (typeof p.signature !== "string" || !/^[0-9a-f]{64}$/.test(p.signature)) {
    return "Invalid signature format.";
  }
  // Explicitly reject relay fields if injected
  if (p.cc !== undefined || p.bcc !== undefined || p.replyTo !== undefined || p.attachments !== undefined) {
    return "Unsupported relay fields.";
  }
  return null;
}

function isValidSingleEmail(email) {
  if (typeof email !== "string" || email.length < 3 || email.length > 254) {
    return false;
  }
  if (/[\s,;<>()\[\]\\"\r\n]/.test(email)) {
    return false;
  }
  return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email);
}

/**
 * Computes deterministic HMAC-SHA256 signature matching the Python backend.
 */
function computeRequestSignature(secret, payload) {
  var canonical = [
    String(payload.timestamp),
    payload.nonce,
    payload.delivery_id,
    payload.category,
    payload.to,
    sha256Hex(payload.subject),
    sha256Hex(payload.text_body),
    sha256Hex(payload.html_body)
  ].join("\n");

  var sigBytes = Utilities.computeHmacSha256Signature(
    canonical,
    secret,
    Utilities.Charset.UTF_8
  );
  return bytesToHex(sigBytes);
}

function sha256Hex(value) {
  var digest = Utilities.computeDigest(
    Utilities.DigestAlgorithm.SHA_256,
    value,
    Utilities.Charset.UTF_8
  );
  return bytesToHex(digest);
}

function bytesToHex(bytes) {
  var out = [];
  for (var i = 0; i < bytes.length; i++) {
    var b = bytes[i];
    if (b < 0) b += 256;
    var h = b.toString(16);
    out.push(h.length === 1 ? "0" + h : h);
  }
  return out.join("");
}

function constantTimeEquals(a, b) {
  if (typeof a !== "string" || typeof b !== "string") return false;
  if (a.length !== b.length) return false;
  var diff = 0;
  for (var i = 0; i < a.length; i++) {
    diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  }
  return diff === 0;
}

function checkAndRecordNonce(props, nonce, nowSec) {
  var raw = props.getProperty(NONCE_PROPERTY_KEY);
  var nonces = raw ? safeJsonParse(raw) : {};
  if (!nonces || typeof nonces !== "object" || Array.isArray(nonces)) {
    nonces = {};
  }

  // Prune expired nonces
  var active = {};
  var keys = Object.keys(nonces);
  for (var i = 0; i < keys.length; i++) {
    var k = keys[i];
    var ts = nonces[k];
    if (typeof ts === "number" && (nowSec - ts) <= NONCE_TTL_SECONDS) {
      active[k] = ts;
    }
  }

  if (Object.prototype.hasOwnProperty.call(active, nonce)) {
    props.setProperty(NONCE_PROPERTY_KEY, JSON.stringify(active));
    return { ok: false };
  }

  active[nonce] = nowSec;
  var activeKeys = Object.keys(active);
  if (activeKeys.length > MAX_STORED_NONCES) {
    activeKeys.sort(function(a, b) { return active[a] - active[b]; });
    var removeCount = activeKeys.length - MAX_STORED_NONCES;
    for (var j = 0; j < removeCount; j++) {
      delete active[activeKeys[j]];
    }
  }
  props.setProperty(NONCE_PROPERTY_KEY, JSON.stringify(active));
  return { ok: true };
}

function getTodayUtc() {
  return Utilities.formatDate(new Date(), "UTC", "yyyy-MM-dd");
}

function loadQuotaState(props, todayUtc) {
  var raw = props.getProperty(QUOTA_PROPERTY_KEY);
  var state = raw ? safeJsonParse(raw) : null;
  if (!state || typeof state !== "object" || state.date !== todayUtc) {
    return { date: todayUtc, total: 0, auth: 0, reminder: 0 };
  }
  return {
    date: todayUtc,
    total: Number(state.total) || 0,
    auth: Number(state.auth) || 0,
    reminder: Number(state.reminder) || 0
  };
}

function loadQuotaStateWithRollover(props, todayUtc, nowSec) {
  var raw = props.getProperty(QUOTA_PROPERTY_KEY);
  var state = raw ? safeJsonParse(raw) : null;
  var rolledOver = !state || typeof state !== "object" || state.date !== todayUtc;
  var quota = loadQuotaState(props, todayUtc);
  if (rolledOver) {
    props.setProperty(QUOTA_PROPERTY_KEY, JSON.stringify(quota));
    cleanupDeliveryRecords(props, nowSec);
  }
  return { quota: quota, rolledOver: rolledOver };
}

function cleanupDeliveryRecords(props, nowSec) {
  var allProps = props.getProperties();
  var retained = [];
  var keys = Object.keys(allProps);
  for (var i = 0; i < keys.length; i++) {
    var key = keys[i];
    if (key.indexOf(DELIVERY_KEY_PREFIX) !== 0) continue;
    var parsed = safeJsonParse(allProps[key]);
    var ts = parsed && typeof parsed.ts === "number" ? parsed.ts : 0;
    if (ts === 0 || (nowSec - ts) > DELIVERY_RETENTION_SECONDS) {
      props.deleteProperty(key);
    } else {
      retained.push({ key: key, ts: ts });
    }
  }
  if (retained.length > MAX_DELIVERY_RECORDS) {
    retained.sort(function(a, b) { return a.ts - b.ts; });
    var excess = retained.length - MAX_DELIVERY_RECORDS;
    for (var j = 0; j < excess; j++) {
      props.deleteProperty(retained[j].key);
    }
  }
}

function isPreSendRejectionError(msg) {
  var lower = msg.toLowerCase();
  return (
    lower.indexOf("invoked too many times") !== -1 ||
    lower.indexOf("limit exceeded") !== -1 ||
    lower.indexOf("invalid email") !== -1 ||
    lower.indexOf("invalid argument") !== -1 ||
    lower.indexOf("quota") !== -1
  );
}

function isRetryableMailAppError(msg) {
  var lower = msg.toLowerCase();
  return lower.indexOf("invalid email") === -1 && lower.indexOf("invalid argument") === -1;
}

function safeJsonParse(raw) {
  try {
    return JSON.parse(raw);
  } catch (e) {
    return null;
  }
}

function jsonOutput(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(
    ContentService.MimeType.JSON
  );
}

function errorOutput(code, message, retryable) {
  return jsonOutput({
    success: false,
    code: code,
    retryable: Boolean(retryable),
    message: message
  });
}
