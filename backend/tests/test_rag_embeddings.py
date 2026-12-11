from types import SimpleNamespace

import pytest
from pydantic import SecretStr

from app.core.config import Settings
from app.modules.rag.gemini import GeminiEmbeddingProvider
from app.modules.rag.providers import (
    EmbeddingConfigurationError,
    EmbeddingInputError,
    EmbeddingProviderError,
)

DIMENSIONS = 128


def vector(value: float) -> list[float]:
    return [value] * DIMENSIONS


def response(*vectors: list[float]) -> SimpleNamespace:
    return SimpleNamespace(embeddings=[SimpleNamespace(values=values) for values in vectors])


class FakeModels:
    def __init__(self, results: list[object]):
        self.results = list(results)
        self.calls: list[dict[str, object]] = []

    def embed_content(self, **kwargs: object) -> object:
        self.calls.append(kwargs)
        result = self.results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


class FakeClient:
    def __init__(self, results: list[object]):
        self.models = FakeModels(results)


class ProviderError(Exception):
    def __init__(self, code: int, message: str = "sensitive provider details"):
        self.code = code
        super().__init__(message)


def settings(**overrides: object) -> Settings:
    values = {
        "_env_file": None,
        "embedding_dimensions": DIMENSIONS,
        "embedding_api_key": SecretStr("test-only-not-a-real-key"),
        **overrides,
    }
    return Settings(**values)


def test_document_and_query_embeddings_use_retrieval_instructions_and_dimensions():
    client = FakeClient([response(vector(0.5)), response(vector(0.25))])
    provider = GeminiEmbeddingProvider(settings(), client=client, sleep=lambda _: None)

    document = provider.embed_documents(["hello తెలుగు"], titles=[None])
    query = provider.embed_query("नमस्ते")

    assert document == [vector(0.5)]
    assert query == vector(0.25)
    doc_call, query_call = client.models.calls
    assert doc_call["model"] == "gemini-embedding-2"
    assert doc_call["config"].output_dimensionality == DIMENSIONS
    assert doc_call["contents"][0].parts[0].text == "title: none | text: hello తెలుగు"
    assert query_call["contents"][0].parts[0].text == "task: search result | query: नमस्ते"


def test_batch_embeddings_preserve_input_order_and_split_at_configured_size():
    client = FakeClient([response(vector(1), vector(2)), response(vector(3))])
    provider = GeminiEmbeddingProvider(
        settings(embedding_batch_size=2), client=client, sleep=lambda _: None
    )

    result = provider.embed_documents(["first", "second", "third"])

    assert result == [vector(1), vector(2), vector(3)]
    assert len(client.models.calls) == 2
    assert [part.parts[0].text for part in client.models.calls[0]["contents"]] == [
        "title: none | text: first",
        "title: none | text: second",
    ]
    assert [part.parts[0].text for part in client.models.calls[1]["contents"]] == [
        "title: none | text: third"
    ]


def test_empty_batch_returns_no_vectors_without_provider_call():
    client = FakeClient([])
    provider = GeminiEmbeddingProvider(settings(), client=client)

    assert provider.embed_documents([]) == []
    assert client.models.calls == []


@pytest.mark.parametrize("text", ["", "  "])
def test_empty_text_is_rejected(text: str):
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([]))

    with pytest.raises(EmbeddingInputError):
        provider.embed_query(text)


def test_oversized_formatted_input_is_rejected_without_truncation():
    client = FakeClient([])
    provider = GeminiEmbeddingProvider(settings(), client=client)

    with pytest.raises(EmbeddingInputError, match="safe model input limit"):
        provider.embed_documents(["x" * 8192])
    assert client.models.calls == []


def test_title_count_must_match_text_count():
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([]))

    with pytest.raises(EmbeddingInputError):
        provider.embed_documents(["text"], titles=[])


@pytest.mark.parametrize(
    ("provider_response", "expected_code"),
    [
        (SimpleNamespace(embeddings=None), "invalid_response"),
        (response(vector(1), vector(2)), "invalid_response"),
        (response([1.0] * (DIMENSIONS - 1)), "invalid_dimensions"),
        (response([float("nan")] + [0.0] * (DIMENSIONS - 1)), "invalid_vector_values"),
        (response([float("inf")] + [0.0] * (DIMENSIONS - 1)), "invalid_vector_values"),
    ],
)
def test_invalid_provider_responses_are_rejected(provider_response: object, expected_code: str):
    provider = GeminiEmbeddingProvider(
        settings(), client=FakeClient([provider_response]), sleep=lambda _: None
    )

    with pytest.raises(EmbeddingProviderError) as error:
        provider.embed_documents(["text"])
    assert error.value.code == expected_code


def test_transient_rate_limit_retries_with_bounded_backoff_then_succeeds():
    delays: list[float] = []
    client = FakeClient([ProviderError(429), response(vector(0.75))])
    provider = GeminiEmbeddingProvider(
        settings(embedding_retry_base_seconds=0.5),
        client=client,
        sleep=delays.append,
        random_value=lambda: 0,
    )

    assert provider.embed_query("query") == vector(0.75)
    assert len(client.models.calls) == 2
    assert delays == [0.5]


