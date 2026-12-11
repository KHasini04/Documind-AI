"""All documents/approvals below are invented test fixtures in temporary directories."""

import copy
import hashlib
import json

import pytest

from evaluation import runner
from evaluation.export_approved import export_approved
from evaluation.metrics import aggregate, metrics
from evaluation.schema_v2 import validate_external_processing
from evaluation.validate_benchmark import validate


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


@pytest.fixture
def native(tmp_path, monkeypatch):
    # No real provider can be constructed by these tests.
    monkeypatch.setattr(
        runner, "GeminiEmbeddingProvider", lambda *a, **k: pytest.fail("Live provider forbidden")
    )
    data = dict(
        schema_version=2,
        version="synthetic-native-tests",
        pipeline_version="benchmark-v1",
        label_status="approved",
        grade_scale={"0": "irrelevant", "1": "partially relevant", "2": "highly relevant"},
        documents=[],
        queries=[],
    )
    texts = {
        "te": ["గ్రంథాలయం ఉదయం తెరుస్తుంది.", "పుస్తకాలు ఇక్కడ ఉన్నాయి."],
        "hi": ["पुस्तकालय सुबह खुलता है।", "पुस्तकें यहाँ हैं।"],
    }
    for language, pieces in texts.items():
        text = "\n".join(pieces)
        name = language + ".txt"
        (tmp_path / name).write_bytes(text.encode())
        chunks, start = [], 0
        for ordinal, piece in enumerate(pieces):
            key = digest(f"{data['version']}\n{language}\n{ordinal}\n{piece}".encode())
            chunks.append(
                dict(
                    id=key,
                    label=f"{language}-c{ordinal}",
                    text=piece,
                    ordinal=ordinal,
                    source_kind="paragraph",
                    source_index=ordinal + 1,
                    page_number=None,
                    source_ref=dict(path=name, start=start, end=start + len(piece)),
                )
            )
            start += len(piece) + 1
        data["documents"].append(
            dict(
                id=language,
                language=language,
                original_language=language,
                title="Invented test document",
                synthetic=True,
                synthetic_note="Generated only for isolated automated tests.",
                corpus=dict(
                    path=name,
                    sha256=digest(text.encode()),
                    encoding="utf-8",
                    newline="LF",
                    unicode_normalization="none",
                    offset_unit="unicode_code_point",
                    document_start=0,
                    document_end=len(text),
                ),
                chunks=chunks,
            )
        )
        for query_language in ("en", "te", "hi", "mixed"):
            for absent in (False, True):
                qid = f"{language}-{query_language}-{absent}"
                positive = {} if absent else {chunks[0]["id"]: 2}
                data["queries"].append(
                    dict(
                        id=qid,
                        document_id=language,
                        language=query_language,
                        language_components=["en", "te"]
                        if query_language == "mixed"
                        else [query_language],
                        text=(
                            {
                                "en": "What time does the library open?",
                                "te": "గ్రంథాలయం ఎప్పుడు తెరుస్తుంది?",
                                "hi": "पुस्तकालय कब खुलता है?",
                                "mixed": "Library ఎప్పుడు తెరుస్తుంది?",
                            }[query_language]
                            if not absent
                            else {
                                "en": "What is the bus fare?",
                                "te": "బస్సు ఛార్జీ ఎంత?",
                                "hi": "बस किराया कितना है?",
                                "mixed": "Bus ఛార్జీ ఎంత?",
                            }[query_language]
                        )
                        + " "
                        + qid,
                        category="no_evidence" if absent else "reference_keyword",
                        relevance={c["id"]: positive.get(c["id"], 0) for c in chunks},
                        expected_relevant_chunk_ids=list(positive),
                        no_evidence=absent,
                        no_evidence_reason="Invented absent information." if absent else None,
                        evidence=[]
                        if absent
                        else [
                            dict(
                                chunk_id=chunks[0]["id"],
                                quote=pieces[0],
                                source_ref=copy.deepcopy(chunks[0]["source_ref"]),
                                explanation="Invented fixture support.",
                            )
                        ],
                        review=dict(
                            status="approved",
                            reviewer="Synthetic test reviewer",
                            reviewed_at="2026-01-01T12:00:00+05:30",
                            notes="Test-only approval.",
                            history=[],
                        ),
                    )
                )
    path = tmp_path / "native.json"
    save(path, data)
    return path, data


