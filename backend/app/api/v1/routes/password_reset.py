from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.routing import APIRoute
from pydantic import BaseModel, EmailStr, Field, field_validator
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import verify_origin
from app.core.config import Settings, get_settings
from app.db.session import get_db
from app.modules.email_delivery import EmailUnavailable, validate_email_config
from app.modules.password_reset import InvalidReset, complete_reset, rate_allowed, request_reset

GENERIC = (
    "Request accepted. If an active account matches, a reset email will be queued. "
    "Delivery may take a few minutes; this is not a delivery confirmation."
)
UNAVAILABLE = "Password recovery is temporarily unavailable. Please try again later."
INVALID = "This reset link is invalid, expired, or already used. Request a new link."


class SafeResetRoute(APIRoute):
    def get_route_handler(self):
        original = super().get_route_handler()

        async def safe(request: Request):
            try:
                response = await original(request)
            except RequestValidationError:
                response = JSONResponse(
                    status_code=422,
                    content={"detail": "Invalid details; passwords require 12-128 characters."},
                )
            except HTTPException as error:
                response = JSONResponse(
                    status_code=error.status_code,
                    content={"detail": error.detail},
                    headers=error.headers,
                )
            response.headers["Cache-Control"] = "no-store"
            response.headers["Referrer-Policy"] = "no-referrer"
            return response

        return safe


router = APIRouter(prefix="/auth", route_class=SafeResetRoute)


class ForgotRequest(BaseModel):
    email: EmailStr

    @field_validator("email")
    @classmethod
    def normalize(cls, value):
        return str(value).strip().casefold()


class ResetRequest(BaseModel):
    token: str = Field(min_length=43, max_length=43, pattern=r"^[A-Za-z0-9_-]+$", repr=False)
    password: str = Field(min_length=12, max_length=128, repr=False)


def throttle(db: Session, settings: Settings, request: Request, email: str | None = None):
    host = request.client.host if request.client else "unknown"
    allowed = rate_allowed(
        db,
        settings,
        request.url.path,
        host,
        10 if email is not None else 30,
        3600 if email is not None else 900,
    )
    if email is not None:
        # Apply even to unknown accounts; limits cannot be used as an existence oracle.
        allowed = rate_allowed(db, settings, "reset-email", email, 3, 3600) and allowed
    db.commit()
    if not allowed:
        raise HTTPException(
            429, "Too many requests. Please try again later.", headers={"Retry-After": "3600"}
        )


@router.post("/forgot-password", status_code=202)
def forgot_password(
    payload: ForgotRequest,
    request: Request,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
):
    verify_origin(request, settings)
    try:
        validate_email_config(settings)  # Global 503 for every account when unconfigured.
        throttle(db, settings, request, payload.email)
        request_reset(db, payload.email, settings)
        db.commit()
    except (EmailUnavailable, SQLAlchemyError, ValueError):
        db.rollback()
        raise HTTPException(503, UNAVAILABLE) from None
    return {"message": GENERIC}


@router.post("/reset-password")
def reset_password(
    payload: ResetRequest,
    request: Request,
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
):
    verify_origin(request, settings)
    try:
        throttle(db, settings, request)
        complete_reset(db, payload.token, payload.password)
        db.commit()
    except InvalidReset:
        db.rollback()
        raise HTTPException(400, INVALID) from None
    except (SQLAlchemyError, ValueError):
        db.rollback()
        raise HTTPException(503, UNAVAILABLE) from None
    return {"message": "Password reset completed. Sign in with your new password."}
