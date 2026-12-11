"""Evaluate approved retrieval with explicitly selected offline or Gemini embeddings."""

import argparse
import hashlib
import json
import math
import tempfile
import time
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.db.base import Base
from app.models import Document, DocumentChunk, DocumentChunkSource, DocumentSegment, User
from app.modules.rag.bm25_retrieval import retrieve_bm25, tokenize
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.dense_retrieval import retrieve_dense
from app.modules.rag.gemini import GeminiEmbeddingProvider
from app.modules.rag.hybrid_retrieval import retrieve_hybrid
from app.modules.rag.providers import (
    EmbeddingConfigurationError,
    EmbeddingInputError,
    EmbeddingProviderError,
)
from app.modules.rag.vector_store import VectorRecord, VectorSource
from evaluation.dataset import load_dataset as load_dataset
from evaluation.dataset import validate_structure
from evaluation.metrics import aggregate, metrics
from evaluation.review import review_counts
from evaluation.schema_v2 import validate_external_processing
from evaluation.validate_benchmark import validate

DEFAULT_DATASET = Path(__file__).parent / "datasets" / "synthetic-v1.json"


class OfflineHashEmbedding:
    """Lexical hash simulation, NOT Gemini or a semantic embedding model."""

    def embed_query(self, text):
        vector = [0.0] * 768
        for token in tokenize(text):
            index = int.from_bytes(hashlib.sha256(token.encode()).digest()[:8], "big") % 768
            vector[index] += 1
        if not any(vector):
            vector[0] = 1
        norm = math.sqrt(sum(x * x for x in vector))
        return [x / norm for x in vector]

    def embed_documents(self, texts, *, titles=None):
        return [self.embed_query(text) for text in texts]


def _embedded_chunks(chunks, provider, settings):
    """Use bounded document batches, with the same formatting as dense indexing."""
    if provider is None:
        for chunk in chunks:
            yield chunk, None
        return
    size = settings.embedding_batch_size
    for start in range(0, len(chunks), size):
        batch = chunks[start : start + size]
        try:
            vectors = provider.embed_documents([chunk["text"] for chunk in batch])
        except EmbeddingProviderError as error:
            raise ValueError(
                f"Document embedding failed: {error.safe_diagnostic()} "
                f"Batch offset={start}, inputs={len(batch)}; no evaluation results produced."
            ) from None
        except EmbeddingInputError:
            raise ValueError(
                "Document embedding failed: invalid_embedding_input; check blank text, Unicode, "
                "document titles and the formatted input byte limit. "
                "No evaluation results produced."
            ) from None
        except EmbeddingConfigurationError:
            raise ValueError(
                "Document embedding failed: embedding_not_configured; "
                "check local provider settings. "
                "No evaluation results produced."
            ) from None
        except Exception:
            raise ValueError(
                "Document embedding failed: unexpected_embedding_error; "
                "no safe provider category available. No evaluation results produced."
            ) from None
        if not isinstance(vectors, (list, tuple)) or len(vectors) != len(batch):
            raise ValueError("Invalid document embedding count")
        for chunk, vector in zip(batch, vectors, strict=True):
            if (
                not isinstance(vector, (list, tuple))
                or len(vector) != settings.embedding_dimensions
                or any(
                    type(value) not in (int, float) or not math.isfinite(value) for value in vector
                )
                or not any(vector)
            ):
                raise ValueError("Invalid document embedding vector")
            yield chunk, vector


