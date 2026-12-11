"""Google Gemini Embedding 2 adapter."""

import math
import random
import time
from collections.abc import Callable, Sequence
from typing import Any

from app.core.config import Settings, get_settings
from app.modules.rag.providers import (
    EmbeddingConfigurationError,
    EmbeddingInputError,
    EmbeddingProviderError,
)

MODEL_INPUT_BYTE_LIMIT = 8192
TRANSIENT_STATUS_CODES = frozenset({429, 500, 502, 503, 504})


class GeminiEmbeddingProvider:
    """Embeds each retrieval query or document independently with Gemini Embedding 2.

    The UTF-8 byte limit is a conservative upper bound for text token count. It
    may reject some texts that tokenize to fewer than 8192 tokens, but it will
    never silently truncate source content or intentionally exceed the model
    input limit.
    """

    def __init__(
        self,
        settings: Settings | None = None,
        *,
        client: Any | None = None,
        tracker: Any | None = None,
        sleep: Callable[[float], None] = time.sleep,
        random_value: Callable[[], float] = random.random,
    ) -> None:
        self._settings = settings or get_settings()
        self._sleep = sleep
        self._random_value = random_value
        if tracker is not None:
            self._tracker = tracker
        else:
            from app.modules.rag.quota import get_shared_quota_tracker
            self._tracker = get_shared_quota_tracker(self._settings)
        if self._settings.embedding_provider != "gemini":
            raise EmbeddingConfigurationError("Unsupported embedding provider.")
        if client is None:
            api_key = self._settings.embedding_api_key
            if api_key is None or not api_key.get_secret_value().strip():
                raise EmbeddingConfigurationError("Gemini API key is not configured.")
            from google import genai
            from google.genai import types

            client = genai.Client(
                api_key=api_key.get_secret_value().strip(),
                http_options=types.HttpOptions(
                    timeout=round(self._settings.embedding_timeout_seconds * 1000),
                    retry_options=types.HttpRetryOptions(attempts=1),
                ),
            )
        self._client = client

    def embed_documents(
        self,
        texts: Sequence[str],
        *,
        titles: Sequence[str | None] | None = None,
    ) -> list[list[float]]:
        if not texts:
            return []
        if titles is not None and len(titles) != len(texts):
            raise EmbeddingInputError("Document titles must match the input count.")
        title_values = titles if titles is not None else [None] * len(texts)
        formatted = [
            self._format_document(text, title)
            for text, title in zip(texts, title_values, strict=True)
        ]
        return self._embed_formatted(formatted)

    def embed_query(self, text: str) -> list[float]:
        formatted = self._format_query(text)
        return self._embed_formatted([formatted])[0]

    def _format_document(self, text: str, title: str | None) -> str:
        self._validate_text(text)
        if title is not None and not isinstance(title, str):
            raise EmbeddingInputError("Document titles must be text or None.")
        normalized_title = title.strip() if title and title.strip() else "none"
        if "\n" in normalized_title or "\r" in normalized_title:
            raise EmbeddingInputError("Document titles must be a single line.")
        formatted = f"title: {normalized_title} | text: {text}"
        self._validate_size(formatted)
        return formatted

    def _format_query(self, text: str) -> str:
        self._validate_text(text)
        formatted = f"task: search result | query: {text}"
        self._validate_size(formatted)
        return formatted

    @staticmethod
    def _validate_text(text: str) -> None:
        if not isinstance(text, str) or not text.strip():
            raise EmbeddingInputError("Embedding text must be a non-empty string.")

    @staticmethod
    def _validate_size(formatted: str) -> None:
        try:
            encoded_length = len(formatted.encode("utf-8"))
        except UnicodeEncodeError:
            raise EmbeddingInputError("Embedding input contains invalid Unicode.") from None
        if encoded_length > MODEL_INPUT_BYTE_LIMIT:
            raise EmbeddingInputError("Embedding input exceeds the safe model input limit.")

    def _embed_formatted(self, formatted_inputs: Sequence[str]) -> list[list[float]]:
        from google.genai import types
        from app.modules.rag.quota import batch_by_tokens, estimate_tokens

        results: list[list[float]] = []
        max_batch_tokens = getattr(self._tracker, "max_batch_tokens", 6000)
        batches = batch_by_tokens(
            formatted_inputs,
            max_batch_size=self._settings.embedding_batch_size,
            max_batch_tokens=max_batch_tokens,
        )
        for batch in batches:
            token_cost = sum(estimate_tokens(text) for text in batch)
            if hasattr(self._tracker, "acquire"):
                self._tracker.acquire(token_cost)
            contents = [types.Content(parts=[types.Part.from_text(text=text)]) for text in batch]
            response = self._request_with_retries(contents)
            vectors = self._validate_response(response, expected_count=len(batch))
            results.extend(vectors)
        return results

    def _request_with_retries(self, contents: list[Any]) -> Any:
        from google.genai import types

        max_retries = self._settings.embedding_max_retries
        for attempt in range(max_retries + 1):
            try:
                return self._client.models.embed_content(
                    model=self._settings.embedding_model,
                    contents=contents,
                    config=types.EmbedContentConfig(
                        output_dimensionality=self._settings.embedding_dimensions
                    ),
                )
            except Exception as exc:
                retryable, code = self._classify_error(exc)
                if retryable and attempt < max_retries:
                    base = self._settings.embedding_retry_base_seconds
                    cap = self._settings.embedding_retry_max_seconds
                    delay = min(cap, base * (2**attempt))
                    jitter = min(delay * 0.1, max(0, cap - delay))
                    self._sleep(delay + self._random_value() * jitter)
                    continue
                raise EmbeddingProviderError(
                    code, http_status=self._http_status(exc), attempts=attempt + 1
                ) from None
        raise EmbeddingProviderError("provider_error")  # pragma: no cover

    @staticmethod
    def _http_status(exc: Exception) -> int | None:
        status = getattr(exc, "code", None)
        if type(status) is not int:
            status = getattr(getattr(exc, "response", None), "status_code", None)
        return status if type(status) is int and 100 <= status <= 599 else None

    @staticmethod
    def _key_rejected(exc: Exception) -> bool:
        # Google sometimes returns HTTP 400 for invalid API keys. Inspect only
        # structured reason enums; never parse or expose the provider's message.
        payload = getattr(exc, "details", None)
        if not isinstance(payload, dict):
            return False
        error = payload.get("error", payload)
        if not isinstance(error, dict):
            return False
        details = error.get("details", [])
        if not isinstance(details, list):
            return False
        return any(
            isinstance(detail, dict)
            and detail.get("reason") in ("API_KEY_INVALID", "API_KEY_EXPIRED")
            for detail in details
        )

    @staticmethod
    def _classify_error(exc: Exception) -> tuple[bool, str]:
        status_code = GeminiEmbeddingProvider._http_status(exc)
        if status_code is not None:
            if status_code in (400, 401, 403) and GeminiEmbeddingProvider._key_rejected(exc):
                return False, "authentication_failed"
            if status_code in TRANSIENT_STATUS_CODES:
                return True, "rate_limited" if status_code == 429 else "service_unavailable"
            return False, {
                400: "invalid_request",
                401: "authentication_failed",
                403: "permission_denied",
                404: "model_or_endpoint_not_found",
            }.get(status_code, "provider_error")
        if isinstance(exc, TimeoutError) or any(
            cls.__module__.startswith(("httpx", "httpx2")) and cls.__name__ == "TimeoutException"
            for cls in type(exc).__mro__
        ):
            return True, "timeout"
        if isinstance(exc, (ConnectionError, OSError)) or any(
            cls.__module__.startswith(("httpx", "httpx2"))
            and cls.__name__ in {"ConnectError", "NetworkError", "RemoteProtocolError"}
            for cls in type(exc).__mro__
        ):
            return True, "connection_error"
        return False, "provider_error"

    def _validate_response(self, response: Any, *, expected_count: int) -> list[list[float]]:
        embeddings = getattr(response, "embeddings", None)
        if not isinstance(embeddings, (list, tuple)) or len(embeddings) != expected_count:
            raise EmbeddingProviderError(
                "invalid_response",
                expected_count=expected_count,
                actual_count=len(embeddings) if isinstance(embeddings, (list, tuple)) else None,
            )

        vectors: list[list[float]] = []
        for embedding in embeddings:
            values = getattr(embedding, "values", None)
            if not isinstance(values, (list, tuple)):
                raise EmbeddingProviderError("invalid_response")
            if len(values) != self._settings.embedding_dimensions:
                raise EmbeddingProviderError(
                    "invalid_dimensions",
                    expected_dimensions=self._settings.embedding_dimensions,
                    actual_dimensions=len(values),
                )
            if any(
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                for value in values
            ):
                raise EmbeddingProviderError("invalid_vector_values")
            vectors.append([float(value) for value in values])
        return vectors
