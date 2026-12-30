from __future__ import annotations

from io import BytesIO

from docuquery.errors import ModelUnavailableError


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert "model" in payload


def test_upload_and_list_document(client, sample_pdf_bytes):
    response = client.post(
        "/documents",
        files={"file": ("finance.pdf", sample_pdf_bytes, "application/pdf")},
    )
    assert response.status_code == 200
    document = response.json()["document"]
    assert document["filename"] == "finance.pdf"
    assert document["page_count"] == 2

    listed = client.get("/documents").json()["documents"]
    assert len(listed) == 1
    assert listed[0]["document_id"] == document["document_id"]


def test_upload_rejects_oversized_file(client):
    huge = b"%PDF" + b"x" * (10 * 1024 * 1024 + 20)
    response = client.post(
        "/documents",
        files={"file": ("huge.pdf", huge, "application/pdf")},
    )
    assert response.status_code == 413
    assert response.json()["detail"]["code"] == "oversized_upload"


def test_upload_rejects_invalid_file(client):
    response = client.post(
        "/documents",
        files={"file": ("notes.pdf", b"not-a-pdf", "application/pdf")},
    )
    assert response.status_code == 400
    assert response.json()["detail"]["code"] == "invalid_file"


def test_upload_rejects_empty_pdf(client, empty_pdf_bytes):
    response = client.post(
        "/documents",
        files={"file": ("empty.pdf", empty_pdf_bytes, "application/pdf")},
    )
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "empty_document"


def test_upload_rejects_scanned_pdf(client, scanned_pdf_bytes):
    response = client.post(
        "/documents",
        files={"file": ("scan.pdf", scanned_pdf_bytes, "application/pdf")},
    )
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "scanned_pdf"


def test_query_without_documents_fails(client):
    response = client.post("/query", json={"question": "What is the revenue?"})
    assert response.status_code == 400
    assert response.json()["detail"]["code"] == "no_documents"


def test_query_returns_grounded_answer(client, sample_pdf_bytes, monkeypatch):
    client.post("/documents", files={"file": ("finance.pdf", sample_pdf_bytes, "application/pdf")})

    def fake_generate(question, chunks, model="llama3.2"):
        return "Q3 2026 revenue was $18.4 million. Sources: page 1 of finance.pdf"

    monkeypatch.setattr("docuquery.generator.generate_answer", fake_generate)
    response = client.post("/query", json={"question": "What was Northwind Analytics Q3 2026 revenue?"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["abstained"] is False
    assert "18.4 million" in payload["answer"]
    assert payload["sources"][0]["page_number"] == 1
    assert "excerpt" in payload["sources"][0]


def test_query_reports_unavailable_model(client, sample_pdf_bytes, monkeypatch):
    client.post("/documents", files={"file": ("finance.pdf", sample_pdf_bytes, "application/pdf")})

    def fail_generate(question, chunks, model="llama3.2"):
        raise ModelUnavailableError()

    monkeypatch.setattr("docuquery.generator.generate_answer", fail_generate)
    response = client.post("/query", json={"question": "What was Northwind Analytics Q3 2026 revenue?"})
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "model_unavailable"


def test_delete_document(client, sample_pdf_bytes):
    uploaded = client.post(
        "/documents",
        files={"file": ("finance.pdf", BytesIO(sample_pdf_bytes), "application/pdf")},
    ).json()["document"]
    deleted = client.delete(f"/documents/{uploaded['document_id']}")
    assert deleted.status_code == 200
    assert client.get("/documents").json()["documents"] == []
