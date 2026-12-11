"""Provider-neutral interfaces and safe application errors for embeddings."""

from collections.abc import Sequence
from typing import Protocol


class EmbeddingError(Exception):
    """Base class for safe, application-level embedding errors."""

    code = "embedding_error"


class EmbeddingConfigurationError(EmbeddingError):
    """The embedding provider is not configured correctly."""

    code = "embedding_not_configured"


class EmbeddingInputError(EmbeddingError, ValueError):
    """An embedding input cannot be processed safely."""

    code = "invalid_embedding_input"


class EmbeddingProviderError(EmbeddingError):
    """Allowlisted diagnostics only; never retain provider messages, URLs or payloads."""

    _HINTS = {
        "provider_error": (
            "Unclassified provider or SDK failure; check SDK/configuration locally."
        ),
        "authentication_failed": (
            "Credentials were rejected; check the local API key and restrictions."
        ),
        "permission_denied": ("Access denied; check API/project permissions and model access."),
        "invalid_request": ("Request rejected; check model support, input format and dimensions."),
        "model_or_endpoint_not_found": (
            "Requested model or endpoint was not found; check model availability."
        ),
        "rate_limited": ("Rate limit or quota exhausted; check quota/billing before retrying."),
        "service_unavailable": ("Provider service is temporarily unavailable."),
        "timeout": ("Request timed out; check connectivity and configured timeout."),
        "connection_error": ("Connection failed; check DNS, proxy, TLS and network access."),
        "invalid_response": ("Provider returned an unexpected embedding response or count."),
        "invalid_dimensions": ("Returned vector dimensions do not match configured dimensions."),
        "invalid_vector_values": ("Provider returned non-finite or non-numeric vector values."),
    }
    _DETAIL_FIELDS = {
        "http_status",
        "attempts",
        "expected_count",
        "actual_count",
        "expected_dimensions",
        "actual_dimensions",
    }

    def __init__(self, code: str = "provider_error", **details: int | None) -> None:
        self.code = code if isinstance(code, str) and code in self._HINTS else "provider_error"
        self.diagnostics = {
            key: value
            for key, value in details.items()
            if key in self._DETAIL_FIELDS
            and type(value) is int
            and 0 <= value <= 100000
            and (key != "http_status" or 100 <= value <= 599)
        }
        super().__init__(f"Embedding provider request failed ({self.code}).")

    def safe_diagnostic(self) -> str:
        """Fixed vocabulary and bounded integers; never stringify the original exception."""
        code = self.code if self.code in self._HINTS else "provider_error"
        details = ", ".join(
            f"{key}={value}"
            for key, value in self.diagnostics.items()
            if key in self._DETAIL_FIELDS and type(value) is int and 0 <= value <= 100000
        )
        suffix = f" ({details})" if details else ""
        return f"{code}{suffix}: {self._HINTS[code]}"


class EmbeddingProvider(Protocol):
    """Embedding interface consumed by future indexing and query pipelines."""

    def embed_documents(
        self,
        texts: Sequence[str],
        *,
        titles: Sequence[str | None] | None = None,
    ) -> list[list[float]]: ...

    def embed_query(self, text: str) -> list[float]: ...
