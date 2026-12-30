"""Domain errors mapped to HTTP responses by the API layer."""

from __future__ import annotations


class DocuQueryError(Exception):
    """Base error with a stable machine-readable code."""

    def __init__(self, message: str, code: str = "docuquery_error", status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code


class InvalidFileError(DocuQueryError):
    def __init__(self, message: str = "The uploaded file is not a valid PDF."):
        super().__init__(message, code="invalid_file", status_code=400)


class OversizedUploadError(DocuQueryError):
    def __init__(self, message: str = "The uploaded file exceeds the size limit."):
        super().__init__(message, code="oversized_upload", status_code=413)


class EmptyDocumentError(DocuQueryError):
    def __init__(self, message: str = "The PDF contains no extractable text."):
        super().__init__(message, code="empty_document", status_code=422)


class ScannedPdfError(DocuQueryError):
    def __init__(
        self,
        message: str = (
            "This PDF appears to be scanned or image-only. "
            "DocuQuery AI needs selectable text and does not run OCR."
        ),
    ):
        super().__init__(message, code="scanned_pdf", status_code=422)


class ModelUnavailableError(DocuQueryError):
    def __init__(
        self,
        message: str = "The local Llama 3.2 model is unavailable. Start Ollama and try again.",
    ):
        super().__init__(message, code="model_unavailable", status_code=503)


class DocumentNotFoundError(DocuQueryError):
    def __init__(self, message: str = "The requested document was not found."):
        super().__init__(message, code="document_not_found", status_code=404)


class NoDocumentsError(DocuQueryError):
    def __init__(self, message: str = "Upload at least one PDF before asking a question."):
        super().__init__(message, code="no_documents", status_code=400)


class DocumentLimitError(DocuQueryError):
    def __init__(self, message: str = "The document limit has been reached. Remove a PDF and try again."):
        super().__init__(message, code="document_limit", status_code=400)
