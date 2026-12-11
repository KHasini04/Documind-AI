"""Gemini evaluation wiring with mocked SDK responses; never calls the network."""

import hashlib
import json
import shutil
from datetime import datetime
from types import SimpleNamespace

import pytest

from app.core.config import Settings
from app.modules.rag.gemini import GeminiEmbeddingProvider
from evaluation import runner
from evaluation.review import DEFAULT_WORKING


@pytest.fixture
def approved(tmp_path):
    folder = DEFAULT_WORKING.parent
    name = "multilingual-realistic-v1-approved-academic-q01-q02-q03.json"
    path = tmp_path / name
    shutil.copyfile(folder / name, path)
    shutil.copyfile(
        folder / "multilingual-realistic-v1-corpus.md",
        tmp_path / "multilingual-realistic-v1-corpus.md",
    )
    return path


@pytest.fixture
def mocked_gemini(monkeypatch):
    calls = []
    settings = Settings(
        _env_file=None,
        embedding_api_key="synthetic-test-secret-never-real",
        embedding_provider="gemini",
        embedding_model="gemini-embedding-2",
        embedding_dimensions=768,
        embedding_batch_size=2,
        embedding_max_retries=0,
    )

    class Models:
        def embed_content(self, *, model, contents, config):
            calls.append((model, [c.parts[0].text for c in contents], config.output_dimensionality))
            return SimpleNamespace(
                embeddings=[
                    SimpleNamespace(values=[1.0] + [0.0] * (config.output_dimensionality - 1))
                    for _ in contents
                ]
            )

    monkeypatch.setattr(runner, "Settings", lambda **kwargs: settings.model_copy(update=kwargs))
    monkeypatch.setattr(
        runner,
        "GeminiEmbeddingProvider",
        lambda config: GeminiEmbeddingProvider(config, client=SimpleNamespace(models=Models())),
    )
    return calls


def test_real_adapter_formats_documents_and_multilingual_queries(approved, mocked_gemini):
    original = approved.read_bytes()
    result = runner.evaluate(approved, embedding_provider="gemini", k=2, candidates=3)
    data = json.loads(original)
    documents = [
        text
        for _, texts, _ in mocked_gemini
        for text in texts
        if text.startswith("title: none | text: ")
    ]
    queries = [
        text
        for _, texts, _ in mocked_gemini
        for text in texts
        if text.startswith("task: search result | query: ")
    ]
    assert documents == [
        "title: none | text: " + c["text"] for doc in data["documents"] for c in doc["chunks"]
    ]
    assert queries == [
        prefix + q["text"]
        for q in data["queries"]
        for prefix in ["task: search result | query: "] * 2
    ]
    assert all(
        model == "gemini-embedding-2" and dimensions == 768
        for model, _, dimensions in mocked_gemini
    )
    assert all(len(texts) <= 2 for _, texts, _ in mocked_gemini)
    assert {r["language"] for r in result["rows"]} == {"en", "te", "hi"}
    assert {r["method"] for r in result["rows"]} == {"dense", "bm25", "hybrid"}
    assert result["mode"] == "gemini_live_embeddings"
    assert result["dataset_sha256"] == hashlib.sha256(original).hexdigest()
    assert result["embedding_configuration"]["distance"] == "cosine"
    assert result["embedding_configuration"]["dimensions"] == 768
    assert result["database_backend"] == "isolated_sqlite"
    assert result["vector_backend"] == "temporary_chroma"
    assert datetime.fromisoformat(result["started_at"]).utcoffset() is not None
    assert datetime.fromisoformat(result["completed_at"]) >= datetime.fromisoformat(
        result["started_at"]
    )
    assert "synthetic-test-secret-never-real" not in json.dumps(result)
    assert result["corpus_sha256"]
    assert set(result["dependency_versions"]) == {"google-genai", "chromadb"}
    assert all(r["review_status"] == "approved" for r in result["rows"])
    assert "GEMINI EMBEDDINGS" in runner.report(result)
    assert "OFFLINE HASH SIMULATION" not in runner.report(result)
    assert approved.read_bytes() == original


