from __future__ import annotations

import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image, ImageDraw

from docuquery.api import app
from docuquery.pdf_build import build_text_pdf
from docuquery.store import store


@pytest.fixture(autouse=True)
def reset_store():
    store.reset()
    yield
    store.reset()


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def sample_pdf_bytes() -> bytes:
    return build_text_pdf(
        [
            "Northwind Analytics Q3 2026 revenue was $18.4 million. "
            "The chief financial officer is Daniel Okonkwo.",
            "The board approved a cash dividend of $0.18 per share payable on November 14, 2026.",
        ],
        title="Sample Finance Note",
    )


@pytest.fixture
def empty_pdf_bytes() -> bytes:
    return build_text_pdf(["", ""], title="Empty Document")


@pytest.fixture
def scanned_pdf_bytes() -> bytes:
    image = Image.new("RGB", (850, 1100), "white")
    draw = ImageDraw.Draw(image)
    draw.text((60, 80), "Scanned warehouse notice. No selectable text.", fill="black")
    buffer = io.BytesIO()
    image.save(buffer, format="PDF")
    return buffer.getvalue()
