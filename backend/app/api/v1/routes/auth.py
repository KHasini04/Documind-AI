from datetime import UTC, datetime

import jwt
from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.core.rate_limit import rate_limit
from app.core.security import (
    active_family_session,
    decode_access_token,
    hash_refresh_token,
    issue_session,
    password_hash,
    signing_key,
)
from app.db.session import get_db
from app.models import AuthSession, User
from app.schemas.auth import (
    LoginRequest,
    ProfileUpdateRequest,
    RegistrationRequest,
    TokenResponse,
    UserResponse,
)

router = APIRouter(prefix="/auth")
bearer = HTTPBearer(auto_error=False)
_dummy_password_hash = password_hash.hash("non-user-login-timing-placeholder")
_generic_auth_error = "Invalid email or password."


def verify_origin(request: Request, settings: Settings) -> None:
    origin = request.headers.get("origin")
    if origin and origin.rstrip("/") not in settings.cors_origins:
        raise HTTPException(status_code=403, detail="Request origin is not allowed.")


def set_refresh_cookie(response: Response, token: str, settings: Settings) -> None:
    response.set_cookie(
        key=settings.auth_cookie_name,
        value=token,
        httponly=True,
        secure=settings.app_env.casefold() in {"production", "prod"},
        samesite="strict",
        path="/api/v1/auth",
        max_age=settings.refresh_token_days * 24 * 60 * 60,
    )


def clear_refresh_cookie(response: Response, settings: Settings) -> None:
    response.delete_cookie(
        key=settings.auth_cookie_name,
        httponly=True,
        secure=settings.app_env.casefold() in {"production", "prod"},
        samesite="strict",
        path="/api/v1/auth",
    )


def auth_settings(settings: Settings) -> str:
    try:
        return signing_key(settings)
    except ValueError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> User:
    if credentials is None or credentials.scheme.casefold() != "bearer":
        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        user_id, family_id = decode_access_token(credentials.credentials, settings)
    except (jwt.InvalidTokenError, ValueError, KeyError) as error:
        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
            headers={"WWW-Authenticate": "Bearer"},
        ) from error

    session = active_family_session(db, family_id)
    user = db.get(User, user_id)
    if session is None or session.user_id != user_id or user is None or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(rate_limit(8, 3600))],
)
def register(
    payload: RegistrationRequest,
    request: Request,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> User:
    verify_origin(request, settings)
    auth_settings(settings)
    user = User(
        email=str(payload.email),
        full_name=payload.full_name,
        password_hash=password_hash.hash(payload.password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if db.scalar(select(User.id).where(User.email == user.email)) is not None:
            raise HTTPException(
                status_code=409, detail="An account with this email already exists."
            ) from error
        raise
    db.refresh(user)
    return user


@router.post(
    "/login",
    response_model=TokenResponse,
    dependencies=[Depends(rate_limit(8, 60))],
)
def login(
    payload: LoginRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> TokenResponse:
    verify_origin(request, settings)
    auth_settings(settings)
    user = db.scalar(select(User).where(User.email == str(payload.email)).with_for_update())
    encoded_password = user.password_hash if user else _dummy_password_hash
    valid_password = password_hash.verify(payload.password, encoded_password)
    if user is None or not valid_password or not user.is_active:
        raise HTTPException(status_code=401, detail=_generic_auth_error)

    user.last_login_at = datetime.now(UTC)
    raw_refresh, access_token, expires_in, _ = issue_session(db, user, settings)
    db.commit()
    set_refresh_cookie(response, raw_refresh, settings)
    return TokenResponse(
        access_token=access_token,
        expires_in=expires_in,
        user=UserResponse.model_validate(user),
    )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    dependencies=[Depends(rate_limit(30, 60))],
)
def refresh(
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> TokenResponse:
    verify_origin(request, settings)
    auth_settings(settings)
    raw_refresh = request.cookies.get(settings.auth_cookie_name)
    if not raw_refresh:
        raise HTTPException(status_code=401, detail="Authentication required.")
    # Serialize with password reset: always lock the user before the refresh row.
    owner_id = db.scalar(
        select(AuthSession.user_id).where(
            AuthSession.refresh_token_hash == hash_refresh_token(raw_refresh)
        )
    )
    if owner_id is None:
        raise HTTPException(status_code=401, detail="Authentication required.")
    db.scalar(select(User).where(User.id == owner_id).with_for_update())
    current = db.scalar(
        select(AuthSession)
        .where(AuthSession.refresh_token_hash == hash_refresh_token(raw_refresh))
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    if current is None:
        raise HTTPException(status_code=401, detail="Authentication required.")
    if current.revoked_at is not None:
        db.execute(
            update(AuthSession)
            .where(AuthSession.family_id == current.family_id, AuthSession.revoked_at.is_(None))
            .values(revoked_at=datetime.now(UTC))
        )
        db.commit()
        raise HTTPException(status_code=401, detail="Authentication required.")
    now = datetime.now(UTC)
    expires_at = current.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=UTC)
    user = db.get(User, current.user_id)
    if expires_at <= now or user is None or not user.is_active:
        current.revoked_at = now
        db.commit()
        raise HTTPException(status_code=401, detail="Authentication required.")

    current.revoked_at = now
    raw_next, access_token, expires_in, next_session = issue_session(
        db, user, settings, family_id=current.family_id
    )
    current.replaced_by_id = next_session.id
    db.commit()
    set_refresh_cookie(response, raw_next, settings)
    return TokenResponse(
        access_token=access_token,
        expires_in=expires_in,
        user=UserResponse.model_validate(user),
    )


@router.get("/me", response_model=UserResponse)
def get_me(user: User = Depends(get_current_user)) -> User:
    return user


@router.patch("/me", response_model=UserResponse)
def update_me(
    payload: ProfileUpdateRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> User:
    user.full_name = payload.full_name
    user.mark_updated()
    db.commit()
    db.refresh(user)
    return user


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> Response:
    verify_origin(request, settings)
    raw_refresh = request.cookies.get(settings.auth_cookie_name)
    if raw_refresh:
        current = db.scalar(
            select(AuthSession).where(
                AuthSession.refresh_token_hash == hash_refresh_token(raw_refresh)
            )
        )
        if current is not None:
            db.execute(
                update(AuthSession)
                .where(AuthSession.family_id == current.family_id, AuthSession.revoked_at.is_(None))
                .values(revoked_at=datetime.now(UTC))
            )
            db.commit()
    clear_refresh_cookie(response, settings)
    response.status_code = status.HTTP_204_NO_CONTENT
    return response
