"""Split page text into overlapping chunks while preserving page numbers."""

from __future__ import annotations

from docuquery.config import CHUNK_OVERLAP, CHUNK_SIZE
from docuquery.models import PageText, TextChunk


def _split_point(text: str, start: int, end: int) -> int:
    """Prefer breaking on a sentence or space so chunks stay readable."""
    if end >= len(text):
        return len(text)
    window = text[start:end]
    for separator in (". ", ".\n", "; ", "\n"):
        index = window.rfind(separator)
        if index >= int(len(window) * 0.5):
            return start + index + len(separator)
    space = window.rfind(" ")
    if space >= int(len(window) * 0.5):
        return start + space + 1
    return end


def chunk_pages(
    pages: list[PageText],
    document_id: str,
    filename: str,
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP,
) -> list[TextChunk]:
    chunks: list[TextChunk] = []
    chunk_index = 0

    for page in pages:
        text = page.text.strip()
        if not text:
            continue

        if len(text) <= chunk_size:
            chunks.append(
                TextChunk(
                    chunk_id=f"{document_id}-{chunk_index}",
                    document_id=document_id,
                    filename=filename,
                    page_number=page.page_number,
                    text=text,
                )
            )
            chunk_index += 1
            continue

        start = 0
        while start < len(text):
            end = _split_point(text, start, min(len(text), start + chunk_size))
            piece = text[start:end].strip()
            if piece:
                chunks.append(
                    TextChunk(
                        chunk_id=f"{document_id}-{chunk_index}",
                        document_id=document_id,
                        filename=filename,
                        page_number=page.page_number,
                        text=piece,
                    )
                )
                chunk_index += 1
            if end >= len(text):
                break
            start = max(end - overlap, start + 1)

    return chunks
