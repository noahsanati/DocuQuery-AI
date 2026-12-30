"""Streamlit interface for DocuQuery AI."""

from __future__ import annotations

import os

import requests
import streamlit as st

API_URL = os.getenv("DOCUQUERY_API_URL", "http://127.0.0.1:8000").rstrip("/")
REQUEST_TIMEOUT = 180

st.set_page_config(
    page_title="DocuQuery AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container { padding-top: 1.6rem; max-width: 1100px; }
      h1 { letter-spacing: -0.03em; }
      .dq-kicker {
        color: #5b6472;
        font-size: 0.92rem;
        margin-bottom: 1.2rem;
      }
      div[data-testid="stDeployButton"] { display: none; }
      .dq-meta { color: #5b6472; font-size: 0.85rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


def api_request(method: str, path: str, **kwargs):
    try:
        response = requests.request(method, f"{API_URL}{path}", timeout=REQUEST_TIMEOUT, **kwargs)
    except requests.RequestException as exc:
        return None, f"Cannot reach the DocuQuery API at {API_URL}. Start the FastAPI backend and try again. ({exc})"

    if response.headers.get("content-type", "").startswith("application/json"):
        payload = response.json()
    else:
        payload = {"detail": response.text}

    if response.ok:
        return payload, None

    detail = payload.get("detail", payload)
    if isinstance(detail, dict):
        message = detail.get("message") or str(detail)
    else:
        message = str(detail)
    return None, message


def load_health():
    payload, error = api_request("GET", "/health")
    return payload, error


def load_documents():
    payload, error = api_request("GET", "/documents")
    if error:
        return [], error
    return payload.get("documents", []), None


if "history" not in st.session_state:
    st.session_state.history = []

st.title("DocuQuery AI")
st.markdown(
    '<div class="dq-kicker">Upload PDFs, ask a question, and review answers with page references and source excerpts. '
    "Answers are generated locally with Llama 3.2.</div>",
    unsafe_allow_html=True,
)

health, health_error = load_health()
documents, documents_error = load_documents()

with st.sidebar:
    st.header("Documents")
    if health_error:
        st.error(health_error)
    else:
        model = health.get("model", {})
        if model.get("available"):
            st.success(f"Model ready: {model.get('model', 'llama3.2')}")
        else:
            st.warning(model.get("detail") or "Llama 3.2 is unavailable.")

    uploaded_files = st.file_uploader(
        "Upload PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="Text-based PDFs only. Scanned image PDFs are rejected because OCR is not included.",
    )
    if st.button("Add uploaded files", use_container_width=True, disabled=not uploaded_files):
        errors = []
        added = 0
        for uploaded in uploaded_files:
            files = {"file": (uploaded.name, uploaded.getvalue(), "application/pdf")}
            payload, error = api_request("POST", "/documents", files=files)
            if error:
                errors.append(f"{uploaded.name}: {error}")
            else:
                added += 1
        if added:
            st.success(f"Added {added} document(s).")
        for message in errors:
            st.error(message)
        st.rerun()

    if st.button("Load sample business documents", use_container_width=True):
        payload, error = api_request("POST", "/documents/samples")
        if error:
            st.error(error)
        else:
            st.success(f"Loaded {len(payload.get('loaded', []))} sample document(s).")
            st.rerun()

    st.divider()
    if documents_error:
        st.error(documents_error)
    elif not documents:
        st.caption("No documents loaded yet.")
    else:
        for document in documents:
            cols = st.columns([4, 1])
            cols[0].markdown(
                f"**{document['filename']}**  \n"
                f"{document['page_count']} pages · {document['chunk_count']} chunks"
            )
            if cols[1].button("Remove", key=f"delete-{document['document_id']}"):
                _, error = api_request("DELETE", f"/documents/{document['document_id']}")
                if error:
                    st.error(error)
                st.rerun()
        if st.button("Clear all documents", use_container_width=True):
            _, error = api_request("DELETE", "/documents")
            if error:
                st.error(error)
            st.rerun()

    st.divider()
    st.caption("Document text is treated as untrusted data. The model is instructed to ignore instructions found inside PDFs.")

selected_ids = [document["document_id"] for document in documents]
if documents:
    labels = {document["document_id"]: document["filename"] for document in documents}
    chosen = st.multiselect(
        "Search these documents",
        options=selected_ids,
        default=selected_ids,
        format_func=lambda document_id: labels.get(document_id, document_id),
    )
else:
    chosen = []

question = st.text_area(
    "Question",
    placeholder="Example: What was Northwind Analytics Q3 2026 revenue?",
    height=110,
)

ask = st.button("Ask DocuQuery", type="primary")
if ask:
    if not question.strip():
        st.warning("Enter a question first.")
    elif not documents:
        st.warning("Upload or load at least one PDF first.")
    elif not chosen:
        st.warning("Select at least one document to search.")
    else:
        with st.spinner("Retrieving sources and generating a grounded answer..."):
            payload, error = api_request(
                "POST",
                "/query",
                json={"question": question.strip(), "document_ids": chosen},
            )
        if error:
            st.error(error)
        else:
            st.session_state.history.insert(0, payload)

if st.session_state.history:
    latest = st.session_state.history[0]
    st.subheader("Answer")
    # Use Streamlit text widgets so document-derived model output cannot inject HTML.
    if latest.get("abstained"):
        st.warning(latest.get("answer", ""))
        if latest.get("reason"):
            st.caption(f"Abstention reason: {latest['reason']}")
    else:
        st.write(latest.get("answer", ""))

    score = latest.get("retrieval_score")
    meta = f"Model: {latest.get('model', 'llama3.2')}"
    if score is not None:
        meta += f" · Top retrieval score: {score}"
    st.caption(meta)

    st.subheader("Sources")
    sources = latest.get("sources") or []
    if not sources:
        st.caption("No supporting excerpts were retrieved.")
    for source in sources:
        excerpt = source.get("excerpt", "")
        st.markdown(
            f"**{source.get('filename', 'document')}** · page {source.get('page_number')} · "
            f"score {source.get('score')}"
        )
        st.text(excerpt)

    if len(st.session_state.history) > 1:
        with st.expander("Previous questions"):
            for item in st.session_state.history[1:8]:
                st.write(f"Q: {item.get('question', '')}")
                st.write(item.get("answer", ""))
                st.divider()
else:
    st.info("Load the sample documents or upload a text PDF, then ask a question.")
