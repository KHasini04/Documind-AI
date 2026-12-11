"""Provider-neutral vector-store data structures and contract."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol
from uuid import UUID


@dataclass(frozen=True, slots=True)
class VectorSource:
    """A chunk's reference to one extracted source segment."""

    segment_id: UUID
    source_kind: str
    source_index: int
    page_number: int | None = None


@dataclass(frozen=True, slots=True)
class VectorRecord:
    """A fully embedded chunk ready for vector persistence."""

    chunk_id: str
    document_id: UUID
    owner_id: UUID
    pipeline_version: str
    text: str
    embedding: Sequence[float]
    sources: Sequence[VectorSource]


@dataclass(frozen=True, slots=True)
class VectorSearchResult:
    """A vector match; distance semantics depend on the configured metric."""

    chunk_id: str
    document_id: UUID
    owner_id: UUID
    pipeline_version: str
    text: str
    distance: float
    sources: tuple[VectorSource, ...]


class VectorStoreError(Exception):
    """A safe vector-store error that never contains raw provider details."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(f"Vector store operation failed ({code}).")


class VectorStoreConfigurationError(VectorStoreError):
    """The persistent collection is incompatible with this embedding setup."""

    def __init__(self) -> None:
        super().__init__("collection_configuration_mismatch")


class VectorValidationError(VectorStoreError, ValueError):
    """A vector record or query is malformed or incompatible."""

    def __init__(self, code: str = "invalid_vector") -> None:
        super().__init__(code)


class VectorStore(Protocol):
    """Storage contract independent of ChromaDB or any specific embedding API."""

    def initialize(self) -> None: ...

    def upsert(self, records: Sequence[VectorRecord]) -> None: ...

    def search(
        self,
        query_embedding: Sequence[float],
        *,
        owner_id: UUID,
        limit: int = 10,
        document_id: UUID | None = None,
        pipeline_version: str | None = None,
    ) -> list[VectorSearchResult]: ...

    def delete_ids(self, ids: Sequence[str], *, owner_id: UUID) -> None: ...

    def delete_document(self, document_id: UUID, *, owner_id: UUID) -> None: ...

    def get_existing_chunk_ids(
        self,
        ids: Sequence[str],
        *,
        owner_id: UUID,
        document_id: UUID,
        pipeline_version: str,
    ) -> set[str]: ...