def evaluate(
    path=DEFAULT_DATASET,
    *,
    k=3,
    candidates=10,
    clock=time.perf_counter,
    exploratory=False,
    embedding_provider="offline",
    methods=("dense", "bm25", "hybrid"),
):
    if type(k) is not int or type(candidates) is not int or not 1 <= k <= candidates <= 100:
        raise ValueError("Require 1 <= k <= candidates <= 100")
    if type(exploratory) is not bool:
        raise ValueError("exploratory must be a boolean")
    if embedding_provider not in ("offline", "gemini"):
        raise ValueError("Embedding provider must be offline or gemini")
    if (
        not isinstance(methods, (list, tuple))
        or not methods
        or any(method not in ("dense", "bm25", "hybrid") for method in methods)
        or len(set(methods)) != len(methods)
    ):
        raise ValueError("Select unique retrieval methods: dense, bm25, hybrid")
    needs_vectors = any(method != "bm25" for method in methods)
    if embedding_provider == "gemini" and not needs_vectors:
        raise ValueError("BM25-only uses no embeddings; omit --embedding-provider gemini")
    if embedding_provider == "gemini" and exploratory:
        raise ValueError("Gemini evaluation requires official approved input")
    source_bytes = Path(path).read_bytes()
    data = validate_structure(json.loads(source_bytes.decode("utf-8")))
    if not exploratory and data.get("label_status") != "approved":
        raise ValueError(
            "Official evaluation requires approved input; use --exploratory explicitly."
        )
    # Authored benchmarks always receive full evidence and review validation, in either mode.
    if not exploratory or "schema_version" in data or any("review" in q for q in data["queries"]):
        validate(path, data=data)
    counts = review_counts(data["queries"], allow_missing=exploratory)
    if not exploratory and counts["approved"] != len(data["queries"]):
        raise ValueError("Official evaluation requires every question to be approved")
    if embedding_provider == "gemini":
        validate_external_processing(data)
    document_languages = {d["id"]: d.get("language", "unknown") for d in data["documents"]}
    owner_id = uuid5(NAMESPACE_URL, "documind-evaluation-owner")
    live = embedding_provider == "gemini"
    if live:
        try:
            base_config = Settings()
        except Exception:
            raise ValueError(
                "Invalid Gemini configuration; check local environment settings"
            ) from None
        try:
            provider = GeminiEmbeddingProvider(base_config)
        except EmbeddingConfigurationError:
            raise ValueError(
                "Gemini is not configured; set EMBEDDING_API_KEY locally and "
                "ensure EMBEDDING_PROVIDER=gemini"
            ) from None
        except Exception:
            raise ValueError("Gemini client initialization failed") from None
    else:
        base_config = Settings(
            _env_file=None, embedding_model="offline-hash-v1", embedding_dimensions=768
        )
        provider = OfflineHashEmbedding() if needs_vectors else None
    started_at = datetime.now(UTC).isoformat() if live else None
    rows = []
    with tempfile.TemporaryDirectory(prefix="documind-eval-", ignore_cleanup_errors=True) as folder:
        config = base_config.model_copy(
            update={
                "chroma_storage_dir": Path(folder),
                "chroma_collection_name": "evaluation_chunks",
            }
        )
        store = ChromaVectorStore(config) if needs_vectors else None
        engine = create_engine("sqlite://")
        Base.metadata.create_all(engine)
        try:
            with Session(engine) as db:
                db.add(
                    User(
                        id=owner_id,
                        email="benchmark@example.invalid",
                        full_name="Synthetic benchmark",
                        password_hash="not-a-password",
                        is_active=True,
                    )
                )
                db.flush()
                for document in data["documents"]:
                    doc_id = uuid5(owner_id, document["id"])
                    db.add(
                        Document(
                            id=doc_id,
                            user_id=owner_id,
                            original_filename="synthetic.txt",
                            storage_key=str(doc_id),
                            file_extension="txt",
                            mime_type="text/plain",
                            file_size_bytes=0,
                            processing_status="completed",
                        )
                    )
                    db.flush()
                    for ordinal, (chunk, vector) in enumerate(
                        _embedded_chunks(document["chunks"], provider, config)
                    ):
                        segment_id = uuid5(doc_id, chunk["id"])
                        source = VectorSource(
                            segment_id,
                            chunk["source_kind"],
                            chunk["source_index"],
                            chunk["page_number"],
                        )
                        db.add(
                            DocumentSegment(
                                id=segment_id,
                                document_id=doc_id,
                                ordinal=ordinal,
                                text=chunk["text"],
                                source_kind=source.source_kind,
                                source_index=source.source_index,
                                page_number=source.page_number,
                            )
                        )
                        saved = DocumentChunk(
                            id=chunk["id"],
                            document_id=doc_id,
                            ordinal=ordinal,
                            text=chunk["text"],
                            pipeline_version=data["pipeline_version"],
                        )
                        saved.sources.append(
                            DocumentChunkSource(
                                document_id=doc_id,
                                source_segment_id=segment_id,
                                ordinal=0,
                                source_kind=source.source_kind,
                                source_index=source.source_index,
                                page_number=source.page_number,
                            )
                        )
                        db.add(saved)
                        if store is not None:
                            store.upsert(
                                [
                                    VectorRecord(
                                        chunk["id"],
                                        doc_id,
                                        owner_id,
                                        data["pipeline_version"],
                                        chunk["text"],
                                        vector,
                                        (source,),
                                    )
                                ]
                            )
                db.commit()
                for query in data["queries"]:
                    scope = dict(
                        owner_id=owner_id,
                        document_id=uuid5(owner_id, query["document_id"]),
                        pipeline_version=data["pipeline_version"],
                        top_k=candidates,
                    )
                    for method in methods:
                        start = clock()
                        if method == "bm25":
                            found = retrieve_bm25(db, query["text"], **scope)
                        elif method == "dense":
                            found = retrieve_dense(
                                db,
                                query["text"],
                                **scope,
                                provider=provider,
                                store=store,
                                settings=config,
                            )
                        else:
                            found = retrieve_hybrid(
                                db,
                                query["text"],
                                **scope,
                                dense_limit=candidates,
                                bm25_limit=candidates,
                                provider=provider,
                                store=store,
                                settings=config,
                            )
                        elapsed = (clock() - start) * 1000
                        ranked = [
                            {
                                "chunk_id": r.chunk_id,
                                "score": getattr(
                                    r,
                                    "distance",
                                    getattr(r, "score", getattr(r, "rrf_score", None)),
                                ),
                                "score_kind": r.score_kind,
                            }
                            for r in found
                        ]
                        rows.append(
                            dict(
                                query_id=query["id"],
                                document_id=query["document_id"],
                                language=query["language"],
                                document_language=document_languages[query["document_id"]],
                                language_pair=query["language"]
                                + "->"
                                + document_languages[query["document_id"]],
                                language_components=query.get("language_components"),
                                answerability="unanswerable"
                                if not any(query["relevance"].values())
                                else "answerable",
                                category=query["category"],
                                method=method,
                                review_status=query.get("review", {}).get(
                                    "status", "draft_unreviewed"
                                ),
                                ranked=ranked,
                                final_chunk_ids=[r.chunk_id for r in found[:k]],
                                latency_ms=elapsed,
                                metrics=metrics([r.chunk_id for r in found], query["relevance"], k),
                            )
                        )
                        db.rollback()
        finally:
            engine.dispose()
    return dict(
        result_schema_version=2,
        dataset_schema_version=data.get("schema_version"),
        synthetic_documents=sum(d.get("synthetic", True) for d in data["documents"]),
        published_documents=sum(d.get("synthetic") is False for d in data["documents"]),
        dataset_version=data["version"],
        dataset_sha256=hashlib.sha256(source_bytes).hexdigest(),
        evaluation_mode="exploratory" if exploratory else "official",
        review_status_counts=counts,
        label_status=data["label_status"],
        mode=(
            "gemini_live_embeddings"
            if live
            else "offline_hash_simulation_not_gemini"
            if needs_vectors
            else "bm25_lexical_no_embeddings"
        ),
        methods=list(methods),
        embedding_configuration={
            "provider": embedding_provider if needs_vectors else None,
            "model": config.embedding_model if needs_vectors else None,
            "dimensions": config.embedding_dimensions if needs_vectors else None,
            "batch_size": config.embedding_batch_size if needs_vectors else None,
            "max_retries": config.embedding_max_retries if live else None,
            "timeout_seconds": config.embedding_timeout_seconds if live else None,
            "distance": "cosine" if needs_vectors else None,
            "document_format": "title: none | text: ..." if live else None,
            "query_format": "task: search result | query: ..." if live else None,
        },
        started_at=started_at,
        completed_at=datetime.now(UTC).isoformat() if live else None,
        pipeline_version=data["pipeline_version"],
        database_backend="isolated_sqlite",
        vector_backend="temporary_chroma" if needs_vectors else None,
        dependency_versions={name: version(name) for name in ("google-genai", "chromadb")},
        corpus_sha256={
            name: hashlib.sha256((Path(path).parent / name).read_bytes()).hexdigest()
            for name in sorted(
                {
                    c["source_ref"]["path"]
                    for d in data["documents"]
                    for c in d["chunks"]
                    if "source_ref" in c
                }
            )
        },
        k=k,
        candidate_limit=candidates,
        rrf_constant=60,
        rows=rows,
        summary=aggregate(rows),
    )


