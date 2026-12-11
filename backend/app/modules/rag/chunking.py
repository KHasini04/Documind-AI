"""Structure-aware, deterministic chunking of persisted document segments.

Chunk limits are measured in Unicode grapheme-like clusters, not words or
English-specific tokens. This keeps Telugu, Hindi, and other Unicode text
intact while making chunk sizing deterministic without a tokenizer dependency.
"""

from __future__ import annotations

import hashlib
import unicodedata
from dataclasses import dataclass
from typing import Protocol
from uuid import UUID

DEFAULT_CHUNK_SIZE = 1200
DEFAULT_CHUNK_OVERLAP = 160
DEFAULT_PIPELINE_VERSION = "chunk-v1"


class SegmentLike(Protocol):
    id: UUID
    document_id: UUID
    ordinal: int
    text: str
    source_kind: str
    source_index: int
    page_number: int | None


@dataclass(frozen=True, slots=True)
class ChunkingConfig:
    """Chunk size and overlap, measured in Unicode grapheme-like clusters."""

    chunk_size: int = DEFAULT_CHUNK_SIZE
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP
    pipeline_version: str = DEFAULT_PIPELINE_VERSION

    def __post_init__(self) -> None:
        if self.chunk_size <= 0:
            raise ValueError("chunk_size must be greater than zero")
        if self.chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative")
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")
        if not self.pipeline_version.strip():
            raise ValueError("pipeline_version cannot be empty")


@dataclass(frozen=True, slots=True)
class ChunkSource:
    segment_id: UUID
    source_kind: str
    source_index: int
    page_number: int | None


@dataclass(frozen=True, slots=True)
class DocumentChunk:
    id: str
    document_id: UUID
    ordinal: int
    text: str
    source_segment_ids: tuple[UUID, ...]
    sources: tuple[ChunkSource, ...]
    page_number: int | None
    source_kind: str
    source_index: int


def chunk_document_segments(
    segments: list[SegmentLike] | tuple[SegmentLike, ...],
    config: ChunkingConfig | None = None,
) -> list[DocumentChunk]:
    """Chunk ordered extracted segments while retaining source provenance.

    Adjacent segments of the same source kind are grouped up to the configured
    size. PDF pages and transitions between DOCX paragraphs/table rows remain
    structural boundaries. Oversized individual segments are split with
    overlap. Segment UUIDs are retained in chunk provenance but deliberately
    excluded from the ID digest, so re-extracting unchanged content with new
    segment row IDs does not change chunk IDs.
    """

    if not segments:
        return []
    settings = config or ChunkingConfig()
    ordered = sorted(segments, key=lambda item: item.ordinal)
    document_ids = {item.document_id for item in ordered}
    if len(document_ids) != 1:
        raise ValueError("All segments must belong to the same document")
    if len({item.ordinal for item in ordered}) != len(ordered):
        raise ValueError("Segment ordinals must be unique")

    chunks: list[DocumentChunk] = []
    run: list[SegmentLike] = []
    run_kind: str | None = None

    def flush() -> None:
        nonlocal run, run_kind
        if not run:
            return
        chunks.extend(_chunk_run(run, len(chunks), settings))
        run = []
        run_kind = None

    for segment in ordered:
        text = segment.text.strip()
        if not text:
            continue
        # A PDF page is its own provenance boundary. For paragraph/table/line
        # extraction, only adjacent segments of the same kind are packed.
        must_split = run and (
            segment.source_kind != run_kind
            or segment.source_kind == "pdf_page"
            or (run[-1].source_kind == "pdf_page")
        )
        if must_split:
            flush()
        if not run:
            run_kind = segment.source_kind
        run.append(segment)
    flush()
    return chunks


