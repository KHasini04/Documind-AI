from dataclasses import dataclass
from uuid import UUID, uuid4

import pytest

from app.modules.rag.chunking import ChunkingConfig, chunk_document_segments


@dataclass(frozen=True)
class Segment:
    id: UUID
    document_id: UUID
    ordinal: int
    text: str
    source_kind: str
    source_index: int
    page_number: int | None = None


def segment(
    text: str,
    *,
    kind: str = "txt_line",
    index: int = 1,
    ordinal: int = 0,
    document_id: UUID | None = None,
    page: int | None = None,
    segment_id: UUID | None = None,
) -> Segment:
    return Segment(
        id=segment_id or uuid4(),
        document_id=document_id or UUID(int=1),
        ordinal=ordinal,
        text=text,
        source_kind=kind,
        source_index=index,
        page_number=page,
    )


def test_pdf_chunks_keep_page_and_source_segment_provenance() -> None:
    first = segment("Page one", kind="pdf_page", index=2, ordinal=0, page=2)
    second = segment("Page two", kind="pdf_page", index=3, ordinal=1, page=3)

    chunks = chunk_document_segments([first, second])

    assert [chunk.text for chunk in chunks] == ["Page one", "Page two"]
    assert chunks[0].page_number == 2
    assert chunks[1].page_number == 3
    assert chunks[0].sources[0].source_kind == "pdf_page"
    assert chunks[0].sources[0].source_index == 2
    assert chunks[0].source_segment_ids == (first.id,)


def test_docx_paragraphs_and_table_rows_preserve_each_source() -> None:
    paragraph = segment("Opening paragraph", kind="docx_paragraph", index=1, ordinal=0)
    row = segment("Cell A | Cell B", kind="docx_table_row", index=2, ordinal=1)

    chunks = chunk_document_segments([paragraph, row])

    assert [chunk.text for chunk in chunks] == ["Opening paragraph", "Cell A | Cell B"]
    assert chunks[0].sources[0].source_kind == "docx_paragraph"
    assert chunks[1].sources[0].source_kind == "docx_table_row"
    assert chunks[1].sources[0].source_index == 2


def test_txt_lines_pack_together_and_retain_all_line_provenance() -> None:
    line1 = segment("First line", kind="txt_line", index=4, ordinal=0)
    line2 = segment("Second line", kind="txt_line", index=7, ordinal=1)

    chunks = chunk_document_segments([line1, line2])

    assert len(chunks) == 1
    assert chunks[0].text == "First line\n\nSecond line"
    assert chunks[0].source_segment_ids == (line1.id, line2.id)
    assert [source.source_index for source in chunks[0].sources] == [4, 7]


def test_output_order_follows_segment_ordinal_not_input_order() -> None:
    late = segment("Second", index=2, ordinal=1)
    early = segment("First", index=1, ordinal=0)

    chunks = chunk_document_segments([late, early])

    assert [chunk.text for chunk in chunks] == ["First\n\nSecond"]
    assert [source.source_index for source in chunks[0].sources] == [1, 2]
    assert chunks[0].ordinal == 0


def test_overlap_is_applied_when_long_segment_is_split() -> None:
    source = segment("abcdefghijk")

    chunks = chunk_document_segments([source], ChunkingConfig(chunk_size=6, chunk_overlap=2))

    assert [chunk.text for chunk in chunks] == ["abcdef", "efghij", "ijk"]
    assert all(chunk.source_segment_ids == (source.id,) for chunk in chunks)


def test_identical_overlapping_chunks_are_deduplicated() -> None:
    chunks = chunk_document_segments(
        [segment("x" * 20)], ChunkingConfig(chunk_size=6, chunk_overlap=5)
    )

    assert len({chunk.id for chunk in chunks}) == len(chunks)


def test_empty_input_and_blank_segments_produce_no_chunks() -> None:
    assert chunk_document_segments([]) == []
    assert chunk_document_segments([segment(" \n\t ")]) == []


@pytest.mark.parametrize("text", ["తెలుగు వాక్యం", "हिन्दी वाक्य", "English text"])
def test_telugu_hindi_and_english_unicode_are_preserved(text: str) -> None:
    chunks = chunk_document_segments([segment(text)], ChunkingConfig(chunk_size=3, chunk_overlap=1))

    assert all(chunk.text for chunk in chunks)
    assert all(chunk.source_segment_ids for chunk in chunks)
    assert all(chunk.text in text for chunk in chunks)


def test_ids_are_deterministic_for_same_content_version_and_source_coordinates() -> None:
    document_id = UUID(int=2)
    first = segment("Stable content", document_id=document_id, segment_id=UUID(int=3))
    reextracted = segment("Stable content", document_id=document_id, segment_id=UUID(int=4))

    first_chunk = chunk_document_segments([first])[0]
    second_chunk = chunk_document_segments([reextracted])[0]
    changed_version = chunk_document_segments([first], ChunkingConfig(pipeline_version="chunk-v2"))[
        0
    ]

    assert first_chunk.id == second_chunk.id
    assert first_chunk.id != changed_version.id


def test_very_long_segment_is_split_with_bounded_chunk_sizes() -> None:
    text = "".join(chr(97 + index % 26) for index in range(10001))
    source = segment(text)

    chunks = chunk_document_segments([source], ChunkingConfig(chunk_size=1000, chunk_overlap=100))

    assert len(chunks) > 10
    assert max(len(chunk.text) for chunk in chunks) <= 1000
    assert all(chunk.source_segment_ids == (source.id,) for chunk in chunks)
    assert chunks[0].text[-100:] == chunks[1].text[:100]


def test_exact_size_and_invalid_configuration_boundaries() -> None:
    chunks = chunk_document_segments([segment("x" * 8)], ChunkingConfig(8, 0))
    assert len(chunks) == 1
    assert chunks[0].text == "x" * 8
    with pytest.raises(ValueError, match="smaller than chunk_size"):
        ChunkingConfig(chunk_size=8, chunk_overlap=8)
    with pytest.raises(ValueError, match="greater than zero"):
        ChunkingConfig(chunk_size=0)


def test_mixed_document_segments_are_rejected() -> None:
    first = segment("one", document_id=UUID(int=1))
    second = segment("two", document_id=UUID(int=2), ordinal=1)

    with pytest.raises(ValueError, match="same document"):
        chunk_document_segments([first, second])
