import hashlib
import secrets
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import jwt
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.models import AuthSession, User

password_hash = PasswordHash.recommended()
ALGORITHM = "HS256"


def signing_key(settings: Settings) -> str:
    secret = settings.auth_secret_key.get_secret_value() if settings.auth_secret_key else ""
    if len(secret.encode("utf-8")) < 32:
        raise ValueError(
            "AUTH_SECRET_KEY must contain at least 32 characters before using authentication"
        )
    return secret


def make_access_token(user_id: UUID, family_id: UUID, settings: Settings) -> tuple[str, int]:
    expires_in = settings.access_token_minutes * 60
    now = datetime.now(UTC)
    token = jwt.encode(
        {
            "sub": str(user_id),
            "sid": str(family_id),
            "iat": now,
            "exp": now + timedelta(seconds=expires_in),
            "jti": secrets.token_urlsafe(16),
            "type": "access",
        },
        signing_key(settings),
        algorithm=ALGORITHM,
    )
    return token, expires_in


def decode_access_token(token: str, settings: Settings) -> tuple[UUID, UUID]:
    claims = jwt.decode(token, signing_key(settings), algorithms=[ALGORITHM])
    if claims.get("type") != "access":
        raise jwt.InvalidTokenError("Invalid access token type")
    return UUID(claims["sub"]), UUID(claims["sid"])


def new_refresh_token() -> str:
    return secrets.token_urlsafe(48)


def hash_refresh_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def issue_session(
    db: Session, user: User, settings: Settings, *, family_id: UUID | None = None
) -> tuple[str, str, int, AuthSession]:
    raw_refresh = new_refresh_token()
    expires_at = datetime.now(UTC) + timedelta(days=settings.refresh_token_days)
    session = AuthSession(
        user_id=user.id,
        family_id=family_id or uuid4(),
        refresh_token_hash=hash_refresh_token(raw_refresh),
        expires_at=expires_at,
    )
    db.add(session)
    db.flush()
    access_token, expires_in = make_access_token(user.id, session.family_id, settings)
    return raw_refresh, access_token, expires_in, session


def active_family_session(db: Session, family_id: UUID) -> AuthSession | None:
    return db.scalar(
        select(AuthSession)
        .where(AuthSession.family_id == family_id, AuthSession.revoked_at.is_(None))
        .limit(1)
    )
