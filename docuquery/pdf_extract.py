"""PDF validation and page-level text extraction using pypdf."""

from __future__ import annotations

import io
import re
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from docuquery.config import MAX_PAGES, MAX_UPLOAD_BYTES, MIN_EXTRACTED_CHARS
from docuquery.errors import EmptyDocumentError, InvalidFileError, OversizedUploadError, ScannedPdfError
from docuquery.models import PageText

PDF_MAGIC = b"%PDF"
WHITESPACE_RE = re.compile(r"[ \t]+")
MULTI_NEWLINE_RE = re.compile(r"\n{3,}")


def sanitize_filename(filename: str | None) -> str:
    """Keep only a basename and force a .pdf suffix for stored metadata."""
    name = Path(filename or "document.pdf").name.strip() or "document.pdf"
    name = re.sub(r"[^\w.\- ()]", "_", name)
    if not name.lower().endswith(".pdf"):
        name = f"{name}.pdf"
    return name[:180]


def normalize_text(text: str) -> str:
    text = text.replace("\x00", " ").replace("\r", "\n")
    text = WHITESPACE_RE.sub(" ", text)
    text = MULTI_NEWLINE_RE.sub("\n\n", text)
    return text.strip()


def validate_pdf_bytes(data: bytes, filename: str | None = None) -> None:
    if not data:
        raise InvalidFileError("The uploaded file is empty.")
    if len(data) > MAX_UPLOAD_BYTES:
        limit_mb = MAX_UPLOAD_BYTES / (1024 * 1024)
        raise OversizedUploadError(f"The uploaded file exceeds the {limit_mb:.0f} MB size limit.")
    if filename and not str(filename).lower().endswith(".pdf"):
        raise InvalidFileError("Only PDF files are supported.")
    if not data.lstrip().startswith(PDF_MAGIC):
        raise InvalidFileError("The uploaded file is not a valid PDF.")


def extract_pages(data: bytes, filename: str | None = None) -> list[PageText]:
    """Extract text from each page and keep 1-based page numbers."""
    validate_pdf_bytes(data, filename)

    try:
        reader = PdfReader(io.BytesIO(data), strict=False)
    except (PdfReadError, OSError, ValueError) as exc:
        raise InvalidFileError("The PDF could not be read. It may be corrupted.") from exc

    if getattr(reader, "is_encrypted", False):
        try:
            unlocked = reader.decrypt("")
        except Exception as exc:  # pypdf raises several decrypt-related errors
            raise InvalidFileError("Encrypted PDFs are not supported.") from exc
        if unlocked == 0:
            raise InvalidFileError("Encrypted PDFs are not supported.")

    page_count = len(reader.pages)
    if page_count == 0:
        raise EmptyDocumentError("The PDF contains no pages.")
    if page_count > MAX_PAGES:
        raise InvalidFileError(f"The PDF has {page_count} pages, which exceeds the {MAX_PAGES}-page limit.")

    pages: list[PageText] = []
    total_chars = 0
    pages_with_images = 0

    for index, page in enumerate(reader.pages, start=1):
        try:
            raw = page.extract_text() or ""
        except Exception:
            raw = ""
        text = normalize_text(raw)
        pages.append(PageText(page_number=index, text=text))
        total_chars += len(text)
        try:
            if page.images:
                pages_with_images += 1
        except Exception:
            pass

    if total_chars == 0:
        if pages_with_images:
            raise ScannedPdfError()
        raise EmptyDocumentError()

    if total_chars < MIN_EXTRACTED_CHARS:
        if pages_with_images:
            raise ScannedPdfError()
        raise EmptyDocumentError(
            "The PDF contains too little extractable text to answer questions reliably."
        )

    return pages
