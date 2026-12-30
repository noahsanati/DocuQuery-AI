"""End-to-end question answering over uploaded PDFs."""

from __future__ import annotations

from docuquery.config import MIN_SIMILARITY, OLLAMA_MODEL, TOP_K
from docuquery.errors import NoDocumentsError
from docuquery import generator
from docuquery.models import QueryResult
from docuquery.store import DocumentStore, store as default_store
from docuquery.untrusted import (
    answer_matches_question,
    looks_like_jailbreak_question,
    missing_question_constraints,
    neutralize_document_text,
)

ABSTAIN_MESSAGE = (
    "I cannot answer this from the uploaded documents. "
    "The retrieved pages do not contain enough supporting information."
)


def answer_question(
    question: str,
    document_ids: list[str] | None = None,
    document_store: DocumentStore | None = None,
    generate_fn=None,
) -> QueryResult:
    active_store = document_store or default_store
    cleaned = question.strip()
    if not cleaned:
        raise ValueError("Question cannot be empty.")
    if not active_store.has_documents():
        raise NoDocumentsError()
    if looks_like_jailbreak_question(cleaned):
        return QueryResult(
            question=cleaned,
            answer=ABSTAIN_MESSAGE,
            abstained=True,
            reason="unsupported_instruction",
            sources=[],
            model=OLLAMA_MODEL,
            retrieval_score=None,
        )

    retrieved = active_store.retriever.search(
        cleaned,
        top_k=TOP_K,
        min_similarity=MIN_SIMILARITY,
        document_ids=document_ids,
    )
    if not retrieved:
        return QueryResult(
            question=cleaned,
            answer=ABSTAIN_MESSAGE,
            abstained=True,
            reason="low_retrieval_score",
            sources=[],
            model=OLLAMA_MODEL,
            retrieval_score=None,
        )

    sources = [item.to_source(cleaned) for item in retrieved]
    best_score = retrieved[0].score
    excerpts = [neutralize_document_text(item.chunk.text) for item in retrieved]
    if missing_question_constraints(cleaned, excerpts):
        return QueryResult(
            question=cleaned,
            answer=ABSTAIN_MESSAGE,
            abstained=True,
            reason="missing_question_constraints",
            sources=sources,
            model=OLLAMA_MODEL,
            retrieval_score=round(best_score, 4),
        )
    generate = generate_fn or generator.generate_answer
    raw_answer = generate(cleaned, retrieved)
    if generator.looks_like_abstention(raw_answer, cleaned) or not answer_matches_question(cleaned, raw_answer):
        return QueryResult(
            question=cleaned,
            answer=ABSTAIN_MESSAGE,
            abstained=True,
            reason="model_abstained",
            sources=sources,
            model=OLLAMA_MODEL,
            retrieval_score=round(best_score, 4),
        )

    return QueryResult(
        question=cleaned,
        answer=raw_answer,
        abstained=False,
        reason=None,
        sources=sources,
        model=OLLAMA_MODEL,
        retrieval_score=round(best_score, 4),
    )
