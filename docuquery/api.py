"""FastAPI REST backend for document upload and grounded question answering."""

from __future__ import annotations

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from docuquery.config import MAX_QUESTION_CHARS, MAX_UPLOAD_BYTES, OLLAMA_MODEL, SAMPLE_DIR
from docuquery.errors import DocuQueryError, OversizedUploadError
from docuquery.generator import check_model_available
from docuquery.pipeline import answer_question
from docuquery.store import store

app = FastAPI(
    title="DocuQuery AI",
    description="Ask questions about uploaded PDF documents and receive cited answers.",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=MAX_QUESTION_CHARS)
    document_ids: list[str] | None = None


def _http_error(exc: DocuQueryError) -> HTTPException:
    return HTTPException(status_code=exc.status_code, detail={"code": exc.code, "message": exc.message})


@app.get("/health")
def health() -> dict:
    model_status = {"available": False, "model": OLLAMA_MODEL, "detail": None}
    try:
        info = check_model_available()
        model_status = {"available": True, "model": info["model"], "detail": info}
    except DocuQueryError as exc:
        model_status["detail"] = exc.message
    return {
        "status": "ok",
        "documents": len(store.list_documents()),
        "model": model_status,
        "max_upload_bytes": MAX_UPLOAD_BYTES,
    }


@app.get("/documents")
def list_documents() -> dict:
    return {"documents": store.list_documents()}


@app.post("/documents")
async def upload_document(file: UploadFile = File(...)) -> dict:
    filename = file.filename or "document.pdf"
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    try:
        if len(data) > MAX_UPLOAD_BYTES:
            raise OversizedUploadError(
                f"The uploaded file exceeds the {MAX_UPLOAD_BYTES / (1024 * 1024):.0f} MB size limit."
            )
        record = store.add_pdf(data, filename)
    except DocuQueryError as exc:
        raise _http_error(exc) from exc
    return {"document": record.to_summary()}


@app.post("/documents/samples")
def load_sample_documents() -> dict:
    if not SAMPLE_DIR.exists():
        raise HTTPException(
            status_code=404,
            detail={"code": "samples_missing", "message": "Sample documents have not been generated yet."},
        )

    loaded = []
    existing = {item["filename"] for item in store.list_documents()}
    for path in sorted(SAMPLE_DIR.glob("*.pdf")):
        if path.name in existing:
            continue
        try:
            record = store.add_pdf(path.read_bytes(), path.name)
        except DocuQueryError as exc:
            raise _http_error(exc) from exc
        loaded.append(record.to_summary())
    return {"loaded": loaded, "documents": store.list_documents()}


@app.delete("/documents/{document_id}")
def delete_document(document_id: str) -> dict:
    try:
        store.delete(document_id)
    except DocuQueryError as exc:
        raise _http_error(exc) from exc
    return {"deleted": document_id, "documents": store.list_documents()}


@app.delete("/documents")
def clear_documents() -> dict:
    store.reset()
    return {"documents": []}


@app.post("/query")
def query_documents(payload: QueryRequest) -> dict:
    try:
        result = answer_question(payload.question, document_ids=payload.document_ids)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail={"code": "invalid_question", "message": str(exc)}) from exc
    except DocuQueryError as exc:
        raise _http_error(exc) from exc
    return result.to_dict()


@app.get("/")
def root() -> dict:
    return {
        "name": "DocuQuery AI",
        "docs": "/docs",
        "health": "/health",
    }
