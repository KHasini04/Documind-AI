import hashlib
import json
import shutil

import pytest

from evaluation import runner
from evaluation.export_approved import export_approved
from evaluation.review import review_counts
from evaluation.validate_benchmark import DEFAULT, validate


@pytest.fixture
def working(tmp_path):
    data = json.loads(DEFAULT.read_text(encoding="utf-8"))
    corpus = data["documents"][0]["chunks"][0]["source_ref"]["path"]
    shutil.copyfile(DEFAULT.parent / corpus, tmp_path / corpus)
    return data, tmp_path / "working.json"


def write(data, path):
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def mark(query, status):
    # Synthetic approvals exist ONLY in pytest temporary copies, never in real benchmark assets.
    query["review"].update(
        status=status,
        reviewer="Synthetic test reviewer",
        reviewed_at="2026-01-01T12:00:00+05:30",
        notes="Synthetic fixture decision, not a real benchmark approval.",
    )


def mixed(working):
    data, path = working
    data["label_status"] = "mixed_review"
    for q, status in zip(
        data["queries"], ["approved", "rejected", "in_review", "draft_unreviewed"], strict=False
    ):
        mark(q, status)
    write(data, path)
    return data, path


def test_export_only_approved_and_preserves_every_selected_field(working):
    data, source = mixed(working)
    before = source.read_bytes()
    output = source.with_name("approved.json")
    result = export_approved(source, output)
    assert result["queries"] == [data["queries"][0]]
    assert result["documents"] == data["documents"]
    assert result["version"] == data["version"]
    assert result["label_status"] == "approved"
    assert result["export"]["kind"] == "approved_benchmark_subset"
    assert result["export"]["source_sha256"] == hashlib.sha256(before).hexdigest()
    assert result["export"]["source_review_status_counts"] == dict(
        approved=1, human_reviewed=68, pending=2, rejected=1
    )
    assert source.read_bytes() == before
    assert validate(output)["queries"] == 1
    assert result["queries"][0]["review"]["history"] == data["queries"][0]["review"]["history"]
    second = source.with_name("approved-again.json")
    export_approved(source, second)
    assert second.read_bytes() == output.read_bytes()


@pytest.mark.parametrize(
    "field,value",
    [
        ("reviewer", None),
        ("reviewer", "  "),
        ("reviewer", 42),
        ("notes", ""),
        ("notes", "  "),
        ("reviewed_at", "2026-01-01"),
        ("reviewed_at", "2026-01-01T12:00:00"),
        ("reviewed_at", "invalid"),
        ("reviewed_at", None),
    ],
)
def test_export_rejects_bad_approval_metadata(working, field, value):
    data, source = mixed(working)
    data["queries"][0]["review"][field] = value
    write(data, source)
    output = source.with_name("approved.json")
    with pytest.raises(ValueError):
        export_approved(source, output)
    assert not output.exists()


def test_excluded_records_still_require_valid_rejection_metadata(working):
    data, source = mixed(working)
    data["queries"][1]["review"]["reviewer"] = ""
    write(data, source)
    with pytest.raises(ValueError):
        export_approved(source, source.with_name("approved.json"))


def test_mixed_policy_does_not_weaken_uniform_labels(working):
    data, path = mixed(working)
    assert validate(path)["review_status"]["approved"] == 1
    for label in ("approved", "human_reviewed", "draft_unreviewed"):
        data["label_status"] = label
        write(data, path)
        with pytest.raises(ValueError):
            validate(path)


def test_empty_approved_subset_writes_nothing(working):
    data, source = working
    write(data, source)
    output = source.with_name("approved.json")
    with pytest.raises(ValueError, match="No explicitly approved"):
        export_approved(source, output)
    assert not output.exists()
    data["queries"] = []
    data["label_status"] = "approved"
    write(data, source)
    with pytest.raises(ValueError, match="must contain queries"):
        runner.evaluate(source)


def test_export_never_overwrites_or_relocates_sources(working):
    data, source = mixed(working)
    original = source.read_bytes()
    with pytest.raises(ValueError):
        export_approved(source, source)
    occupied = source.with_name("occupied.json")
    occupied.write_text("preserve me", encoding="utf-8")
    with pytest.raises(ValueError):
        export_approved(source, occupied)
    with pytest.raises(ValueError):
        export_approved(source, source.parent / "other" / "out.json")
    assert source.read_bytes() == original
    assert occupied.read_text() == "preserve me"


@pytest.mark.parametrize("status", ["human_reviewed", "draft_unreviewed", "in_review", "rejected"])
def test_official_rejects_every_unapproved_status_before_indexing(working, monkeypatch, status):
    data, path = working
    data["label_status"] = "approved"
    for query in data["queries"]:
        mark(query, "approved")
    mark(data["queries"][0], status)
    write(data, path)
    monkeypatch.setattr(runner, "ChromaVectorStore", lambda *a: pytest.fail("Must not build index"))
    with pytest.raises(ValueError):
        runner.evaluate(path)


def test_official_rejects_missing_metadata_even_when_label_says_approved(working):
    data, path = working
    data["label_status"] = "approved"
    for query in data["queries"]:
        mark(query, "approved")
    data["queries"][0].pop("review")
    write(data, path)
    with pytest.raises(ValueError):
        runner.evaluate(path)