@pytest.mark.parametrize(
    ("status", "category"),
    [(400, "invalid_request"), (401, "authentication_failed"), (403, "permission_denied")],
)
def test_permanent_invalid_input_or_authentication_failure_is_not_retried(
    status: int, category: str
):
    client = FakeClient([ProviderError(status)])
    provider = GeminiEmbeddingProvider(
        settings(embedding_max_retries=5), client=client, sleep=lambda _: None
    )

    with pytest.raises(EmbeddingProviderError) as error:
        provider.embed_query("query")

    assert error.value.code == category
    assert error.value.diagnostics == {"http_status": status, "attempts": 1}
    assert "sensitive provider details" not in str(error.value)
    assert len(client.models.calls) == 1


def test_transient_failures_stop_after_configured_retry_limit():
    client = FakeClient([ProviderError(503), ProviderError(503), ProviderError(503)])
    provider = GeminiEmbeddingProvider(
        settings(embedding_max_retries=2), client=client, sleep=lambda _: None
    )

    with pytest.raises(EmbeddingProviderError) as error:
        provider.embed_query("query")

    assert error.value.code == "service_unavailable"
    assert len(client.models.calls) == 3


def test_missing_key_fails_only_when_live_client_is_requested():
    with pytest.raises(EmbeddingConfigurationError):
        GeminiEmbeddingProvider(settings(embedding_api_key=None))


@pytest.mark.parametrize(
    ("status", "category", "attempts"),
    [
        (400, "invalid_request", 1),
        (401, "authentication_failed", 1),
        (403, "permission_denied", 1),
        (404, "model_or_endpoint_not_found", 1),
        (429, "rate_limited", 3),
        (500, "service_unavailable", 3),
        (503, "service_unavailable", 3),
    ],
)
def test_sdk_api_error_categories_and_attempts_are_safe(status, category, attempts):
    from google.genai.errors import APIError

    secret = "synthetic-private-key-query-and-url"
    sdk_error = APIError(status, {"error": {"message": secret, "status": secret}})
    client = FakeClient([sdk_error] * attempts)
    provider = GeminiEmbeddingProvider(settings(), client=client, sleep=lambda _: None)
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["synthetic text"])
    error = caught.value
    assert error.code == category
    assert error.diagnostics == {"http_status": status, "attempts": attempts}
    assert f"http_status={status}" in error.safe_diagnostic()
    assert secret not in str(error) + repr(error) + error.safe_diagnostic()
    assert error.__suppress_context__
    assert len(client.models.calls) == attempts


@pytest.mark.parametrize("reason", ["API_KEY_INVALID", "API_KEY_EXPIRED"])
def test_google_http_400_key_rejection_uses_structured_reason_only(reason):
    from google.genai.errors import APIError

    sdk_error = APIError(
        400,
        {
            "error": {
                "message": "private key text",
                "details": [{"reason": reason, "metadata": {"api_key": "private key text"}}],
            }
        },
    )
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([sdk_error]))
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["text"])
    assert caught.value.code == "authentication_failed"
    assert "private key text" not in caught.value.safe_diagnostic()
    assert caught.value.diagnostics["attempts"] == 1


@pytest.mark.parametrize("kind", ["timeout", "connect", "tls", "httpx_timeout", "httpx_connect"])
def test_network_errors_preserve_safe_categories_and_bounded_retry(kind):
    import httpx

    errors = {
        "timeout": TimeoutError("private URL key"),
        "connect": ConnectionError("private URL key"),
        "tls": OSError("private URL key"),
        "httpx_timeout": httpx.ReadTimeout("private URL key"),
        "httpx_connect": httpx.ConnectError("private URL key"),
    }
    client = FakeClient([errors[kind]] * 3)
    provider = GeminiEmbeddingProvider(settings(), client=client, sleep=lambda _: None)
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["text"])
    expected = "timeout" if "timeout" in kind else "connection_error"
    assert caught.value.code == expected
    assert caught.value.diagnostics == {"attempts": 3}
    assert "private URL key" not in caught.value.safe_diagnostic()
    assert len(client.models.calls) == 3


def test_httpx_status_error_is_classified_without_exposing_request_url():
    import httpx

    request = httpx.Request("POST", "https://example.invalid/?key=private-key")
    response_value = httpx.Response(403, request=request)
    error = httpx.HTTPStatusError("private-key", request=request, response=response_value)
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([error]))
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["text"])
    assert caught.value.code == "permission_denied"
    assert caught.value.diagnostics["http_status"] == 403
    assert "private-key" not in caught.value.safe_diagnostic()


def test_unclassified_sdk_error_keeps_raw_details_hidden():
    provider = GeminiEmbeddingProvider(
        settings(), client=FakeClient([RuntimeError("private text, URL and key")])
    )
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["text"])
    assert caught.value.code == "provider_error"
    assert caught.value.diagnostics == {"attempts": 1}
    assert "private text" not in caught.value.safe_diagnostic()


def test_safe_diagnostics_allow_only_known_categories_and_bounded_numbers():
    error = EmbeddingProviderError(
        "private-key",
        http_status="private-key",
        attempts=True,
        expected_count=4,
        actual_count=1,
        secret="private-key",
    )
    assert error.code == "provider_error"
    assert error.diagnostics == {"expected_count": 4, "actual_count": 1}
    assert "private-key" not in error.safe_diagnostic() + str(error)


def test_response_count_and_dimensions_have_numeric_diagnostics():
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([response(vector(1))]))
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["one", "two"])
    assert caught.value.diagnostics == {"expected_count": 2, "actual_count": 1}
    provider = GeminiEmbeddingProvider(settings(), client=FakeClient([response([1.0])]))
    with pytest.raises(EmbeddingProviderError) as caught:
        provider.embed_documents(["one"])
    assert caught.value.diagnostics == {"expected_dimensions": DIMENSIONS, "actual_dimensions": 1}
