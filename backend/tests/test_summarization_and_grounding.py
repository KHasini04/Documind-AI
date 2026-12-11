"""Focused deterministic tests for dedicated document summarization and citation quality."""

from unittest.mock import MagicMock
from uuid import uuid4

import pytest

from app.modules.rag.generation import (
    GroundedCitation,
    MockGenerationProvider,
    extract_supporting_quote,
    normalize_citation_text,
    parse_and_validate_citations,
)
from app.modules.rag.summarization import summarize_document


def test_summarize_document_single_pass_full_document():
    doc_id = uuid4()
    chunks = [
        {"id": "c0", "ordinal": 0, "text": "Wonders of the World\nCover Page Lab Report", "page_number": 1},
        {"id": "c1", "ordinal": 1, "text": "Title of the Project: FarmDirect\nAbstract: FarmDirect connects farmers and consumers directly.", "page_number": 2},
        {"id": "c2", "ordinal": 2, "text": "Architecture: Android front-end in Java with Firebase authentication and real-time database.", "page_number": 3},
        {"id": "c3", "ordinal": 3, "text": "Conclusion: The platform eliminates middlemen and increases farmer profits.", "page_number": 15},
    ]

    mock_gen = MockGenerationProvider(
        response_text="FarmDirect is a smart Android application developed to connect farmers directly with buyers [2]. It eliminates middlemen [4]."
    )

    res = summarize_document(
        all_chunks=chunks,
        document_id=doc_id,
        generator=mock_gen,
        max_context_bytes=24000,
    )

    assert res.method_used == "summary_full_document"
    assert res.chunks_considered == 4
    assert not res.insufficient_evidence
    assert len(res.citations) == 2
    c_ids = {c.citation_id for c in res.citations}
    assert c_ids == {2, 4}
    # Check that prompt contained all 4 passages in reading order
    last_call = mock_gen.call_history[-1]
    prompt = last_call["prompt"]
    assert "--- EVIDENCE PASSAGE [1] (Page 1) ---" in prompt
    assert "--- EVIDENCE PASSAGE [2] (Page 2) ---" in prompt
    assert "--- EVIDENCE PASSAGE [3] (Page 3) ---" in prompt
    assert "--- EVIDENCE PASSAGE [4] (Page 15) ---" in prompt


def test_summarize_document_hierarchical_map_reduce():
    doc_id = uuid4()
    # Create chunks that exceed budget to trigger hierarchical summarization
    chunks = [
        {"id": f"c{i}", "ordinal": i, "text": f"Section {i} content text with substantive technical details. " * 30, "page_number": i + 1}
        for i in range(8)
    ]

    mock_gen = MockGenerationProvider()

    res = summarize_document(
        all_chunks=chunks,
        document_id=doc_id,
        generator=mock_gen,
        max_context_bytes=2000,  # Small context budget to force Map-Reduce
    )

    assert res.method_used == "summary_hierarchical"
    assert res.chunks_considered == 8
    # Generator should have been called multiple times (Map windows + Reduce)
    assert len(mock_gen.call_history) >= 2


def test_citation_quality_multi_excerpt_extraction():
    chunk_text = (
        "FarmDirect connects farmers and consumers directly in agricultural trading. "
        "The system provides transparent pricing and eliminates dependency on middlemen. "
        "Sales analytics provide real-time profit tracking for registered farmers."
    )
    claim = "FarmDirect connects farmers and consumers while providing sales analytics"

    quote = extract_supporting_quote(chunk_text, claim, max_length=280)

    # Both key concepts extracted and joined with ' ... ' or exact substring
    assert "FarmDirect connects farmers" in quote
    # Each excerpt is in the chunk
    for excerpt in quote.split(" ... "):
        assert excerpt.strip() in chunk_text


def test_citation_quality_semantic_grounding_rejects_hallucinations():
    doc_id = uuid4()
    evidence_map = {
        1: {
            "id": "c1",
            "text": "FarmDirect connects farmers and customers.",
            "page_number": 2,
        }
    }
    # LLM outputs a hallucinated citation [99] not in evidence map
    raw_answer = "This unsupported claim cites a non-existent passage [99]."

    cleaned, citations, insufficient = parse_and_validate_citations(
        raw_answer, evidence_map, doc_id
    )

    assert insufficient is True
    assert len(citations) == 0
    assert "[99]" not in cleaned
    assert "INSUFFICIENT_EVIDENCE" in cleaned


def test_normalize_citation_text_variants():
    # Eliminates malformed section prefixes and space-separated brackets
    assert normalize_citation_text("Here is [Section 3 3] and [Section 2: 4].") == "Here is [3] and [4]."
    assert normalize_citation_text("Multi citations [1 2 3].") == "Multi citations [1, 2, 3]."
    assert normalize_citation_text("Single section [Section 5].") == "Single section [5]."
    assert normalize_citation_text("Standard [1, 2] unchanged.") == "Standard [1, 2] unchanged."


def test_extract_supporting_quote_avoids_mid_word_truncation():
    # Long text with a complete first sentence and a second sentence exceeding max_length
    chunk_text = (
        "FarmDirect is a smart Android application developed to connect farmers and consumers directly. "
        "The system incorporates advanced demand analytics and intelligent market insights to eliminate "
        "dependency on middlemen while facilitating seamless transactional workflows across all regions."
    )
    claim = "FarmDirect is a smart Android application for farmers"

    # With max_length 120, it should end cleanly at the first sentence period rather than mid-word in the second
    quote = extract_supporting_quote(chunk_text, claim, max_length=120)

    assert quote == "FarmDirect is a smart Android application developed to connect farmers and consumers directly."
    # Ensure no mid-word cut
    assert not quote.endswith("midd")
    assert not quote.endswith(" ")