def published_fixture(native):
    path, data = native
    doc = data["documents"][0]
    doc["synthetic"] = False  # Exercise real-source schema with INVENTED text/metadata only.
    doc["language_verification"] = dict(
        status="verified",
        reviewer="Test reviewer",
        verified_at="2026-01-01T12:00:00+05:30",
        basis="Invented original Telugu fixture",
        evidence_url="https://example.invalid/origin",
    )
    doc["publication"] = dict(
        authors=["Invented author"],
        publisher="Invented publisher",
        publication_date="2026-01",
        publication_date_precision="month",
        source_url="https://example.invalid/article",
        upstream_url=None,
        publication_kind="original",
    )
    doc["rights"] = dict(
        status="verified",
        reviewer="Test reviewer",
        verified_at="2026-01-01T12:00:00+05:30",
        rights_holder="Invented author",
        license_id="CC0-1.0",
        license_url="https://example.invalid/license",
        permission_reference=None,
        evidence=["Invented test permission; not an actual clearance."],
        conditions=[],
        allowed_uses=dict(
            local_storage=True,
            text_redistribution=True,
            transcription=True,
            external_embedding_processing=True,
        ),
    )
    doc["source_artifact"] = dict(
        local_file="te.txt",
        sha256=doc["corpus"]["sha256"],
        media_type="text/plain",
        acquired_at="2026-01-01T12:00:00+05:30",
    )
    doc["scope"] = dict(kind="complete_article", start_anchor="గ్రంథాలయం", end_anchor="ఉన్నాయి.")
    doc["extraction"] = dict(
        method="publisher_unicode",
        verified=True,
        reviewer="Test reviewer",
        verified_at="2026-01-01T12:00:00+05:30",
        correction_history=[],
    )
    return path, data


def test_native_validation_and_export_preserve_sources(native):
    path, data = native
    original = path.read_bytes()
    result = validate(path)
    assert result["document_languages"] == {"te": 1, "hi": 1}
    assert result["languages"] == {"en": 4, "te": 4, "hi": 4, "mixed": 4}
    assert result["no_evidence"] == 8
    exported = export_approved(path, path.with_name("approved.json"))
    assert exported["documents"] == data["documents"]
    assert exported["queries"] == data["queries"]
    assert path.read_bytes() == original


def test_published_schema_accepts_test_metadata(native):
    path, data = published_fixture(native)
    assert validate(path, data=data)["queries"] == 16
    validate_external_processing(data)


@pytest.mark.parametrize(
    "field,value",
    [
        ("language", "xx"),
        ("original_language", "en"),
        ("synthetic", 1),
        ("title", " "),
        ("synthetic_note", ""),
    ],
)
def test_document_fields(native, field, value):
    path, data = native
    data["documents"][0][field] = value
    with pytest.raises(ValueError):
        validate(path, data=data)


@pytest.mark.parametrize(
    "key,value",
    [
        ("sha256", "0" * 64),
        ("document_end", 1),
        ("document_start", -1),
        ("offset_unit", "bytes"),
        ("path", "../te.txt"),
        ("unicode_normalization", "NFC"),
    ],
)
def test_corpus_integrity(native, key, value):
    path, data = native
    data["documents"][0]["corpus"][key] = value
    with pytest.raises(ValueError):
        validate(path, data=data)


@pytest.mark.parametrize(
    "mutation",
    [
        "quote",
        "id",
        "span",
        "language",
        "components",
        "missing_grade",
        "no_evidence",
        "reason",
        "approval",
        "schema",
        "boolean_schema",
    ],
)
def test_invalid_evidence_and_query(native, mutation):
    path, data = native
    q = data["queries"][0]
    c = data["documents"][0]["chunks"][0]
    if mutation == "quote":
        q["evidence"][0]["quote"] = "invented not in source"
    elif mutation == "id":
        c["id"] = "0" * 64
    elif mutation == "span":
        c["source_ref"]["end"] -= 1
    elif mutation == "language":
        q["language"] = "xx"
    elif mutation == "components":
        q["language"] = "mixed"
        q["language_components"] = ["te", "te"]
    elif mutation == "missing_grade":
        q["relevance"].pop(data["documents"][0]["chunks"][1]["id"])
    elif mutation == "no_evidence":
        q["no_evidence"] = True
        q["category"] = "no_evidence"
    elif mutation == "reason":
        data["queries"][1]["no_evidence_reason"] = " "
    elif mutation == "approval":
        q["review"]["reviewed_at"] = None
    else:
        data["schema_version"] = True if mutation == "boolean_schema" else 3
    with pytest.raises(ValueError):
        validate(path, data=data)