def test_current_dataset_and_legacy_fixture_require_explicit_exploration():
    for path in (DEFAULT, runner.DEFAULT_DATASET):
        with pytest.raises(ValueError, match="Official evaluation requires"):
            runner.evaluate(path)


def test_official_and_exploratory_preserve_metrics_and_label_reports(working):
    data, source = working
    # Small authored temporary fixture keeps this integration test fast.
    data["documents"] = data["documents"][:1]
    data["queries"] = data["queries"][:1]
    data["label_status"] = "approved"
    mark(data["queries"][0], "approved")
    write(data, source)
    release = source.with_name("release.json")
    export_approved(source, release)
    official = runner.evaluate(release, k=2, candidates=3, clock=lambda: 0)
    exploratory = runner.evaluate(release, k=2, candidates=3, clock=lambda: 0, exploratory=True)
    assert official["rows"] == exploratory["rows"]
    assert official["summary"] == exploratory["summary"]
    assert official["review_status_counts"] == dict(
        approved=1, human_reviewed=0, pending=0, rejected=0
    )
    assert official["evaluation_mode"] == "official"
    assert exploratory["evaluation_mode"] == "exploratory"
    assert "OFFICIAL — APPROVED QUESTIONS ONLY" in runner.report(official)
    assert "EXPLORATORY — NOT AN OFFICIAL BENCHMARK" in runner.report(exploratory)
    assert "approved=1, human_reviewed=0, pending=0, rejected=0" in runner.report(official)
    assert "not real-world relevance evidence" in runner.report(official)


def test_mixed_counts_and_legacy_pending_reporting(working):
    data, path = mixed(working)
    assert review_counts(data["queries"]) == dict(
        approved=1, human_reviewed=68, pending=2, rejected=1
    )
    legacy = runner.load_dataset(runner.DEFAULT_DATASET)
    assert review_counts(legacy["queries"], allow_missing=True)["pending"] == 16
    with pytest.raises(ValueError):
        review_counts(legacy["queries"])


def test_exploratory_does_not_bypass_bad_approvals(working):
    data, source = mixed(working)
    data["queries"][0]["review"]["reviewed_at"] = None
    write(data, source)
    with pytest.raises(ValueError):
        runner.evaluate(source, exploratory=True)


def test_original_asset_checksums_unchanged():
    expected = {
        "multilingual-realistic-v1.json": (
            "be43d024a5a804b74c3d17783dcc510bdbbe48cd3163d43d122e24e74fc6f962"
        ),
        "multilingual-realistic-v1-corpus.md": (
            "900528bf9dc7096bcb089c4d26d3532b2de57adf6cc18af7c634d5846c7a35bd"
        ),
        "multilingual-realistic-v1-human-review.md": (
            "69ce3f010c9fe656e7d5525745c9484bdef12a8adea8dd6e47b02d45e982d5e5"
        ),
        "synthetic-v1.json": "dd01bc2319cef36ba2174f31080261c9cc604b0e8acc246ea9b5f0a5bf0f22fe",
    }
    for name, digest in expected.items():
        assert hashlib.sha256((DEFAULT.parent / name).read_bytes()).hexdigest() == digest


def test_cli_defaults_fail_without_writing_results(tmp_path, monkeypatch):
    output = tmp_path / "result.json"
    monkeypatch.setattr("sys.argv", ["runner", "--dataset", str(DEFAULT), "--output", str(output)])
    with pytest.raises(SystemExit) as error:
        runner.main()
    assert error.value.code == 2 and not output.exists()


def test_cli_refuses_existing_output(tmp_path, monkeypatch):
    output = tmp_path / "preserved.json"
    output.write_text("keep", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["runner", "--exploratory", "--output", str(output)])
    with pytest.raises(SystemExit):
        runner.main()
    assert output.read_text() == "keep"


def test_exploratory_mixed_status_execution_reports_all_questions(working):
    data, path = mixed(working)
    data["documents"] = data["documents"][:1]
    data["queries"] = data["queries"][:5]
    write(data, path)
    result = runner.evaluate(path, k=2, candidates=3, clock=lambda: 0, exploratory=True)
    assert result["evaluation_mode"] == "exploratory"
    assert result["review_status_counts"] == dict(
        approved=1, human_reviewed=1, pending=2, rejected=1
    )
    assert len(result["rows"]) == 15
    assert {row["query_id"] for row in result["rows"]} == {q["id"] for q in data["queries"]}
    assert "approved=1, human_reviewed=1, pending=2, rejected=1" in runner.report(result)


@pytest.mark.parametrize("exploratory", [False, True])
def test_both_modes_validate_evidence_before_indexing(working, monkeypatch, exploratory):
    data, path = working
    data["label_status"] = "approved"
    for query in data["queries"]:
        mark(query, "approved")
    data["queries"][0]["evidence"][0]["quote"] = "invented evidence not in the corpus"
    write(data, path)
    monkeypatch.setattr(runner, "ChromaVectorStore", lambda *a: pytest.fail("Must not build index"))
    with pytest.raises(ValueError, match="Unsupported evidence"):
        runner.evaluate(path, exploratory=exploratory)