@pytest.mark.parametrize("methods", [("dense",), ("hybrid",), ("dense", "hybrid")])
def test_method_selection(approved, mocked_gemini, methods):
    result = runner.evaluate(approved, embedding_provider="gemini", methods=methods)
    assert {r["method"] for r in result["rows"]} == set(methods)
    query_calls = [
        texts for _, texts, _ in mocked_gemini if texts[0].startswith("task: search result")
    ]
    assert len(query_calls) == 3 * len(methods)


def test_bm25_only_does_not_construct_any_embedding_or_vector_provider(approved, monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("BM25-only must not build embedding or vector providers")

    monkeypatch.setattr(runner, "OfflineHashEmbedding", forbidden)
    monkeypatch.setattr(runner, "GeminiEmbeddingProvider", forbidden)
    monkeypatch.setattr(runner, "ChromaVectorStore", forbidden)
    result = runner.evaluate(approved, methods=("bm25",))
    assert result["mode"] == "bm25_lexical_no_embeddings"
    assert result["embedding_configuration"]["model"] is None
    assert result["vector_backend"] is None
    assert {row["method"] for row in result["rows"]} == {"bm25"}


def test_missing_key_fails_before_index_or_network(approved, monkeypatch):
    settings = Settings(_env_file=None, embedding_api_key=None, embedding_provider="gemini")
    monkeypatch.setattr(runner, "Settings", lambda: settings)
    monkeypatch.setattr(runner, "ChromaVectorStore", lambda *a: pytest.fail("Must fail first"))
    with pytest.raises(ValueError, match="EMBEDDING_API_KEY"):
        runner.evaluate(approved, embedding_provider="gemini")


@pytest.mark.parametrize("exploratory", [False, True])
def test_unapproved_or_exploratory_input_never_contacts_gemini(monkeypatch, exploratory):
    monkeypatch.setattr(
        runner, "GeminiEmbeddingProvider", lambda *a: pytest.fail("Approval before provider")
    )
    with pytest.raises(ValueError, match="approved"):
        runner.evaluate(DEFAULT_WORKING, embedding_provider="gemini", exploratory=exploratory)


@pytest.mark.parametrize("methods", [(), ("invalid",), ("dense", "dense"), "dense"])
def test_invalid_methods_rejected(approved, methods):
    with pytest.raises(ValueError, match="retrieval methods"):
        runner.evaluate(approved, methods=methods)


def test_reject_misleading_gemini_bm25_only_label(approved):
    with pytest.raises(ValueError, match="BM25-only uses no embeddings"):
        runner.evaluate(approved, embedding_provider="gemini", methods=("bm25",))


@pytest.mark.parametrize("bad", ["count", "dimensions", "nan", "zero"])
def test_invalid_document_embedding_has_no_fallback(approved, monkeypatch, bad):
    class Broken:
        def embed_documents(self, texts):
            if bad == "count":
                return []
            vector = [1.0] + [0.0] * 767
            if bad == "dimensions":
                vector.pop()
            elif bad == "nan":
                vector[0] = float("nan")
            else:
                vector[0] = 0.0
            return [vector for _ in texts]

    monkeypatch.setattr(runner, "GeminiEmbeddingProvider", lambda config: Broken())
    monkeypatch.setattr(runner, "OfflineHashEmbedding", lambda: pytest.fail("No fallback"))
    with pytest.raises(ValueError, match="Invalid document embedding"):
        runner.evaluate(approved, embedding_provider="gemini")


def test_cli_provider_failure_is_safe_and_writes_no_report(approved, monkeypatch, tmp_path, capsys):
    class Broken:
        def embed_documents(self, texts):
            raise RuntimeError("SENSITIVE-KEY-AND-DOCUMENT")

    monkeypatch.setattr(runner, "GeminiEmbeddingProvider", lambda config: Broken())
    output = tmp_path / "failed.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "runner",
            "--dataset",
            str(approved),
            "--embedding-provider",
            "gemini",
            "--output",
            str(output),
        ],
    )
    with pytest.raises(SystemExit) as exc:
        runner.main()
    assert exc.value.code == 2
    captured = capsys.readouterr()
    assert "SENSITIVE-KEY-AND-DOCUMENT" not in captured.out + captured.err
    assert not output.exists()
    assert not output.with_suffix(".txt").exists()