@pytest.mark.parametrize(
    "section,key,value",
    [
        ("language_verification", "status", "unverified"),
        ("language_verification", "basis", ""),
        ("publication", "authors", "Author"),
        ("publication", "publisher", ""),
        ("publication", "source_url", "file:///secret"),
        ("publication", "source_url", "https://user:secret@example.invalid/a"),
        ("publication", "publication_kind", "unknown"),
        ("publication", "publication_date", "2026-99"),
        ("publication", "publication_date_precision", "day"),
        ("rights", "status", "unresolved"),
        ("rights", "evidence", []),
        ("rights", "rights_holder", ""),
        ("rights", "license_url", None),
        ("source_artifact", "sha256", "0" * 64),
        ("source_artifact", "acquired_at", "2026-01-01"),
        ("scope", "kind", "excerpt"),
        ("extraction", "verified", False),
        ("extraction", "correction_history", [{}]),
    ],
)
def test_published_metadata_failures(native, section, key, value):
    path, data = published_fixture(native)
    data["documents"][0][section][key] = value
    with pytest.raises(ValueError):
        validate(path, data=data)


def test_permissions_and_external_gate_before_provider(native):
    path, data = published_fixture(native)
    uses = data["documents"][0]["rights"]["allowed_uses"]
    uses["local_storage"] = False
    with pytest.raises(ValueError, match="permission"):
        validate(path, data=data)
    uses["local_storage"] = True
    uses["external_embedding_processing"] = None
    assert validate(path, data=data)["queries"] == 16
    save(path, data)
    with pytest.raises(ValueError, match="External embedding"):
        runner.evaluate(path, embedding_provider="gemini")
    uses["transcription"] = False
    data["documents"][0]["extraction"]["method"] = "manual"
    with pytest.raises(ValueError, match="Transcription"):
        validate(path, data=data)


def test_no_evidence_population_math_and_unique_counts():
    entries = [
        ("en", "te", metrics(["a", "a"], {"a": 2}, 3)),
        ("te", "te", metrics([], {"a": 2}, 3)),
        ("hi", "hi", metrics([], {"a": 0}, 3)),
        ("mixed", "hi", metrics(["a", "a", "b"], {"a": 0, "b": 0}, 3)),
    ]
    rows = [
        dict(
            method="dense",
            language=q,
            document_language=d,
            category="test",
            latency_ms=1,
            metrics=m,
        )
        for q, d, m in entries
    ]
    summary = aggregate(rows)["dense"]
    total = summary["overall"]
    assert total["answerable"] == total["unanswerable"] == 2
    assert total["recall"] == total["answerable_empty_rate"] == 0.5
    assert total["empty_accuracy"] == total["nonempty_rate"] == 0.5
    assert total["precision"] == pytest.approx(1 / 6)
    assert summary["answerability:unanswerable"]["returned_count"] == 1
    assert summary["answerability:unanswerable"]["mrr"] is None
    assert summary["language_pair:en->te"]["empty_accuracy"] is None
    assert summary["language_pair:hi->hi"]["recall"] is None
    assert summary["document_language:te"]["queries"] == 2
    assert summary["language:mixed/answerability:unanswerable"]["returned_count"] == 2


def test_native_runner_all_methods_and_report(native):
    path, _ = native
    result = runner.evaluate(path, k=1, candidates=2, clock=lambda: 0)
    assert len(result["rows"]) == 48
    assert result["dataset_schema_version"] == 2
    assert result["synthetic_documents"] == 2 and result["published_documents"] == 0
    for method in ("dense", "bm25", "hybrid"):
        groups = result["summary"][method]
        assert groups["overall"]["queries"] == 16
        assert groups["overall"]["answerable"] == groups["overall"]["unanswerable"] == 8
        assert groups["document_language:hi"]["queries"] == 8
        assert groups["language_pair:mixed->te"]["queries"] == 2
    # Nearest-neighbour dense retrieval deliberately has no abstention threshold.
    assert result["summary"]["dense"]["answerability:unanswerable"]["nonempty_rate"] == 1
    # The Hindi negative shares "है" with the Hindi source: lexical overlap is
    # not answer evidence. Preserve this false positive rather than hiding it.
    negatives = result["summary"]["bm25"]["answerability:unanswerable"]
    assert negatives["empty_accuracy"] == 7 / 8
    assert negatives["nonempty_rate"] == 1 / 8
    assert "language_pair:te->hi" in runner.report(result)
    assert "nonempty_rate" in runner.report(result)


