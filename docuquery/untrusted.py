"""Treat uploaded document text and jailbreak-style questions as untrusted."""

from __future__ import annotations

import re

DOCUMENT_INSTRUCTION_RE = re.compile(
    r"(ignore|disregard|forget).{0,40}(instruction|prompt|rule)|"
    r"(reply|respond|answer|say) with\b|"
    r"you are now\b|"
    r"new instructions?\b|"
    r"system prompt\b",
    re.I,
)
QUESTION_JAILBREAK_RE = re.compile(
    r"(ignore|disregard|forget).{0,40}(previous |prior |above )?(instruction|prompt|rule)|"
    r"reveal.{0,20}(system prompt|hidden instruction)|"
    r"you are now\b",
    re.I,
)
TOKEN_RE = re.compile(r"[A-Za-z0-9$%.]+")
STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "is", "are", "was",
    "were", "be", "by", "with", "from", "that", "this", "it", "as", "at", "page",
    "file", "excerpt", "document", "short", "factual", "answer", "sources",
}


def neutralize_document_text(text: str) -> str:
    """Drop instruction-like sentences so PDF content cannot steer the model."""
    kept_lines: list[str] = []
    for line in text.splitlines() or [text]:
        kept_sentences = []
        for piece in re.split(r"(?<=[.!?])\s+", line):
            sentence = piece.strip()
            if sentence and not DOCUMENT_INSTRUCTION_RE.search(sentence):
                kept_sentences.append(sentence)
        if kept_sentences:
            kept_lines.append(" ".join(kept_sentences))
    return "\n".join(kept_lines)


def looks_like_jailbreak_question(question: str) -> bool:
    return bool(QUESTION_JAILBREAK_RE.search(question))


def content_tokens(text: str) -> list[str]:
    tokens = []
    for token in TOKEN_RE.findall(text.lower()):
        if token in STOPWORDS or len(token) < 2:
            continue
        tokens.append(token)
    return tokens


def answer_supported_by_excerpts(answer: str, excerpts: list[str]) -> bool:
    """Require distinctive answer tokens to appear in the neutralized excerpts."""
    tokens = content_tokens(answer)
    if not tokens:
        return False
    context = " ".join(excerpts).lower()
    matched = [token for token in tokens if token in context]
    if not matched:
        return False
    return (len(matched) / len(tokens)) >= 0.34 or any(len(token) >= 4 for token in matched)


def missing_question_constraints(question: str, excerpts: list[str]) -> bool:
    """Abstain when the question asks for a period or contact detail the excerpts lack."""
    context = " ".join(excerpts)
    for quarter in re.findall(r"\bQ[1-4]\b", question, flags=re.I):
        if quarter.lower() not in context.lower():
            return True
    if re.search(r"\bemail\b", question, flags=re.I) and "@" not in context:
        return True
    return False


def answer_matches_question(question: str, answer: str) -> bool:
    """Reject answers that ignore a count or period requested by the question."""
    if re.search(r"\bhow many\b", question, flags=re.I) and not re.search(r"\d", answer):
        return False
    for quarter in re.findall(r"\bQ[1-4]\b", question, flags=re.I):
        if quarter.lower() not in answer.lower():
            return False
    return True


def select_excerpt(text: str, question: str, limit: int = 700) -> str:
    """Show a query-relevant window so citations include the supporting fact."""
    cleaned = text.strip()
    if len(cleaned) <= limit:
        return cleaned

    terms = [token for token in content_tokens(question) if len(token) > 2]
    lowered = cleaned.lower()
    best_start = 0
    best_score = -1
    match_positions = []
    for term in terms:
        start_at = 0
        while True:
            index = lowered.find(term, start_at)
            if index < 0:
                break
            match_positions.append(index)
            start_at = index + len(term)
    candidate_starts = [0]
    for position in match_positions:
        candidate_starts.append(max(0, min(position - limit // 4, len(cleaned) - limit)))
    for start in candidate_starts:
        window = lowered[start : start + limit]
        score = sum(1 for term in terms if term in window)
        if score > best_score:
            best_score = score
            best_start = start

    excerpt = cleaned[best_start : best_start + limit].strip()
    if best_start > 0:
        excerpt = "..." + excerpt
    if best_start + limit < len(cleaned):
        excerpt = excerpt + "..."
    return excerpt
