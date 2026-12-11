import hashlib
import json
from uuid import UUID, uuid4

import pytest
from chromadb import PersistentClient

from app.core.config import Settings
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.vector_store import (
    VectorRecord,
    VectorSource,
    VectorStoreConfigurationError,
    VectorStoreError,
    VectorValidationError,
)

DIMENSIONS = 128


def settings(path, **overrides):
    return Settings(
        _env_file=None,
        embedding_dimensions=DIMENSIONS,
        chroma_storage_dir=path,
        chroma_upsert_batch_size=2,
        **overrides,
    )


def make_record(text="some extracted text", *, owner_id=None, document_id=None, index=1):
    owner = owner_id or uuid4()
    document = document_id or uuid4()
    chunk_id = hashlib.sha256(f"{document}:{index}".encode()).hexdigest()
    return VectorRecord(
        chunk_id=chunk_id,
        document_id=document,
        owner_id=owner,
        pipeline_version="chunker-v1",
        text=text,
        embedding=[float(index)] + [0.0] * (DIMENSIONS - 1),
        sources=(VectorSource(uuid4(), "paragraph", index, index),),
    )


@pytest.fixture
def store(tmp_path):
    instance = ChromaVectorStore(settings(tmp_path / "vectors"))
    instance.initialize()
    return instance


def test_persistent_upsert_search_and_provenance(tmp_path):
    config = settings(tmp_path / "persistent")
    record = make_record()
    ChromaVectorStore(config).upsert([record])

    reopened = ChromaVectorStore(config)
    results = reopened.search(record.embedding, owner_id=record.owner_id)

    assert len(results) == 1
    assert results[0].chunk_id == record.chunk_id
    assert results[0].text == record.text
    assert results[0].sources == record.sources


def test_upsert_batches_and_same_owner_is_idempotent(store):
    records = [make_record(index=index) for index in range(1, 6)]
    store.upsert(records)
    store.upsert(records)

    assert len(store.search(records[0].embedding, owner_id=records[0].owner_id, limit=10)) == 1
    for record in records:
        assert store.search(record.embedding, owner_id=record.owner_id, limit=10)


def test_search_filters_by_owner_document_and_pipeline(store):
    owner = uuid4()
    document = uuid4()
    own = make_record(owner_id=owner, document_id=document)
    other_owner = make_record(owner_id=uuid4(), document_id=document, index=2)
    other_document = make_record(owner_id=owner)
    store.upsert([own, other_owner, other_document])

    matches = store.search(
        own.embedding,
        owner_id=owner,
        document_id=document,
        pipeline_version="chunker-v1",
    )

    assert [item.chunk_id for item in matches] == [own.chunk_id]


def test_search_discards_foreign_owner_response_even_if_store_returns_it(store):
    record = make_record()
    store.upsert([record])
    results = store.search(record.embedding, owner_id=uuid4())
    assert results == []


def test_upsert_refuses_reassigning_an_existing_chunk_to_another_owner(store):
    record = make_record()
    store.upsert([record])
    conflicting = VectorRecord(
        chunk_id=record.chunk_id,
        document_id=record.document_id,
        owner_id=uuid4(),
        pipeline_version=record.pipeline_version,
        text=record.text,
        embedding=record.embedding,
        sources=record.sources,
    )

    with pytest.raises(VectorStoreError) as error:
        store.upsert([conflicting])
    assert error.value.code == "ownership_conflict"


def test_deletion_is_owner_scoped(store):
    owner = uuid4()
    document = uuid4()
    first = make_record(owner_id=owner, document_id=document, index=1)
    second = make_record(owner_id=owner, document_id=document, index=2)
    foreign = make_record(owner_id=uuid4(), document_id=document, index=3)
    store.upsert([first, second, foreign])

    store.delete_ids([first.chunk_id, first.chunk_id], owner_id=uuid4())
    assert store.search(first.embedding, owner_id=owner, limit=10)
    store.delete_document(document, owner_id=owner)

    assert store.search(foreign.embedding, owner_id=foreign.owner_id, limit=10)
    assert store.search(first.embedding, owner_id=owner, limit=10) == []