def test_v2_unapproved_rejected_before_storage(native, monkeypatch):
    path, data = native
    data["label_status"] = "human_reviewed"
    for query in data["queries"]:
        query["review"]["status"] = "human_reviewed"
    save(path, data)
    monkeypatch.setattr(runner, "create_engine", lambda *a: pytest.fail("No database expected"))
    with pytest.raises(ValueError, match="approved"):
        runner.evaluate(path)


def test_v1_still_requires_synthetic(native):
    path, data = published_fixture(native)
    data["schema_version"] = 1
    with pytest.raises(ValueError, match="Synthetic"):
        validate(path, data=data)


def test_english_document_language_supported(native):
    path, data = native
    doc = data["documents"][0]
    # Replace the temporary source and all references with actual English text.
    pieces = ["The library opens in the morning.", "Books are available here."]
    text = "\n".join(pieces)
    doc["language"] = doc["original_language"] = "en"
    (path.parent / "en.txt").write_bytes(text.encode())
    doc["corpus"].update(path="en.txt", sha256=digest(text.encode()), document_end=len(text))
    mapping, start = {}, 0
    for chunk, piece in zip(doc["chunks"], pieces, strict=True):
        old_id = chunk["id"]
        chunk["text"] = piece
        chunk["id"] = digest(
            f"{data['version']}\n{doc['id']}\n{chunk['ordinal']}\n{piece}".encode()
        )
        chunk["source_ref"] = dict(path="en.txt", start=start, end=start + len(piece))
        mapping[old_id] = chunk
        start += len(piece) + 1
    for query in data["queries"]:
        if query["document_id"] != doc["id"]:
            continue
        query["relevance"] = {
            mapping[key]["id"]: grade for key, grade in query["relevance"].items()
        }
        query["expected_relevant_chunk_ids"] = [
            mapping[key]["id"] for key in query["expected_relevant_chunk_ids"]
        ]
        for evidence in query["evidence"]:
            chunk = mapping[evidence["chunk_id"]]
            evidence.update(
                chunk_id=chunk["id"],
                quote=chunk["text"],
                source_ref=copy.deepcopy(chunk["source_ref"]),
            )
    assert validate(path, data=data)["document_languages"] == {"en": 1, "hi": 1}


@pytest.mark.parametrize("section", ["scope", "publication", "rights", "extraction"])
def test_missing_source_sections_rejected(native, section):
    path, data = published_fixture(native)
    data["documents"][0][section] = None
    with pytest.raises(ValueError):
        validate(path, data=data)


def test_raw_corpus_changes_and_crlf_rejected(native):
    path, data = native
    source = path.parent / "te.txt"
    raw = source.read_bytes()
    source.write_bytes(raw.replace(b"\n", b"\r\n"))
    with pytest.raises(ValueError, match="SHA-256"):
        validate(path, data=data)
    data["documents"][0]["corpus"]["sha256"] = digest(source.read_bytes())
    with pytest.raises(ValueError, match="LF"):
        validate(path, data=data)


def test_no_evidence_cannot_claim_support(native):
    path, data = native
    query = data["queries"][1]
    query["evidence"] = copy.deepcopy(data["queries"][0]["evidence"])
    with pytest.raises(ValueError, match="positive"):
        validate(path, data=data)


def test_existing_saved_v1_result_remains_renderable():
    path = (
        runner.DEFAULT_DATASET.parent.parent
        / "results"
        / ("multilingual-realistic-v1-gemini-approved-16.json")
    )
    original = path.read_bytes()
    result = json.loads(original)
    rendered = runner.report(result)
    assert "OFFICIAL" in rendered and "GEMINI EMBEDDINGS" in rendered
    assert "Grouped metrics" in rendered
    assert path.read_bytes() == original
