"""Batch writes are exercised ONLY against temporary copies of benchmark assets."""

import copy
import hashlib
import json
import shutil

import pytest

from evaluation import review
from evaluation.validate_benchmark import validate


@pytest.fixture
def working(tmp_path):
    folder = review.DEFAULT_WORKING.parent
    for name in [review.WORKING_NAME, *review.PROTECTED_SHA256]:
        shutil.copyfile(folder / name, tmp_path / name)
    # Always start from the preserved pre-approval snapshot, even after the real batch is applied.
    shutil.copyfile(folder / review.BACKUP_NAME, tmp_path / review.WORKING_NAME)
    return tmp_path / review.WORKING_NAME


def snapshot(folder):
    return {p.name: p.read_bytes() for p in folder.iterdir() if p.is_file()}


def test_preview_is_read_only_and_validates_complete_proposal(working):
    before = snapshot(working.parent)
    result = review.run_batch(working)
    assert snapshot(working.parent) == before
    assert result["mode"] == "preview_no_writes"
    assert len(result["accepted_question_ids"]) == 13
    assert len(result["grade_changes"]) == 14
    assert len({c["question_id"] for c in result["grade_changes"]}) == 11
    assert result["validation"]["review_status"] == {"approved": 16, "human_reviewed": 56}
    assert result["protected_sha256"] == review.PROTECTED_SHA256
    assert result["working_sha256"] == review.ORIGINAL_SHA256


def test_proposal_preserves_input_and_history(working):
    data = json.loads(working.read_bytes())
    before = copy.deepcopy(data)
    proposal, report = review.build_batch_proposal(working, data)
    assert data == before
    assert report["previous_approvals_unchanged"] == 3
    assert report["other_questions_unchanged"] == 56
    assert proposal["documents"] == data["documents"]
    for old, new in zip(data["queries"], proposal["queries"], strict=True):
        if old["id"] not in review.accepted_decisions():
            assert new == old
            continue
        assert new["review"]["original_review"] == old["review"]["original_review"]
        assert new["review"]["original_relevance"] == old["review"]["original_relevance"]
        history = new["review"]["history"]
        assert history[: len(old["review"]["history"])] == old["review"]["history"]
        event = history[-1]
        assert event["action"] == "approval"
        assert event["previous_relevance"] == old["relevance"]
        assert event["previous_evidence"] == old["evidence"]
        assert event["previous_expected_relevant_chunk_ids"] == old["expected_relevant_chunk_ids"]
        assert new["review"]["reviewer"] == "Project owner"
        assert new["review"]["reviewed_at"].endswith("+05:30")
        for evidence in new["evidence"]:
            previous = next(
                (e for e in old["evidence"] if e["chunk_id"] == evidence["chunk_id"]), None
            )
            if previous:
                assert evidence["quote"] == previous["quote"]
                assert evidence["source_ref"] == previous["source_ref"]
    assert validate(working, data=proposal) == report["validation"]


def test_write_only_changes_temporary_working_copy(working):
    before = snapshot(working.parent)
    result = review.run_batch(working, write=True)
    after = snapshot(working.parent)
    assert set(before) == set(after)
    assert {name for name in before if before[name] != after[name]} == {review.WORKING_NAME}
    assert result["mode"] == "written"
    assert result["validation"] == validate(working)
    assert validate(working)["review_status"] == {"approved": 16, "human_reviewed": 56}
    assert hashlib.sha256(working.read_bytes()).hexdigest() == result["working_sha256"]
    assert (working.parent / review.BACKUP_NAME).read_bytes() == before[review.WORKING_NAME]
    with pytest.raises(ValueError, match="original SHA-256"):
        review.run_batch(working, write=True)


