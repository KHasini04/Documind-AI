"""Interactive local-development password recovery; never mounted as an API route."""

import argparse
import getpass
import sys
import warnings
from datetime import UTC, datetime

from sqlalchemy import create_engine, select, update
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.core.security import password_hash
from app.models import AuthSession, User
from app.modules.password_reset import revoke_resets
from app.schemas.auth import RegistrationRequest


class ResetError(ValueError):
    """Safe messages suitable for the local operator."""


def require_development(settings: Settings) -> None:
    # Settings defaults to development: require an explicit .env/environment value too.
    if "app_env" not in settings.model_fields_set or settings.app_env != "development":
        raise ResetError("Password recovery requires explicitly configured APP_ENV=development.")


def reset_password(db: Session, settings: Settings, email: str, new_password: str) -> None:
    """Stage a reset in a caller-owned transaction. Run with the backend stopped."""
    require_development(settings)
    try:
        validated = RegistrationRequest(
            full_name="Local recovery", email=email, password=new_password
        )
    except ValueError:
        raise ResetError("Enter a valid email and a password of 12 to 128 characters.") from None
    user = db.scalar(select(User).where(User.email == validated.email).with_for_update())
    if user is None or not user.is_active:
        raise ResetError("No active account matches that email. No changes made.")
    revoke_resets(db, user.id)
    encoded = password_hash.hash(validated.password)
    # Preserve even updated_at: this operation changes only the hash and session revocations.
    db.execute(
        update(User)
        .where(User.id == user.id)
        .values(password_hash=encoded, updated_at=User.updated_at)
    )
    db.execute(
        update(AuthSession)
        .where(AuthSession.user_id == user.id, AuthSession.revoked_at.is_(None))
        .values(revoked_at=datetime.now(UTC))
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()  # Deliberately no password/email command-line arguments.
    engine = None
    try:
        settings = get_settings()
        require_development(settings)
        if not sys.stdin.isatty():
            raise ResetError(
                "Run this command in an interactive terminal; piped input is disabled."
            )
        if input("Stop the backend first. Is it stopped? Type yes: ").strip() != "yes":
            raise ResetError("Cancelled. Stop the backend before running recovery.")
        email = input("Registered email: ")
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("New password (12-128 characters): ")
            confirmation = getpass.getpass("Confirm new password: ")
        if password != confirmation:
            raise ResetError("Passwords do not match. No changes made.")
        engine = create_engine(
            str(settings.database_url), echo=False, hide_parameters=True, pool_pre_ping=True
        )
        with Session(engine) as db, db.begin():
            reset_password(db, settings, email, password)
        print("Password reset completed. Refresh sessions revoked. Restart the backend.")
        return 0
    except ResetError as error:
        print(str(error), file=sys.stderr)
    except (KeyboardInterrupt, EOFError, getpass.GetPassWarning):
        print(
            "Recovery cancelled or secure terminal input unavailable. No changes made.",
            file=sys.stderr,
        )
    except Exception:
        # Never print SQL, connection strings, validation inputs, or underlying exceptions.
        print(
            "Password recovery failed. No reset was committed. Check local configuration.",
            file=sys.stderr,
        )
    finally:
        if engine is not None:
            engine.dispose()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
