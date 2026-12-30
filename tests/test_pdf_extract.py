from __future__ import annotations

import pytest

from docuquery.errors import EmptyDocumentError, InvalidFileError, OversizedUploadError, ScannedPdfError
from docuquery.pdf_extract import extract_pages, sanitize_filename, validate_pdf_bytes
from docuquery.config import MAX_UPLOAD_BYTES


def test_sanitize_filename_strips_paths_and_forces_pdf():
    assert sanitize_filename(r"..\secret\report.pdf") == "report.pdf"
    assert sanitize_filename("notes").endswith(".pdf")


def test_extract_pages_preserves_page_numbers(sample_pdf_bytes):
    pages = extract_pages(sample_pdf_bytes, "finance.pdf")
    assert len(pages) == 2
    assert pages[0].page_number == 1
    assert pages[1].page_number == 2
    assert "18.4 million" in pages[0].text
    assert "0.18 per share" in pages[1].text


def test_rejects_non_pdf_bytes():
    with pytest.raises(InvalidFileError):
        validate_pdf_bytes(b"this is not a pdf", "notes.txt")


def test_rejects_invalid_pdf_header_even_with_pdf_name():
    with pytest.raises(InvalidFileError):
        extract_pages(b"%NOTPDF fake content", "report.pdf")


def test_rejects_oversized_upload():
    data = b"%PDF" + b"x" * (MAX_UPLOAD_BYTES + 10)
    with pytest.raises(OversizedUploadError):
        validate_pdf_bytes(data, "huge.pdf")


def test_empty_pdf_raises(empty_pdf_bytes):
    with pytest.raises(EmptyDocumentError):
        extract_pages(empty_pdf_bytes, "empty.pdf")


def test_scanned_pdf_raises(scanned_pdf_bytes):
    with pytest.raises(ScannedPdfError):
        extract_pages(scanned_pdf_bytes, "scan.pdf")