@pytest.mark.parametrize("kind", ["extra", "missing", "grade", "boolean", "notes"])
def test_invalid_or_unauthorized_decisions_rejected(working, kind):
    decisions = review.accepted_decisions()
    if kind == "extra":
        decisions["academic-q05"] = copy.deepcopy(decisions["academic-q04"])
    elif kind == "missing":
        del decisions["academic-q04"]
    elif kind == "grade":
        decisions["academic-q04"]["grades"]["academic-c3"] = 2
    elif kind == "boolean":
        decisions["academic-q04"]["grades"]["academic-c3"] = True
    else:
        decisions["academic-q04"]["notes"] = "Unauthorized replacement notes"
    before = snapshot(working.parent)
    with pytest.raises(ValueError, match="exactly match"):
        review.build_batch_proposal(working, json.loads(working.read_bytes()), decisions=decisions)
    assert snapshot(working.parent) == before


@pytest.mark.parametrize("name", list(review.PROTECTED_SHA256))
def test_protected_file_tampering_prevents_writes(working, name):
    protected = working.parent / name
    protected.write_bytes(protected.read_bytes() + b"\n")
    before = snapshot(working.parent)
    with pytest.raises(ValueError, match="Backup differs|Protected file SHA-256"):
        review.run_batch(working, write=True)
    assert snapshot(working.parent) == before


def test_changed_working_data_cannot_be_written(working):
    data = json.loads(working.read_bytes())
    data["queries"][-1]["text"] += " Unauthorized edit"
    working.write_text(json.dumps(data), encoding="utf-8")
    before = snapshot(working.parent)
    with pytest.raises(ValueError, match="original SHA-256"):
        review.run_batch(working, write=True)
    assert snapshot(working.parent) == before


def test_protected_source_cannot_be_selected_as_target(working):
    original = working.parent / "multilingual-realistic-v1.json"
    before = snapshot(working.parent)
    with pytest.raises(ValueError, match="designated working"):
        review.run_batch(original, write=True)
    assert snapshot(working.parent) == before


def test_unexpected_old_grade_rejected_even_in_memory(working):
    data = json.loads(working.read_bytes())
    query = next(q for q in data["queries"] if q["id"] == "research-q04")
    doc = next(d for d in data["documents"] if d["id"] == query["document_id"])
    query["relevance"][doc["chunks"][1]["id"]] = 2
    with pytest.raises(ValueError, match="14 accepted"):
        review.build_batch_proposal(working, data)


def test_previous_approval_change_rejected(working):
    data = json.loads(working.read_bytes())
    data["queries"][0]["review"]["status"] = "human_reviewed"
    with pytest.raises(ValueError, match="Previous approvals"):
        review.build_batch_proposal(working, data)


def test_atomic_replace_failure_keeps_original_and_cleans_temporary(working, monkeypatch):
    before = snapshot(working.parent)

    def fail(*args):
        raise OSError("Simulated replace failure")

    monkeypatch.setattr(review.os, "replace", fail)
    with pytest.raises(OSError, match="Simulated replace"):
        review.run_batch(working, write=True)
    assert snapshot(working.parent) == before


def test_recheck_blocks_change_after_temporary_file_written(working, monkeypatch):
    original_preflight = review._preflight
    calls = 0
    raw = working.read_bytes()

    def changed(path):
        nonlocal calls
        calls += 1
        if calls == 3:
            working.write_bytes(raw + b"\n")
        return original_preflight(path)

    monkeypatch.setattr(review, "_preflight", changed)
    with pytest.raises(ValueError, match="original SHA-256"):
        review.run_batch(working, write=True)
    assert working.read_bytes() == raw + b"\n"
    assert not list(working.parent.glob(".review-batch-*"))


def test_cli_defaults_to_preview(working, capsys):
    before = snapshot(working.parent)
    review.main(["--dataset", str(working)])
    report = json.loads(capsys.readouterr().out)
    assert report["mode"] == "preview_no_writes"
    assert snapshot(working.parent) == before


def test_cli_reports_failure_without_writes(working, capsys):
    working.write_bytes(b"changed")
    before = snapshot(working.parent)
    with pytest.raises(SystemExit) as exc:
        review.main(["--dataset", str(working)])
    assert exc.value.code == 2
    assert "Review batch refused" in capsys.readouterr().err
    assert snapshot(working.parent) == before
