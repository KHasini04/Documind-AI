import os
import tempfile
import zipfile
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from pathlib import Path, PurePosixPath
from typing import BinaryIO, Protocol
from uuid import UUID

from app.core.config import Settings
from app.modules.documents.errors import (
    EmptyDocumentError,
    InvalidDocumentError,
    StorageError,
    UnsupportedDocumentError,
    UploadTooLargeError,
)

MIME_TYPES = {
    "pdf": "application/pdf",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "txt": "text/plain",
}
MAX_DOCX_MEMBERS = 10_000
MAX_DOCX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024


class DocumentStorage(Protocol):
    def put(
        self,
        *,
        owner_id: UUID,
        document_id: UUID,
        extension: str,
        source: BinaryIO,
        max_bytes: int,
    ) -> tuple[str, int]: ...

    def materialize(self, key: str) -> Iterator[Path]: ...

    def open_read(self, key: str) -> BinaryIO: ...

    def delete(self, key: str) -> None: ...


class LocalDocumentStorage:
    """Private local storage; keys contain UUIDs only, never client filenames."""

    def __init__(self, root: Path) -> None:
        self.root = root.expanduser().resolve()
        repository_root = Path(__file__).resolve().parents[4]
        frontend_root = (repository_root / "frontend").resolve()
        if self.root == frontend_root or frontend_root in self.root.parents:
            raise StorageError("Document storage cannot be inside the frontend directory.")

    def put(
        self,
        *,
        owner_id: UUID,
        document_id: UUID,
        extension: str,
        source: BinaryIO,
        max_bytes: int,
    ) -> tuple[str, int]:
        key = f"{owner_id}/{document_id}.{extension}"
        destination = self.path_for_key(key)
        temporary_path: Path | None = None
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="wb", prefix=".upload-", dir=destination.parent, delete=False
            ) as temporary_file:
                temporary_path = Path(temporary_file.name)
                total = 0
                prefix = bytearray()
                source.seek(0)
                while chunk := source.read(64 * 1024):
                    total += len(chunk)
                    if total > max_bytes:
                        raise UploadTooLargeError("The file exceeds the configured upload limit.")
                    if len(prefix) < 8192:
                        prefix.extend(chunk[: 8192 - len(prefix)])
                    temporary_file.write(chunk)
                if total == 0:
                    raise EmptyDocumentError("The uploaded file is empty.")
                self._validate_signature(extension, bytes(prefix), temporary_path)
            os.replace(temporary_path, destination)
            return key, total
        except (
            EmptyDocumentError,
            InvalidDocumentError,
            UnsupportedDocumentError,
            UploadTooLargeError,
        ):
            raise
        except OSError as error:
            raise StorageError("The document could not be stored safely.") from error
        finally:
            if temporary_path is not None:
                with suppress(OSError):
                    temporary_path.unlink(missing_ok=True)

    def path_for_key(self, key: str) -> Path:
        candidate_key = PurePosixPath(key)
        if (
            candidate_key.is_absolute()
            or len(candidate_key.parts) != 2
            or any(part in {"", ".", ".."} for part in candidate_key.parts)
        ):
            raise StorageError("The stored document reference is invalid.")
        candidate = (self.root / Path(*candidate_key.parts)).resolve()
        if self.root not in candidate.parents:
            raise StorageError("The stored document reference is invalid.")
        return candidate

    @contextmanager
    def materialize(self, key: str) -> Iterator[Path]:
        """Provide a private local path; remote adapters may stage a managed temp copy."""
        yield self.path_for_key(key)

    def open_read(self, key: str) -> BinaryIO:
        path = self.path_for_key(key)
        try:
            return path.open("rb")
        except OSError as error:
            raise StorageError("The requested document file is unavailable.") from error

    def delete(self, key: str) -> None:
        path = self.path_for_key(key)
        try:
            path.unlink(missing_ok=True)
            path.parent.rmdir()
        except OSError as error:
            if path.exists():
                raise StorageError(
                    "The document could not be removed from private storage."
                ) from error

    @staticmethod
    def _validate_signature(extension: str, prefix: bytes, path: Path) -> None:
        if extension == "pdf":
            if b"%PDF-" not in prefix[:1024]:
                raise InvalidDocumentError("The file content does not match a PDF document.")
            return
        if extension == "docx":
            try:
                with zipfile.ZipFile(path) as archive:
                    members = archive.infolist()
                    uncompressed_size = sum(item.file_size for item in members)
                    names = {item.filename for item in members}
                    if (
                        len(members) > MAX_DOCX_MEMBERS
                        or uncompressed_size > MAX_DOCX_UNCOMPRESSED_BYTES
                    ):
                        raise InvalidDocumentError(
                            "The DOCX package exceeds safe processing limits."
                        )
                    if "[Content_Types].xml" not in names or "word/document.xml" not in names:
                        raise InvalidDocumentError(
                            "The file content does not match a DOCX document."
                        )
            except zipfile.BadZipFile as error:
                raise InvalidDocumentError("The DOCX file is corrupted or invalid.") from error
            return
        if extension == "txt":
            if b"\x00" in prefix:
                raise InvalidDocumentError("The file content does not look like a text document.")
            return
        raise UnsupportedDocumentError("Only PDF, DOCX and TXT files are supported.")


def create_document_storage(settings: Settings) -> DocumentStorage:
    """Central adapter factory for a future approved private object-store backend."""
    return LocalDocumentStorage(settings.document_storage_dir)
