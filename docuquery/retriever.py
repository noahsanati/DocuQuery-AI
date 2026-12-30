"""TF-IDF retrieval with cosine similarity over page-aware chunks."""

from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from docuquery.config import MIN_SIMILARITY, TOP_K
from docuquery.models import RetrievedChunk, TextChunk


class TfidfRetriever:
    """In-memory retriever rebuilt whenever the document collection changes."""

    def __init__(self) -> None:
        self._chunks: list[TextChunk] = []
        self._vectorizer: TfidfVectorizer | None = None
        self._matrix = None

    @property
    def chunk_count(self) -> int:
        return len(self._chunks)

    def rebuild(self, chunks: list[TextChunk]) -> None:
        self._chunks = list(chunks)
        self._vectorizer = None
        self._matrix = None
        if not self._chunks:
            return

        self._vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            min_df=1,
            norm="l2",
        )
        self._matrix = self._vectorizer.fit_transform([chunk.text for chunk in self._chunks])

    def search(
        self,
        question: str,
        top_k: int = TOP_K,
        min_similarity: float = MIN_SIMILARITY,
        document_ids: list[str] | None = None,
    ) -> list[RetrievedChunk]:
        if not question.strip() or self._vectorizer is None or self._matrix is None:
            return []

        query_vector = self._vectorizer.transform([question])
        scores = cosine_similarity(query_vector, self._matrix).ravel()

        ranked: list[RetrievedChunk] = []
        allowed = set(document_ids) if document_ids else None
        for index, score in enumerate(scores):
            chunk = self._chunks[index]
            if allowed is not None and chunk.document_id not in allowed:
                continue
            if float(score) <= 0:
                continue
            ranked.append(RetrievedChunk(chunk=chunk, score=float(score)))

        ranked.sort(key=lambda item: item.score, reverse=True)
        selected = ranked[: max(1, top_k)]
        if not selected:
            return []
        if selected[0].score < min_similarity:
            return []
        return selected