def test_collection_configuration_mismatch_is_rejected(tmp_path):
    client = PersistentClient(path=str(tmp_path / "wrong-config"))
    client.get_or_create_collection(
        "documind_chunks",
        metadata={
            "documind_schema_version": 1,
            "embedding_model": "different-model",
            "embedding_dimensions": DIMENSIONS,
        },
        configuration={"hnsw": {"space": "cosine"}},
        embedding_function=None,
    )

    with pytest.raises(VectorStoreConfigurationError):
        ChromaVectorStore(settings(tmp_path / "wrong-config"), client=client).initialize()


@pytest.mark.parametrize(
    "change,code",
    [
        (lambda record: {"chunk_id": "bad"}, "invalid_chunk_id"),
        (lambda record: {"embedding": [0.0] * (DIMENSIONS - 1)}, "dimension_mismatch"),
        (lambda record: {"embedding": [float("nan")] * DIMENSIONS}, "invalid_vector_values"),
        (lambda record: {"text": "  "}, "invalid_chunk_text"),
        (
            lambda record: {"sources": (VectorSource(uuid4(), "paragraph", True),)},
            "invalid_source_provenance",
        ),
    ],
)
def test_record_metadata_and_vector_validation(store, change, code):
    original = make_record()
    changed = {field: getattr(original, field) for field in original.__dataclass_fields__}
    changed.update(change(original))
    record = VectorRecord(**changed)

    with pytest.raises(VectorValidationError) as error:
        store.upsert([record])
    assert error.value.code == code


def test_duplicate_ids_in_one_batch_are_rejected(store):
    record = make_record()
    with pytest.raises(VectorValidationError, match="duplicate_chunk_id"):
        store.upsert([record, record])


def test_deletion_and_search_validation(store):
    with pytest.raises(VectorValidationError, match="invalid_chunk_id"):
        store.delete_ids(["not-a-hash"], owner_id=uuid4())
    with pytest.raises(VectorValidationError, match="invalid_result_limit"):
        store.search([0.0] * DIMENSIONS, owner_id=uuid4(), limit=True)


def test_provenance_metadata_keeps_all_sources():
    record = make_record()
    second = VectorSource(uuid4(), "table", 2, None)
    enriched = VectorRecord(
        **{
            field: getattr(record, field)
            for field in record.__dataclass_fields__
            if field != "sources"
        },
        sources=(*record.sources, second),
    )
    metadata = ChromaVectorStore._metadata(enriched)
    assert json.loads(metadata["source_provenance_json"])[1]["source_kind"] == "table"


def test_uuid_helper_is_expected_type():
    assert isinstance(uuid4(), UUID)


@pytest.mark.parametrize(
    "field,value",
    [
        ("embedding_dimensions", 256),
        ("documind_schema_version", 2),
        ("embedding_model", "other-model"),
    ],
)
def test_each_collection_metadata_mismatch(store, field, value):
    metadata = dict(store._collection.metadata)
    metadata[field] = value
    store._collection.modify(metadata=metadata)
    with pytest.raises(VectorStoreConfigurationError):
        ChromaVectorStore(store._settings).initialize()


def test_empty_collection_and_successful_id_deletion(store):
    record = make_record()
    assert store.search(record.embedding, owner_id=record.owner_id) == []
    store.upsert([record])
    store.delete_ids([record.chunk_id], owner_id=record.owner_id)
    assert store.search(record.embedding, owner_id=record.owner_id) == []


@pytest.mark.parametrize(
    "vector", [[], [float("inf")] * DIMENSIONS, [True] * DIMENSIONS, ["bad"] * DIMENSIONS]
)
def test_invalid_queries_are_rejected(store, vector):
    with pytest.raises(VectorValidationError):
        store.search(vector, owner_id=uuid4())


def test_owner_is_required_and_validated(store):
    record = make_record()
    with pytest.raises(TypeError):
        store.search(record.embedding)
    with pytest.raises(VectorValidationError):
        store.search(record.embedding, owner_id=None)


def test_response_guard_rejects_foreign_results(store):
    record = make_record()
    response = {
        "ids": [[record.chunk_id]],
        "documents": [[record.text]],
        "metadatas": [[store._metadata(record)]],
        "distances": [[0.0]],
    }
    assert store._parse_search_response(response, owner_id=uuid4()) == []
