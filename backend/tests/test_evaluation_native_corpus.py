"""Offline regression checks for the acquired native-language corpus."""

import importlib.util
import json
from pathlib import Path

import pytest

from evaluation.schema_v2 import validate_external_processing

BUNDLE = Path(__file__).resolve().parents[1] / "evaluation/datasets/multilingual-native-v1"


@pytest.fixture
def modules(monkeypatch):
    monkeypatch.syspath_prepend(str(BUNDLE))
    result = []
    for name in ("extract_sources", "verify"):
        spec = importlib.util.spec_from_file_location(
            "native_corpus_" + name, BUNDLE / (name + ".py")
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result.append(module)
    return result


def test_complete_corpus_integrity_and_original_preservation(modules):
    result = modules[1].verify(BUNDLE)
    assert result["documents"] == 4
    assert result["chunks"] == 60
    assert result["questions"] == 48
    assert result["languages"] == {"te": 2, "hi": 2}
    assert result["chunks_by_language"] == {"te": 42, "hi": 18}
    assert result["protected_v1_hashes_matching"] == 16
    assert result["full_benchmark_validation"] == "PASS"


@pytest.mark.parametrize(
    ("identifier", "count"),
    [("te-teacher-sustainability", 113), ("hi-water-security", 22), ("hi-metrology", 31)],
)
def test_exact_extraction_and_spans(modules, identifier, count):
    raw = (BUNDLE / (identifier + ".source.html")).read_bytes()
    blocks = modules[0].extract(raw, identifier)
    assert len(blocks) == count
    html = raw.decode("utf-8")
    for block in blocks:
        fragment = html[block["html_start"] : block["html_end"]]
        assert modules[0].text(fragment) == block["text"]
    assert "\n\n".join(b["text"] for b in blocks) + "\n" == (
        BUNDLE / (identifier + ".corpus.txt")
    ).read_text(encoding="utf-8")


def test_table_cells_preserved_once_and_in_order(modules):
    raw = (BUNDLE / "te-teacher-sustainability.source.html").read_bytes()
    rows = [
        b for b in modules[0].extract(raw, "te-teacher-sustainability") if b["html_tag"] == "tr"
    ]
    assert len(rows) == 7
    assert all(len(row["text"].split("\t")) == 4 for row in rows)
    assert [row["text"].split("\t")[0].strip() for row in rows[1:]] == list("123456")


def test_unexpected_source_text_fails_closed(modules):
    raw = (BUNDLE / "te-teacher-sustainability.source.html").read_bytes()
    raw = raw.replace(b'<div class="full-paper">', b'<div class="full-paper">UNMAPPED TEXT')
    with pytest.raises(AssertionError):
        modules[0].extract(raw, "te-teacher-sustainability")


def test_unknown_source_fails_closed(modules):
    with pytest.raises(ValueError, match="Unknown source"):
        modules[0].extract(b"<p>Not an admitted source</p>", "unknown")


def test_hindi_external_processing_stays_blocked():
    data = json.loads((BUNDLE / "corpus.json").read_text(encoding="utf-8"))
    assert all(
        d["rights"]["allowed_uses"]["external_embedding_processing"] is None
        for d in data["documents"]
        if d["language"] == "hi"
    )
    with pytest.raises(ValueError, match="External embedding processing permission required"):
        validate_external_processing(data)


def test_chunk_audit_reports_duplicates_without_changing_chunks(modules):
    data = json.loads((BUNDLE / "corpus.json").read_text(encoding="utf-8"))
    original = json.dumps(data, ensure_ascii=False)
    old = modules[1].audit(data["documents"][0])
    assert old["corpus_characters"] == 32630
    assert old["chunks"] == 21
    assert old["min_characters"] == 847
    assert old["max_characters"] == 1898
    assert old["exact_duplicate_ordinal_groups"] == []
    assert old["overlapping_span_pairs"] == 0
    doc2_audit = modules[1].audit(data["documents"][2])
    assert doc2_audit["chunks"] == 8
    assert doc2_audit["overlapping_span_pairs"] == 1
    assert doc2_audit["exact_duplicate_ordinal_groups"] == []
    assert json.dumps(data, ensure_ascii=False) == original
