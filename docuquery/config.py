"""Application settings. Values can be overridden with environment variables."""

from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_DIR = BASE_DIR / "data" / "samples"
BENCHMARK_DIR = BASE_DIR / "benchmark"

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_TIMEOUT_SECONDS = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "120"))

API_HOST = os.getenv("DOCUQUERY_API_HOST", "127.0.0.1")
API_PORT = int(os.getenv("DOCUQUERY_API_PORT", "8000"))
API_URL = os.getenv("DOCUQUERY_API_URL", f"http://{API_HOST}:{API_PORT}")

# Upload and document limits keep local demos responsive and reduce abuse risk.
MAX_UPLOAD_BYTES = int(os.getenv("DOCUQUERY_MAX_UPLOAD_BYTES", str(10 * 1024 * 1024)))
MAX_DOCUMENTS = int(os.getenv("DOCUQUERY_MAX_DOCUMENTS", "25"))
MAX_PAGES = int(os.getenv("DOCUQUERY_MAX_PAGES", "80"))
MAX_QUESTION_CHARS = int(os.getenv("DOCUQUERY_MAX_QUESTION_CHARS", "1000"))
MIN_EXTRACTED_CHARS = int(os.getenv("DOCUQUERY_MIN_EXTRACTED_CHARS", "40"))

# Retrieval settings for TF-IDF over page-aware chunks.
CHUNK_SIZE = int(os.getenv("DOCUQUERY_CHUNK_SIZE", "700"))
CHUNK_OVERLAP = int(os.getenv("DOCUQUERY_CHUNK_OVERLAP", "120"))
TOP_K = int(os.getenv("DOCUQUERY_TOP_K", "4"))
MIN_SIMILARITY = float(os.getenv("DOCUQUERY_MIN_SIMILARITY", "0.08"))
MAX_CONTEXT_CHARS = int(os.getenv("DOCUQUERY_MAX_CONTEXT_CHARS", "6000"))
