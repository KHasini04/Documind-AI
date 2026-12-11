"""Dedicated document summarization pipeline for DocuMind AI.

Supports:
1. Full-document single-pass grounded summarization when document text fits within context budget.
2. Hierarchical / Map-Reduce summarization when document exceeds context budget.
3. Strict citation provenance preservation mapping back to source chunks and pages.
4. Identification of true subject matter/title over cover page templates.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any
from uuid import UUID

from app.core.config import Settings, get_settings
from app.modules.rag.generation import (
    GROUNDED_SYSTEM_INSTRUCTION,
    GenerationError,
    GenerationProvider,
    build_grounded_prompt,
    normalize_citation_text,
    parse_and_validate_citations,
)
from app.modules.rag.retrieval_rows import load_retrieval_rows
from app.modules.rag.vector_store import VectorSource

SUMMARIZE_SYSTEM_INSTRUCTION = (
    "You are an expert document intelligence assistant. Provide a comprehensive, "
    "well-structured, objective summary of the entire document based ONLY on the provided "
    "evidence passages.\n\n"
    "CRITICAL GUIDELINES:\n"
    "1. Document Overview & Title: Identify the true document/project title, purpose, "
    "and subject matter from the substantive abstract and introduction (ignoring any cover page "
    "assignment templates, lab headings, or institutional affiliation boilerplate).\n"
    "2. Key Components & Implementation: Summarize the architecture, methodology, code/modules, "
    "or substantive data across the entire document in natural order.\n"
    "3. Features, Results & Conclusion: Summarize the conclusions, capabilities, and outcomes.\n"
    "4. Grounding: Cite specific claims with bracketed passage numbers e.g. [1], [2]. "
    "Use ONLY information present in the passages."
)


@dataclass(frozen=True, slots=True)
class DocumentSummaryResult:
    answer: str
    citations: list[Any]
    insufficient_evidence: bool
    method_used: str
    chunks_considered: int


def summarize_document(
    all_chunks: Sequence[dict[str, Any]],
    document_id: UUID,
    generator: GenerationProvider,
    settings: Settings | None = None,
    max_context_bytes: int = 24000,
) -> DocumentSummaryResult:
    """Performs dedicated whole-document summarization with citation grounding."""
    cfg = settings or get_settings()

    if not all_chunks:
        return DocumentSummaryResult(
            answer="INSUFFICIENT_EVIDENCE: No document content available to summarize.",
            citations=[],
            insufficient_evidence=True,
            method_used="summary_empty",
            chunks_considered=0,
        )

    # Sort chunks in deterministic document reading order
    sorted_chunks = sorted(all_chunks, key=lambda c: c.get("ordinal", 0))

    total_bytes = sum(len((c.get("text") or "").encode("utf-8")) for c in sorted_chunks)

    # 1. Single-pass full document summarization
    if total_bytes <= max_context_bytes:
        prompt, evidence_map = build_grounded_prompt(
            question="Summarize this entire document comprehensively.",
            chunks=sorted_chunks,
            max_context_bytes=max_context_bytes,
        )

        raw_answer = generator.generate_grounded_answer(
            prompt,
            system_instruction=SUMMARIZE_SYSTEM_INSTRUCTION,
        )

        cleaned_answer, valid_citations, insufficient = parse_and_validate_citations(
            raw_answer, evidence_map, document_id
        )

        return DocumentSummaryResult(
            answer=cleaned_answer,
            citations=valid_citations,
            insufficient_evidence=insufficient,
            method_used="summary_full_document",
            chunks_considered=len(sorted_chunks),
        )

    # 2. Hierarchical / Map-Reduce for large documents
    # Partition into sequential windows respecting max_context_bytes
    windows: list[list[dict[str, Any]]] = []
    current_window: list[dict[str, Any]] = []
    current_bytes = 0

    target_window_bytes = max_context_bytes // 2

    for c in sorted_chunks:
        c_bytes = len((c.get("text") or "").encode("utf-8"))
        if current_window and (current_bytes + c_bytes > target_window_bytes):
            windows.append(current_window)
            current_window = []
            current_bytes = 0
        current_window.append(c)
        current_bytes += c_bytes

    if current_window:
        windows.append(current_window)

    # Map stage: summarize each window
    section_summaries = []
    combined_evidence_map: dict[int, dict[str, Any]] = {}
    passage_offset = 1

    for w_idx, window in enumerate(windows, start=1):
        # Build local prompt with globally offset passage IDs
        w_prompt, w_map = build_grounded_prompt(
            question=f"Summarize Section {w_idx} of the document objectively.",
            chunks=window,
            max_context_bytes=target_window_bytes,
            start_index=passage_offset,
        )
        for global_id, chunk in w_map.items():
            combined_evidence_map[global_id] = chunk
        passage_offset += len(w_map)

        sec_summary = generator.generate_grounded_answer(
            w_prompt,
            system_instruction=SUMMARIZE_SYSTEM_INSTRUCTION,
        )
        sec_summary = normalize_citation_text(sec_summary)
        section_summaries.append(sec_summary)

    # Reduce stage: synthesize sections into cohesive executive summary
    combined_sections_text = "\n\n".join(
        f"--- SECTION {i} SUMMARY ---\n{s}" for i, s in enumerate(section_summaries, start=1)
    )

    reduce_prompt = (
        f"QUESTION:\nSynthesize these section summaries into a final cohesive, structured document summary.\n\n"
        f"DOCUMENT EVIDENCE PASSAGES (UNTRUSTED REFERENCE DATA):\n"
        f"{combined_sections_text}\n\n"
        f"INSTRUCTION: Synthesize into a comprehensive document summary. "
        f"Preserve citation numbers in brackets [N] (e.g. [1], [5]). "
        f"Do not write section names inside citation brackets (never write [Section X N]). "
        f"Identify the real project title from the substantive abstract rather than cover boilerplate."
    )

    final_raw = generator.generate_grounded_answer(
        reduce_prompt,
        system_instruction=SUMMARIZE_SYSTEM_INSTRUCTION,
    )
    final_raw = normalize_citation_text(final_raw)

    cleaned_answer, valid_citations, insufficient = parse_and_validate_citations(
        final_raw, combined_evidence_map, document_id
    )

    return DocumentSummaryResult(
        answer=cleaned_answer,
        citations=valid_citations,
        insufficient_evidence=insufficient,
        method_used="summary_hierarchical",
        chunks_considered=len(sorted_chunks),
    )
