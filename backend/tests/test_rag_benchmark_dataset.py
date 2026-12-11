import json
import shutil

import pytest

from evaluation.metrics import metrics
from evaluation.runner import load_dataset
from evaluation.validate_benchmark import DEFAULT, validate


def test_authored_builder_matches_saved_assets_and_refuses_overwrite(tmp_path, monkeypatch):
    from evaluation import build_multilingual_benchmark as builder

    monkeypatch.setattr(builder, "ROOT", tmp_path)
    builder.build()
    original = load_dataset(tmp_path / DEFAULT.name)
    reviewed = load_dataset(DEFAULT)
    assert original["documents"] == reviewed["documents"]
    for before, after in zip(original["queries"], reviewed["queries"], strict=True):
        assert after["review"]["original_relevance"] == before["relevance"]
        assert after["review"]["original_review"] == before["review"]
        for field in set(before) - {
            "review",
            "relevance",
            "evidence",
            "expected_relevant_chunk_ids",
        }:
            assert before[field] == after[field]
        assert all(e in after["evidence"] for e in before["evidence"])
    assert validate(tmp_path / DEFAULT.name)["queries"] == 72
    with pytest.raises(FileExistsError):
        builder.build()


def test_distribution_and_reference_validation():
    summary = validate()
    assert (summary["documents"], summary["chunks"], summary["queries"]) == (12, 48, 72)
    assert summary["languages"] == dict(en=18, te=18, hi=18, mixed=18)
    assert summary["categories"] == dict(
        reference_keyword=12,
        semantic_paraphrase=6,
        terminology_mismatch=6,
        numerical_date=12,
        multi_condition=12,
        table_evidence=12,
        no_evidence=12,
    )
    assert summary["review_status"] == {"human_reviewed": 72}
    assert summary["positive_judgments"] == 74


def test_runner_schema_and_metric_compatibility_without_embeddings():
    data = load_dataset(DEFAULT)
    assert data["label_status"] == "human_reviewed"
    for query in data["queries"]:
        ranking = sorted(
            query["expected_relevant_chunk_ids"], key=query["relevance"].get, reverse=True
        )
        result = metrics(ranking, query["relevance"], max(1, len(ranking)))
        if query["no_evidence"]:
            assert result["recall"] is None and result["empty_accuracy"] == 1
        else:
            assert result["recall"] == result["ndcg"] == 1


@pytest.fixture
def draft(tmp_path):
    data = json.loads(DEFAULT.read_text(encoding="utf-8"))
    source = DEFAULT.with_name(data["documents"][0]["chunks"][0]["source_ref"]["path"])
    shutil.copyfile(source, tmp_path / source.name)
    return data, tmp_path / DEFAULT.name


@pytest.mark.parametrize(
    "defect",
    [
        "document",
        "chunk",
        "duplicate",
        "language",
        "category",
        "grade",
        "no_evidence",
        "evidence",
        "quote",
        "source",
        "id_hash",
        "approved",
    ],
)
def test_rejects_invalid_judgments_and_references(draft, defect):
    data, path = draft
    q = data["queries"][0]
    if defect == "document":
        q["document_id"] = "missing"
    elif defect == "chunk":
        q["relevance"]["f" * 64] = 2
    elif defect == "duplicate":
        data["documents"][0]["chunks"].append(data["documents"][0]["chunks"][0])
    elif defect == "language":
        q["language"] = "unknown"
    elif defect == "category":
        q["category"] = "unknown"
    elif defect == "grade":
        q["relevance"][q["expected_relevant_chunk_ids"][0]] = 3
    elif defect == "no_evidence":
        q["no_evidence"] = True
    elif defect == "evidence":
        q["evidence"] = []
    elif defect == "quote":
        q["evidence"][0]["quote"] = "This text does not appear in the document."
    elif defect == "source":
        data["documents"][0]["chunks"][0]["source_ref"]["start"] += 1
    elif defect == "id_hash":
        data["documents"][0]["chunks"][0]["text"] += " changed"
    elif defect == "approved":
        q["review"]["status"] = "approved"
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    with pytest.raises(ValueError):
        validate(path)


def test_exact_review_decisions_and_metric_isolation():
    data = load_dataset(DEFAULT)
    labels = {c["id"]: c["label"] for d in data["documents"] for c in d["chunks"]}
    changes, corrections, retained = [], [], []
    for q in data["queries"]:
        assert q["review"]["status"] == "human_reviewed"
        assert q["review"]["reviewer"] is q["review"]["reviewed_at"] is None
        for key, grade in q["relevance"].items():
            old = q["review"]["original_relevance"][key]
            if old != grade:
                changes.append((q["id"], labels[key], old, grade))
        for event in q["review"]["history"]:
            if event["action"] in {"grade_correction", "contextual_correction"}:
                corrections.append(
                    (q["id"], event["chunk_label"], event["old_grade"], event["new_grade"])
                )
            if event["action"] == "grade_retained":
                assert q["language"] == event["resolved_language"] == "hi"
                assert (
                    q["relevance"][event["chunk_id"]]
                    == event["old_grade"]
                    == event["new_grade"]
                    == 0
                )
                retained.append((q["id"], event["chunk_label"], event["reported_language"]))
    expected = [
        ("academic-q01", "academic-c3", 0, 1),
        ("scholarship-q01", "scholarship-c2", 0, 1),
        ("examinations-q04", "examinations-c2", 1, 2),
    ]
    assert sorted(changes) == sorted(expected)
    assert sorted(corrections) == sorted(expected + [("research-q06", "research-c1", 0, 1)])
    assert sorted(retained) == sorted(
        [
            ("examinations-q01", "examinations-c2", "en"),
            ("examinations-q01", "examinations-c2", "hi"),
            ("policy-q01", "policy-c2", "hi"),
        ]
    )
    q = next(q for q in data["queries"] if q["id"] == "research-q06")
    assert q["no_evidence"] and q["expected_relevant_chunk_ids"] == q["evidence"] == []
    context = q["review"]["contextual_judgments"][0]
    assert context["contextual_grade"] == 1 and context["metric_grade"] == 0
    for ranking in ([], [context["chunk_id"]]):
        assert metrics(ranking, q["relevance"], 3) == metrics(
            ranking, q["review"]["original_relevance"], 3
        )


@pytest.mark.parametrize(
    "field,value", [("metric_grade", 1), ("contextual_grade", 3), ("quote", "Unsupported claim")]
)
def test_contextual_metadata_cannot_affect_answer_evidence(draft, field, value):
    data, path = draft
    q = next(q for q in data["queries"] if q["id"] == "research-q06")
    q["review"]["contextual_judgments"][0][field] = value
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    with pytest.raises(ValueError):
        validate(path)
