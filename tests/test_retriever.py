from __future__ import annotations

from docuquery.chunking import chunk_pages
from docuquery.models import PageText
from docuquery.retriever import TfidfRetriever


def _chunks():
    pages = [
        PageText(1, "Northwind Analytics Q3 2026 revenue was $18.4 million."),
        PageText(2, "Helios Logistics requires forklift certification renewal every 24 months."),
        PageText(3, "The AR-7 inspection drone has a flight time of 42 minutes."),
    ]
    chunks = []
    for page in pages:
        chunks.extend(chunk_pages([page], document_id="doc1", filename="mixed.pdf"))
    return chunks


def test_chunking_keeps_page_metadata():
    chunks = chunk_pages(
        [PageText(4, "Cedar and Pine is closed on Thanksgiving Day and Christmas Day.")],
        document_id="abc",
        filename="manual.pdf",
    )
    assert chunks
    assert chunks[0].page_number == 4
    assert chunks[0].filename == "manual.pdf"


def test_retriever_ranks_relevant_chunk_first():
    retriever = TfidfRetriever()
    retriever.rebuild(_chunks())
    results = retriever.search("What was Northwind Q3 2026 revenue?", min_similarity=0.05)
    assert results
    assert "18.4 million" in results[0].chunk.text
    assert results[0].chunk.page_number == 1


def test_retriever_abstains_on_unrelated_question():
    retriever = TfidfRetriever()
    retriever.rebuild(_chunks())
    results = retriever.search("Who won the 1998 World Cup final?", min_similarity=0.12)
    assert results == []


def test_retriever_can_filter_by_document_id():
    retriever = TfidfRetriever()
    first = chunk_pages(
        [PageText(1, "Meridian Clinic missed appointment fee is $35.")],
        document_id="clinic",
        filename="clinic.pdf",
    )
    second = chunk_pages(
        [PageText(1, "Atlas Robotics AR-7 list price is $4,850.")],
        document_id="drone",
        filename="drone.pdf",
    )
    retriever.rebuild(first + second)
    results = retriever.search("What is the list price?", document_ids=["clinic"], min_similarity=0.01)
    assert all(item.chunk.document_id == "clinic" for item in results)
