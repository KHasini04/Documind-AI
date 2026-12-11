"""Persistent ChromaDB adapter for externally generated chunk embeddings."""

import json
import math
import os
import re
from collections.abc import Sequence
from typing import Any
from uuid import UUID

from app.core.config import Settings, get_settings
from app.modules.rag.vector_store import (
    VectorRecord,
    VectorSearchResult,
    VectorSource,
    VectorStoreConfigurationError,
    VectorStoreError,
    VectorValidationError,
)

_CHUNK_ID_PATTERN = re.compile(r"[0-9a-f]{64}\Z")
_COLLECTION_SCHEMA_VERSION = 1
_DISTANCE_SPACE = "cosine"


class ChromaVectorStore:
    """Persist and query vectors without invoking an embedding implementation."""

    def __init__(self, settings: Settings | None = None, *, client: Any | None = None) -> None:
        self._settings = settings or get_settings()
        self._client = client if client is not None else self._make_client()
        self._collection: Any | None = None

    def _make_client(self) -> Any:
        path = self._settings.chroma_storage_dir
        try:
            path.mkdir(parents=True, exist_ok=True, mode=0o700)
            if os.name != "nt":
                path.chmod(0o700)
            import chromadb
            from chromadb.config import Settings as ChromaSettings

            return chromadb.PersistentClient(
                path=str(path),
                settings=ChromaSettings(anonymized_telemetry=False),
            )
        except Exception:
            raise VectorStoreError("persistent_client_unavailable") from None

    def initialize(self) -> None:
        metadata = {
            "documind_schema_version": _COLLECTION_SCHEMA_VERSION,
            "embedding_model": self._settings.embedding_model,
            "embedding_dimensions": self._settings.embedding_dimensions,
        }
        try:
            collection = self._client.get_or_create_collection(
                name=self._settings.chroma_collection_name,
                metadata=metadata,
                configuration={"hnsw": {"space": _DISTANCE_SPACE}},
                embedding_function=None,
            )
            actual_metadata = collection.metadata or {}
            if any(actual_metadata.get(key) != value for key, value in metadata.items()):
                raise VectorStoreConfigurationError
            actual_space = (collection.configuration or {}).get("hnsw", {}).get("space")
            if actual_space != _DISTANCE_SPACE:
                raise VectorStoreConfigurationError
            self._collection = collection
        except VectorStoreConfigurationError:
            raise
        except Exception:
            raise VectorStoreError("collection_unavailable") from None

    def upsert(self, records: Sequence[VectorRecord]) -> None:
        if not records:
            return
        validated = [self._validate_record(record) for record in records]
        ids = [record.chunk_id for record in validated]
        if len(ids) != len(set(ids)):
            raise VectorValidationError("duplicate_chunk_id")
        collection = self._get_collection()
        self._ensure_existing_ownership(collection, validated)
        batch_size = self._settings.chroma_upsert_batch_size
        for start in range(0, len(validated), batch_size):
            batch = validated[start : start + batch_size]
            try:
                collection.upsert(
                    ids=[record.chunk_id for record in batch],
                    embeddings=[list(record.embedding) for record in batch],
                    documents=[record.text for record in batch],
                    metadatas=[self._metadata(record) for record in batch],
                )
            except Exception:
                raise VectorStoreError("upsert_failed") from None

    def search(
        self,
        query_embedding: Sequence[float],
        *,
        owner_id: UUID,
        limit: int = 10,
        document_id: UUID | None = None,
        pipeline_version: str | None = None,
    ) -> list[VectorSearchResult]:
        vector = self._validate_vector(query_embedding)
        if not isinstance(owner_id, UUID):
            raise VectorValidationError("invalid_owner_id")
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise VectorValidationError("invalid_result_limit")
        where_clauses: list[dict[str, str]] = [{"owner_id": str(owner_id)}]
        if document_id is not None:
            where_clauses.append({"document_id": str(document_id)})
        if pipeline_version is not None:
            if not pipeline_version.strip():
                raise VectorValidationError("invalid_pipeline_version")
            where_clauses.append({"pipeline_version": pipeline_version})
        where: dict[str, Any] = (
            where_clauses[0] if len(where_clauses) == 1 else {"$and": where_clauses}
        )
        try:
            response = self._get_collection().query(
                query_embeddings=[vector],
                n_results=limit,
                where=where,
                include=["documents", "metadatas", "distances"],
            )
        except Exception:
            raise VectorStoreError("search_failed") from None
        return self._parse_search_response(response, owner_id=owner_id)

    def delete_ids(self, ids: Sequence[str], *, owner_id: UUID) -> None:
        if not ids:
            return
        if not isinstance(owner_id, UUID):
            raise VectorValidationError("invalid_owner_id")
        normalized_ids = list(ids)
        if any(
            not isinstance(item, str) or not _CHUNK_ID_PATTERN.fullmatch(item)
            for item in normalized_ids
        ):
            raise VectorValidationError("invalid_chunk_id")
        normalized_ids = list(dict.fromkeys(normalized_ids))
        try:
            self._get_collection().delete(ids=normalized_ids, where={"owner_id": str(owner_id)})
        except Exception:
            raise VectorStoreError("delete_failed") from None

    def delete_document(self, document_id: UUID, *, owner_id: UUID) -> None:
        if not isinstance(document_id, UUID) or not isinstance(owner_id, UUID):
            raise VectorValidationError("invalid_document_owner")
        try:
            self._get_collection().delete(
                where={
                    "$and": [
                        {"document_id": str(document_id)},
                        {"owner_id": str(owner_id)},
                    ]
                }
            )
        except Exception:
            raise VectorStoreError("delete_failed") from None

    def get_existing_chunk_ids(
        self,
        ids: Sequence[str],
        *,
        owner_id: UUID,
        document_id: UUID,
        pipeline_version: str,
    ) -> set[str]:
        if not ids:
            return set()
        normalized_ids = [i for i in ids if isinstance(i, str) and _CHUNK_ID_PATTERN.fullmatch(i)]
        if not normalized_ids:
            return set()
        try:
            collection = self._get_collection()
            existing = collection.get(
                ids=normalized_ids,
                where={
                    "$and": [
                        {"owner_id": str(owner_id)},
                        {"document_id": str(document_id)},
                        {"pipeline_version": pipeline_version},
                    ]
                },
                include=["metadatas"],
            )
            return set(existing.get("ids") or [])
        except Exception:
            return set()

    def _get_collection(self) -> Any:
        if self._collection is None:
            self.initialize()
        return self._collection

    def _validate_record(self, record: VectorRecord) -> VectorRecord:
        if not isinstance(record, VectorRecord):
            raise VectorValidationError("invalid_record")
        if not _CHUNK_ID_PATTERN.fullmatch(record.chunk_id):
            raise VectorValidationError("invalid_chunk_id")
        if not isinstance(record.document_id, UUID) or not isinstance(record.owner_id, UUID):
            raise VectorValidationError("invalid_document_owner")
        if not isinstance(record.pipeline_version, str) or not record.pipeline_version.strip():
            raise VectorValidationError("invalid_pipeline_version")
        if not isinstance(record.text, str) or not record.text.strip():
            raise VectorValidationError("invalid_chunk_text")
        self._validate_vector(record.embedding)
        if not record.sources:
            raise VectorValidationError("missing_source_provenance")
        for source in record.sources:
            if (
                not isinstance(source, VectorSource)
                or not isinstance(source.segment_id, UUID)
                or not isinstance(source.source_kind, str)
                or not source.source_kind.strip()
                or isinstance(source.source_index, bool)
                or not isinstance(source.source_index, int)
                or source.source_index < 1
                or (
                    source.page_number is not None
                    and (
                        isinstance(source.page_number, bool)
                        or not isinstance(source.page_number, int)
                        or source.page_number < 1
                    )
                )
            ):
                raise VectorValidationError("invalid_source_provenance")
        return record

    def _validate_vector(self, vector: Sequence[float]) -> list[float]:
        if not isinstance(vector, Sequence) or isinstance(vector, (str, bytes)):
            raise VectorValidationError("invalid_vector")
        try:
            vector_length = len(vector)
        except (TypeError, ValueError):
            raise VectorValidationError("invalid_vector") from None
        if vector_length != self._settings.embedding_dimensions:
            raise VectorValidationError("dimension_mismatch")
        values: list[float] = []
        for value in vector:
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise VectorValidationError("invalid_vector_values")
            values.append(float(value))
        return values

    def _ensure_existing_ownership(self, collection: Any, records: Sequence[VectorRecord]) -> None:
        try:
            existing = collection.get(
                ids=[record.chunk_id for record in records], include=["metadatas"]
            )
        except Exception:
            raise VectorStoreError("upsert_failed") from None
        for chunk_id, metadata in zip(
            existing.get("ids", []), existing.get("metadatas", []), strict=False
        ):
            candidate = next((record for record in records if record.chunk_id == chunk_id), None)
            if candidate is None:
                raise VectorStoreError("ownership_conflict")
            if not isinstance(metadata, dict) or any(
                metadata.get(field) != value
                for field, value in {
                    "owner_id": str(candidate.owner_id),
                    "document_id": str(candidate.document_id),
                    "pipeline_version": candidate.pipeline_version,
                }.items()
            ):
                raise VectorStoreError("ownership_conflict")

    @staticmethod
    def _metadata(record: VectorRecord) -> dict[str, str | int]:
        first_source = record.sources[0]
        metadata: dict[str, str | int] = {
            "document_id": str(record.document_id),
            "owner_id": str(record.owner_id),
            "chunk_id": record.chunk_id,
            "pipeline_version": record.pipeline_version,
            "source_kind": first_source.source_kind,
            "source_index": first_source.source_index,
            "source_provenance_json": json.dumps(
                [
                    {
                        "segment_id": str(source.segment_id),
                        "source_kind": source.source_kind,
                        "source_index": source.source_index,
                        "page_number": source.page_number,
                    }
                    for source in record.sources
                ],
                ensure_ascii=False,
                separators=(",", ":"),
            ),
        }
        if first_source.page_number is not None:
            metadata["page_number"] = first_source.page_number
        return metadata

    def _parse_search_response(self, response: Any, *, owner_id: UUID) -> list[VectorSearchResult]:
        try:
            ids = response["ids"][0]
            documents = response["documents"][0]
            metadatas = response["metadatas"][0]
            distances = response["distances"][0]
            if not (len(ids) == len(documents) == len(metadatas) == len(distances)):
                raise ValueError
            results = []
            for chunk_id, text, metadata, distance in zip(
                ids, documents, metadatas, distances, strict=True
            ):
                if not isinstance(metadata, dict):
                    raise ValueError
                if metadata.get("owner_id") != str(owner_id):
                    continue
                if not isinstance(text, str) or not math.isfinite(float(distance)):
                    raise ValueError
                document_id = UUID(metadata["document_id"])
                if metadata.get("chunk_id") != chunk_id:
                    raise ValueError
                sources = self._parse_sources(metadata)
                results.append(
                    VectorSearchResult(
                        chunk_id=chunk_id,
                        document_id=document_id,
                        owner_id=owner_id,
                        pipeline_version=metadata["pipeline_version"],
                        text=text,
                        distance=float(distance),
                        sources=sources,
                    )
                )
            return results
        except VectorStoreError:
            raise
        except Exception:
            raise VectorStoreError("invalid_search_response") from None

    @staticmethod
    def _parse_sources(metadata: dict[str, Any]) -> tuple[VectorSource, ...]:
        encoded_sources = metadata.get("source_provenance_json")
        if not isinstance(encoded_sources, str):
            raise ValueError
        decoded = json.loads(encoded_sources)
        if not isinstance(decoded, list) or not decoded:
            raise ValueError
        sources = []
        for value in decoded:
            if not isinstance(value, dict):
                raise ValueError
            sources.append(
                VectorSource(
                    segment_id=UUID(value["segment_id"]),
                    source_kind=value["source_kind"],
                    source_index=value["source_index"],
                    page_number=value.get("page_number"),
                )
            )
        return tuple(sources)
