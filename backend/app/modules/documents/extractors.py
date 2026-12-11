import zipfile
from dataclasses import dataclass
from pathlib import Path

import pymupdf
from charset_normalizer import from_bytes
from docx import Document as open_docx
from docx.table import Table
from docx.text.paragraph import Paragraph

from app.modules.documents.errors import EmptyDocumentError, ExtractionError


@dataclass(frozen=True)
class ExtractedSegment:
    ordinal: int
    text: str
    source_kind: str
    source_index: int
    page_number: int | None = None


def extract_document(path: Path, extension: str) -> list[ExtractedSegment]:
    if extension == "pdf":
        segments = _extract_pdf(path)
    elif extension == "docx":
        segments = _extract_docx(path)
    elif extension == "txt":
        segments = _extract_txt(path)
    else:
        raise ExtractionError("This file type is not supported for text extraction.")
    if not segments:
        raise EmptyDocumentError(
            "No extractable text was found. Scanned documents are not supported in this phase."
        )
    return segments


def _extract_pdf(path: Path) -> list[ExtractedSegment]:
    segments: list[ExtractedSegment] = []
    try:
        with pymupdf.open(path) as document:
            if document.needs_pass:
                raise ExtractionError("Password-protected PDFs are not supported.")
            for index, page in enumerate(document, start=1):
                text = page.get_text("text").strip()
                if text:
                    segments.append(
                        ExtractedSegment(
                            ordinal=len(segments),
                            text=text,
                            source_kind="pdf_page",
                            source_index=index,
                            page_number=index,
                        )
                    )
    except ExtractionError:
        raise
    except (pymupdf.FileDataError, ValueError, RuntimeError) as error:
        raise ExtractionError("The PDF is corrupted or could not be read.") from error
    if not segments:
        raise EmptyDocumentError(
            "No extractable text was found. Scanned PDFs are not supported in this phase."
        )
    return segments


def _extract_docx(path: Path) -> list[ExtractedSegment]:
    segments: list[ExtractedSegment] = []
    try:
        document = open_docx(path)
        for item in document.iter_inner_content():
            if isinstance(item, Paragraph):
                text = item.text.strip()
                if text:
                    segments.append(
                        ExtractedSegment(len(segments), text, "docx_paragraph", len(segments) + 1)
                    )
            elif isinstance(item, Table):
                for row in item.rows:
                    text = " | ".join(" ".join(cell.text.split()) for cell in row.cells).strip()
                    if text:
                        segments.append(
                            ExtractedSegment(
                                len(segments), text, "docx_table_row", len(segments) + 1
                            )
                        )
    except (zipfile.BadZipFile, KeyError, ValueError, OSError) as error:
        raise ExtractionError("The DOCX file is corrupted or could not be read.") from error
    if not segments:
        raise EmptyDocumentError("No extractable text was found in this DOCX file.")
    return segments


def _extract_txt(path: Path) -> list[ExtractedSegment]:
    try:
        content = path.read_bytes()
    except OSError as error:
        raise ExtractionError("The text file could not be read.") from error
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        if content.startswith((b"\xff\xfe", b"\xfe\xff")):
            try:
                text = content.decode("utf-16")
            except UnicodeDecodeError:
                raise ExtractionError(
                    "The text file encoding could not be detected safely."
                ) from None
        else:
            match = from_bytes(content).best()
            if match is not None and match.coherence >= 0.2 and match.chaos <= 0.25:
                text = str(match)
            else:
                try:
                    text = content.decode("cp1252")
                except UnicodeDecodeError:
                    raise ExtractionError(
                        "The text file encoding could not be detected safely."
                    ) from None

    segments: list[ExtractedSegment] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        if line.strip():
            segments.append(ExtractedSegment(len(segments), line.strip(), "txt_line", line_number))
    return segments
