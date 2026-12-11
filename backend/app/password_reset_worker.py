"""Run as a supervised process: python -m app.password_reset_worker [--once]."""

import argparse
import time
from datetime import UTC, datetime, timedelta

from sqlalchemy import create_engine, delete
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.password_reset import PasswordReset, ResetRateBucket
from app.modules.email_delivery import validate_email_config
from app.modules.password_reset import deliver_one


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--once", action="store_true")
    args = parser.parse_args()
    engine = None
    try:
        settings = get_settings()
        validate_email_config(settings)
        engine = create_engine(str(settings.database_url), hide_parameters=True, pool_pre_ping=True)
        while True:
            with Session(engine) as db, db.begin():
                result = deliver_one(db, settings)
            # Only fixed status codes; never exception details or account/token identifiers.
            if result != "idle":
                print(f"password_reset_email: {result}", flush=True)
            if result == "idle":
                with Session(engine) as db, db.begin():
                    cutoff = datetime.now(UTC) - timedelta(days=2)
                    db.execute(
                        delete(ResetRateBucket).where(
                            ResetRateBucket.window < int(cutoff.timestamp())
                        )
                    )
                    db.execute(delete(PasswordReset).where(PasswordReset.expires_at < cutoff))
            if args.once:
                return 1 if result == "delivery_failed" else 0
            if result == "idle":
                time.sleep(2)
    except KeyboardInterrupt:
        return 0
    except Exception:
        print(
            "password_reset_email: worker_unavailable; check configuration and database", flush=True
        )
        return 1
    finally:
        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    raise SystemExit(main())