def report(result):
    lines = [
        (
            "EXPLORATORY — NOT AN OFFICIAL BENCHMARK"
            if result["evaluation_mode"] == "exploratory"
            else "OFFICIAL — APPROVED QUESTIONS ONLY"
        ),
        f"Dataset review label: {result['label_status']}",
        "Question review counts: "
        + ", ".join(f"{key}={value}" for key, value in result["review_status_counts"].items()),
        {
            "gemini_live_embeddings": (
                "GEMINI EMBEDDINGS — approved benchmark; scope and provenance limit conclusions"
            ),
            "offline_hash_simulation_not_gemini": (
                "OFFLINE HASH SIMULATION — not real-world relevance evidence"
            ),
            "bm25_lexical_no_embeddings": "BM25 LEXICAL RETRIEVAL — no embeddings or Gemini calls",
        }[result["mode"]],
        f"Dataset: {result['dataset_version']}; K={result['k']}; "
        f"candidates={result['candidate_limit']}",
        "method recall precision MRR(returned list) nDCG hit_rate empty_accuracy mean_ms",
    ]
    for method, groups in result["summary"].items():
        overall = groups["overall"]
        lines.append(
            method
            + " "
            + " ".join(
                "n/a" if overall[key] is None else f"{overall[key]:.4f}"
                for key in (
                    "recall",
                    "precision",
                    "mrr",
                    "ndcg",
                    "hit_rate",
                    "empty_accuracy",
                    "latency_ms_mean",
                )
            )
        )
    lines.append(
        "Grouped metrics: method group N answerable unanswerable recall precision "
        "MRR nDCG hit_rate empty_accuracy nonempty_rate answerable_empty_rate "
        "returned_count top_k_returned_count"
    )
    for method, groups in result["summary"].items():
        for group, summary in groups.items():
            lines.append(
                f"{method} {group} {summary['queries']} {summary['answerable']} "
                f"{summary.get('unanswerable', summary['queries'] - summary['answerable'])} "
                + " ".join(
                    "n/a" if summary.get(key) is None else f"{summary[key]:.4f}"
                    for key in (
                        "recall",
                        "precision",
                        "mrr",
                        "ndcg",
                        "hit_rate",
                        "empty_accuracy",
                        "nonempty_rate",
                        "answerable_empty_rate",
                        "returned_count",
                        "top_k_returned_count",
                    )
                )
            )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--candidates", type=int, default=10)
    parser.add_argument(
        "--exploratory",
        action="store_true",
        help="Explicitly include unapproved input; outputs are NOT official benchmarks",
    )
    parser.add_argument(
        "--embedding-provider",
        choices=("offline", "gemini"),
        default="offline",
        help="gemini makes external API calls; requires approved data and EMBEDDING_API_KEY",
    )
    parser.add_argument(
        "--methods",
        nargs="+",
        choices=("dense", "bm25", "hybrid"),
        default=["dense", "bm25", "hybrid"],
    )
    args = parser.parse_args()
    if args.output.suffix.lower() != ".json":
        parser.error("Output must be a new .json file")
    if args.output.exists() or args.output.with_suffix(".txt").exists():
        parser.error("Output JSON/TXT already exists; overwriting files is forbidden")
    try:
        result = evaluate(
            args.dataset,
            k=args.k,
            candidates=args.candidates,
            exploratory=args.exploratory,
            embedding_provider=args.embedding_provider,
            methods=args.methods,
        )
    except ValueError as error:
        parser.error(str(error))
    except Exception:
        parser.exit(2, "Evaluation failed; no report saved. Check provider/service availability.\n")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    with args.output.with_suffix(".txt").open("x", encoding="utf-8") as stream:
        stream.write(report(result) + "\n")
    print(report(result))


if __name__ == "__main__":
    main()
