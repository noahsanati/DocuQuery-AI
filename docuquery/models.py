"""Shared data structures for documents, retrieval, and answers."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class PageText:
    page_number: int
    text: str


@dataclass
class TextChunk:
    chunk_id: str
    document_id: str
    filename: str
    page_number: int
    text: str


@dataclass
class DocumentRecord:
    document_id: str
    filename: str
    page_count: int
    char_count: int
    pages: list[PageText]
    chunks: list[TextChunk] = field(default_factory=list)

    def to_summary(self) -> dict[str, Any]:
        return {
            "document_id": self.document_id,
            "filename": self.filename,
            "page_count": self.page_count,
            "char_count": self.char_count,
            "chunk_count": len(self.chunks),
        }


@dataclass
class RetrievedChunk:
    chunk: TextChunk
    score: float

    def to_source(self, question: str = "") -> dict[str, Any]:
        from docuquery.untrusted import select_excerpt

        excerpt = select_excerpt(self.chunk.text, question)
        return {
            "document_id": self.chunk.document_id,
            "filename": self.chunk.filename,
            "page_number": self.chunk.page_number,
            "score": round(self.score, 4),
            "excerpt": excerpt,
        }


@dataclass
class QueryResult:
    question: str
    answer: str
    abstained: bool
    reason: str | None
    sources: list[dict[str, Any]]
    model: str
    retrieval_score: float | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "question": self.question,
            "answer": self.answer,
            "abstained": self.abstained,
            "reason": self.reason,
            "sources": self.sources,
            "model": self.model,
            "retrieval_score": self.retrieval_score,
        }
