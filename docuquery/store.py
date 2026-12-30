"""In-memory document store for a local single-user demo."""

from __future__ import annotations

import threading
import uuid

from docuquery.chunking import chunk_pages
from docuquery.config import MAX_DOCUMENTS
from docuquery.errors import DocumentLimitError, DocumentNotFoundError
from docuquery.models import DocumentRecord, PageText, TextChunk
from docuquery.pdf_extract import extract_pages, sanitize_filename
from docuquery.retriever import TfidfRetriever


class DocumentStore:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._documents: dict[str, DocumentRecord] = {}
        self.retriever = TfidfRetriever()

    def reset(self) -> None:
        with self._lock:
            self._documents.clear()
            self.retriever.rebuild([])

    def list_documents(self) -> list[dict]:
        with self._lock:
            return [record.to_summary() for record in self._documents.values()]

    def get(self, document_id: str) -> DocumentRecord:
        with self._lock:
            record = self._documents.get(document_id)
        if record is None:
            raise DocumentNotFoundError()
        return record

    def add_pdf(self, data: bytes, filename: str | None) -> DocumentRecord:
        safe_name = sanitize_filename(filename)
        pages = extract_pages(data, filename=safe_name)
        document_id = uuid.uuid4().hex[:12]
        chunks = chunk_pages(pages, document_id=document_id, filename=safe_name)
        record = DocumentRecord(
            document_id=document_id,
            filename=safe_name,
            page_count=len(pages),
            char_count=sum(len(page.text) for page in pages),
            pages=pages,
            chunks=chunks,
        )
        with self._lock:
            if len(self._documents) >= MAX_DOCUMENTS:
                raise DocumentLimitError(f"At most {MAX_DOCUMENTS} documents can be loaded at once.")
            self._documents[document_id] = record
            self._rebuild_locked()
        return record

    def delete(self, document_id: str) -> None:
        with self._lock:
            if document_id not in self._documents:
                raise DocumentNotFoundError()
            del self._documents[document_id]
            self._rebuild_locked()

    def all_chunks(self) -> list[TextChunk]:
        with self._lock:
            chunks: list[TextChunk] = []
            for record in self._documents.values():
                chunks.extend(record.chunks)
            return chunks

    def has_documents(self) -> bool:
        with self._lock:
            return bool(self._documents)

    def _rebuild_locked(self) -> None:
        chunks: list[TextChunk] = []
        for record in self._documents.values():
            chunks.extend(record.chunks)
        self.retriever.rebuild(chunks)


store = DocumentStore()
