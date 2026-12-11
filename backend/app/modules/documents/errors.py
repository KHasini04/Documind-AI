class DocumentUploadError(ValueError):
    """A safe-to-display upload validation error."""


class UnsupportedDocumentError(DocumentUploadError):
    """The extension or declared media type is unsupported."""


class EmptyDocumentError(DocumentUploadError):
    """The upload contains no bytes or no extractable text."""


class UploadTooLargeError(DocumentUploadError):
    """The upload exceeds the configured byte limit."""


class InvalidDocumentError(DocumentUploadError):
    """The file signature or container is invalid."""


class ExtractionError(ValueError):
    """An expected extraction failure with a safe public message."""


class StorageError(RuntimeError):
    """A private storage operation failed."""