def test_cli_writes_metadata_only_to_new_reports(approved, mocked_gemini, monkeypatch, tmp_path):
    output = tmp_path / "mocked-not-real-evaluation.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "runner",
            "--dataset",
            str(approved),
            "--embedding-provider",
            "gemini",
            "--methods",
            "dense",
            "--output",
            str(output),
        ],
    )
    runner.main()
    saved = json.loads(output.read_text(encoding="utf-8"))
    assert saved["methods"] == ["dense"]
    assert saved["embedding_configuration"]["model"] == "gemini-embedding-2"
    assert output.with_suffix(".txt").exists()
    original = output.read_bytes()
    with pytest.raises(SystemExit):
        runner.main()
    assert output.read_bytes() == original


def test_query_provider_failure_does_not_leak_secret(approved, monkeypatch, tmp_path, capsys):
    class Broken:
        def embed_documents(self, texts):
            return [[1.0] + [0.0] * 767 for _ in texts]

        def embed_query(self, text):
            raise RuntimeError("PRIVATE-QUERY-KEY")

    monkeypatch.setattr(runner, "GeminiEmbeddingProvider", lambda config: Broken())
    output = tmp_path / "failed-query.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "runner",
            "--dataset",
            str(approved),
            "--embedding-provider",
            "gemini",
            "--output",
            str(output),
        ],
    )
    with pytest.raises(SystemExit):
        runner.main()
    captured = capsys.readouterr()
    assert "PRIVATE-QUERY-KEY" not in captured.out + captured.err
    assert not output.exists()


@pytest.mark.parametrize(
    ("status", "expected"),
    [
        (400, "invalid_request"),
        (401, "authentication_failed"),
        (403, "permission_denied"),
        (404, "model_or_endpoint_not_found"),
        (429, "rate_limited"),
        (503, "service_unavailable"),
    ],
)
def test_document_failure_keeps_adapter_category_without_raw_sdk_details(status, expected):
    from google.genai.errors import APIError

    class Models:
        def embed_content(self, **kwargs):
            raise APIError(status, {"error": {"message": "PRIVATE-KEY-AND-CONTENT"}})

    config = Settings(_env_file=None, embedding_max_retries=0)
    provider = GeminiEmbeddingProvider(config, client=SimpleNamespace(models=Models()))
    with pytest.raises(ValueError) as caught:
        list(runner._embedded_chunks([{"text": "private document"}], provider, config))
    message = str(caught.value)
    assert expected in message
    assert f"http_status={status}" in message
    assert "attempts=1" in message
    assert "Batch offset=0, inputs=1" in message
    assert "PRIVATE-KEY-AND-CONTENT" not in message
    assert "private document" not in message
    assert caught.value.__suppress_context__


def test_cli_reports_safe_category_and_no_result_file(approved, monkeypatch, tmp_path, capsys):
    from app.modules.rag.providers import EmbeddingProviderError

    class Failed:
        def embed_documents(self, texts):
            raise EmbeddingProviderError("rate_limited", http_status=429, attempts=3)

    monkeypatch.setattr(runner, "GeminiEmbeddingProvider", lambda config: Failed())
    monkeypatch.setattr(runner, "OfflineHashEmbedding", lambda: pytest.fail("No fallback"))
    output = tmp_path / "failed-diagnostics.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "runner",
            "--dataset",
            str(approved),
            "--embedding-provider",
            "gemini",
            "--output",
            str(output),
        ],
    )
    with pytest.raises(SystemExit) as caught:
        runner.main()
    assert caught.value.code == 2
    captured = capsys.readouterr()
    assert "rate_limited" in captured.err
    assert "http_status=429" in captured.err
    assert "attempts=3" in captured.err
    assert not output.exists() and not output.with_suffix(".txt").exists()


def test_input_error_diagnostic_hides_arbitrary_exception_text():
    from app.modules.rag.providers import EmbeddingInputError

    class Failed:
        def embed_documents(self, texts):
            raise EmbeddingInputError("PRIVATE-KEY-IN-EXCEPTION")

    with pytest.raises(ValueError) as caught:
        list(runner._embedded_chunks([{"text": "text"}], Failed(), Settings(_env_file=None)))
    assert "invalid_embedding_input" in str(caught.value)
    assert "PRIVATE-KEY-IN-EXCEPTION" not in str(caught.value)
