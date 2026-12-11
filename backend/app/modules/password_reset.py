"""Caller-owned transactions, with per-user serialization for every reset operation."""

import hashlib
import hmac
import secrets
from datetime import UTC, datetime, timedelta

from sqlalchemy import case, select, update
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.security import password_hash, signing_key
from app.models import AuthSession, User
from app.models.password_reset import PasswordReset, ResetRateBucket
from app.modules.email_delivery import EmailUnavailable, send_reset_email


class InvalidReset(Exception):
    pass


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def utc(value: datetime) -> datetime:
    return value.replace(tzinfo=UTC) if value.tzinfo is None else value


def rate_allowed(
    db: Session, settings: Settings, scope: str, value: str, limit: int, seconds: int
) -> bool:
    key = hmac.new(
        signing_key(settings).encode(), f"{scope}:{value}".encode(), hashlib.sha256
    ).hexdigest()
    window = int(datetime.now(UTC).timestamp()) // seconds * seconds
    if db.bind.dialect.name == "postgresql":
        from sqlalchemy.dialects.postgresql import insert
    else:
        from sqlalchemy.dialects.sqlite import insert
    statement = insert(ResetRateBucket).values(key=key, window=window, count=1)
    statement = statement.on_conflict_do_update(
        index_elements=[ResetRateBucket.key],
        set_={
            "window": window,
            "count": case((ResetRateBucket.window != window, 1), else_=ResetRateBucket.count + 1),
        },
    ).returning(ResetRateBucket.count)
    return db.scalar(statement) <= limit


def revoke_resets(db: Session, user_id) -> None:
    db.execute(
        update(PasswordReset)
        .where(
            PasswordReset.user_id == user_id,
            PasswordReset.status.in_(["pending", "sent", "failed"]),
        )
        .values(status="revoked", token_hash=None)
    )


def request_reset(db: Session, email: str, settings: Settings) -> None:
    user = db.scalar(select(User).where(User.email == email).with_for_update())
    if user is None or not user.is_active:
        return
    revoke_resets(db, user.id)
    now = datetime.now(UTC)
    db.add(
        PasswordReset(
            user_id=user.id,
            expires_at=now + timedelta(minutes=settings.password_reset_minutes),
            next_attempt_at=now,
        )
    )
    db.flush()


def complete_reset(db: Session, token: str, new_password: str) -> None:
    if not 12 <= len(new_password) <= 128:
        raise InvalidReset
    user_id = db.scalar(
        select(PasswordReset.user_id).where(PasswordReset.token_hash == token_digest(token))
    )
    if user_id is None:
        raise InvalidReset
    user = db.scalar(
        select(User)
        .where(User.id == user_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    record = db.scalar(
        select(PasswordReset)
        .where(PasswordReset.token_hash == token_digest(token))
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    now = datetime.now(UTC)
    if (
        user is None
        or not user.is_active
        or record is None
        or record.status != "sent"
        or utc(record.expires_at) <= now
    ):
        raise InvalidReset
    user.password_hash = password_hash.hash(new_password)
    record.status = "used"
    record.consumed_at = now
    db.flush()
    revoke_resets(db, user.id)
    db.execute(
        update(AuthSession)
        .where(AuthSession.user_id == user.id, AuthSession.revoked_at.is_(None))
        .values(revoked_at=now)
    )
    db.flush()


def deliver_one(db: Session, settings: Settings, sender=send_reset_email) -> str:
    """Lock user before token, like reset/login/refresh. Caller commits after delivery.

    A crash rolls back to pending; retries generate a fresh token. Never persist raw tokens.
    """
    now = datetime.now(UTC)
    user = db.scalar(
        select(User)
        .where(
            User.id.in_(
                select(PasswordReset.user_id).where(
                    PasswordReset.status == "pending",
                    PasswordReset.next_attempt_at <= now,
                )
            )
        )
        .order_by(User.id)
        .limit(1)
        .with_for_update(skip_locked=True)
    )
    if user is None:
        return "idle"
    record = db.scalar(
        select(PasswordReset)
        .where(
            PasswordReset.user_id == user.id,
            PasswordReset.status == "pending",
            PasswordReset.next_attempt_at <= now,
        )
        .order_by(PasswordReset.created_at)
        .with_for_update()
    )
    if record is None:
        return "idle"
    if not user.is_active or utc(record.expires_at) <= now:
        record.status = "revoked"
        record.token_hash = None
        return "expired"
    token = secrets.token_urlsafe(32)
    record.token_hash = token_digest(token)
    record.attempts += 1
    try:
        sender(settings, user.email, token)
    except EmailUnavailable:
        record.token_hash = None
        record.last_error = "email_delivery_failed"
        record.status = "failed" if record.attempts >= 3 else "pending"
        record.next_attempt_at = now + timedelta(seconds=60 * record.attempts)
        return "delivery_failed"
    record.status = "sent"
    record.last_error = None
    return "accepted"
