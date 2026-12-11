"""Email delivery interface and adapters.

Re-exports core delivery functions from app.modules.email_delivery.
"""

from app.modules.email_delivery import (
    MOCK_EMAIL_INBOX,
    EmailAmbiguousDelivery,
    EmailPermanentFailure,
    EmailQuotaExceeded,
    EmailUnavailable,
    send_reminder_email,
    send_reset_email,
    validate_email_config,
)

__all__ = [
    "EmailAmbiguousDelivery",
    "EmailPermanentFailure",
    "EmailQuotaExceeded",
    "EmailUnavailable",
    "MOCK_EMAIL_INBOX",
    "send_reminder_email",
    "send_reset_email",
    "validate_email_config",
]