def _chunk_run(
    segments: list[SegmentLike], start_ordinal: int, config: ChunkingConfig
) -> list[DocumentChunk]:
    """Pack adjacent same-kind segments; split only when the target is exceeded."""

    chunks: list[DocumentChunk] = []
    text_clusters: list[str] = []
    provenance: list[SegmentLike] = []
    document_id = segments[0].document_id

    def emit() -> None:
        nonlocal text_clusters, provenance
        text = "".join(text_clusters).strip()
        if text:
            unique_sources = tuple(dict.fromkeys(source.id for source in provenance))
            source_refs = tuple(
                ChunkSource(source.id, source.source_kind, source.source_index, source.page_number)
                for source in _unique_segments(provenance)
            )
            first = provenance[0]
            chunk_id = _chunk_id(document_id, config.pipeline_version, text, provenance)
            if all(chunk.id != chunk_id for chunk in chunks):
                chunks.append(
                    DocumentChunk(
                        id=chunk_id,
                        document_id=document_id,
                        ordinal=start_ordinal + len(chunks),
                        text=text,
                        source_segment_ids=unique_sources,
                        sources=source_refs,
                        page_number=first.page_number
                        if all(source.page_number == first.page_number for source in provenance)
                        else None,
                        source_kind=first.source_kind,
                        source_index=first.source_index,
                    )
                )
        text_clusters = []
        provenance = []

    for segment in segments:
        segment_clusters = _grapheme_clusters(segment.text.strip())
        if not segment_clusters:
            continue
        separator = ["\n\n"] if text_clusters else []
        if (
            text_clusters
            and len(text_clusters) + len(separator) + len(segment_clusters) <= config.chunk_size
        ):
            text_clusters.extend(separator)
            text_clusters.extend(segment_clusters)
            provenance.append(segment)
            continue
        if len(segment_clusters) <= config.chunk_size:
            if text_clusters:
                emit()
            text_clusters = list(segment_clusters)
            provenance = [segment]
            continue
        if text_clusters:
            emit()
        # Individual segment splitting is preferred over joining unrelated
        # source material simply to fill the remaining space in a chunk.
        for offset in _window_offsets(len(segment_clusters), config):
            end = min(offset + config.chunk_size, len(segment_clusters))
            part = segment_clusters[offset:end]
            if not part:
                continue
            text_clusters = list(part)
            provenance = [segment]
            emit()
            if end == len(segment_clusters):
                break
        # Continue packing later adjacent segments in a fresh chunk.
    if text_clusters:
        emit()
    return chunks


def _window_offsets(length: int, config: ChunkingConfig) -> list[int]:
    if length <= config.chunk_size:
        return [0]
    step = config.chunk_size - config.chunk_overlap
    return list(range(0, length, step))


def _unique_segments(segments: list[SegmentLike]) -> list[SegmentLike]:
    seen: set[UUID] = set()
    unique: list[SegmentLike] = []
    for segment in segments:
        if segment.id not in seen:
            seen.add(segment.id)
            unique.append(segment)
    return unique


def _chunk_id(
    document_id: UUID,
    pipeline_version: str,
    text: str,
    provenance: list[SegmentLike],
) -> str:
    source_key = ";".join(
        f"{item.source_kind}:{item.source_index}:{item.page_number or ''}" for item in provenance
    )
    payload = "\0".join((str(document_id), pipeline_version, source_key, text))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _grapheme_clusters(text: str) -> list[str]:
    """Group combining marks, variation selectors, and ZWJ sequences together.

    This intentionally implements the subset needed to avoid breaking common
    composed-script text and emoji sequences without adding a regex dependency.
    Chunk lengths remain stable for a given Python Unicode database version.
    """

    clusters: list[str] = []
    join_next = False
    regional_count = 0
    for character in text:
        codepoint = ord(character)
        is_mark = unicodedata.category(character).startswith("M")
        is_variation = 0xFE00 <= codepoint <= 0xFE0F or 0xE0100 <= codepoint <= 0xE01EF
        is_modifier = 0x1F3FB <= codepoint <= 0x1F3FF
        is_regional = 0x1F1E6 <= codepoint <= 0x1F1FF
        if not clusters or (
            not is_mark
            and not is_variation
            and not is_modifier
            and not join_next
            and character != "\u200d"
            and not (is_regional and regional_count % 2)
        ):
            clusters.append(character)
        else:
            clusters[-1] += character
        join_next = character == "\u200d"
        regional_count = regional_count + 1 if is_regional else 0
    return clusters
