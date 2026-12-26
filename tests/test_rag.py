
"""Unit tests for the KnowledgeHub AI RAG pipeline."""

import pytest
import pymupdf

from app.rag import cosine_similarity
from app.services.chunker import chunk_text
from app.services.gemini_service import cited
from app.services.pdf_processor import clean_text, extract_pages


# =========================
# Text chunking: 6 tests
# =========================

def test_chunks_overlap():
    parts = chunk_text("abcdefghij", size=6, overlap=2)
    assert parts == ["abcdef", "efghij"]


def test_empty_text():
    assert chunk_text("") == []


def test_whitespace_only():
    assert chunk_text("   \n  ") == []


def test_short_text():
    assert chunk_text("KnowledgeHub AI") == ["KnowledgeHub AI"]


def test_chunk_size_limit():
    text = "KnowledgeHub AI uses semantic search. " * 100
    chunks = chunk_text(text)
    assert len(chunks) > 1
    assert all(0 < len(c) <= 800 for c in chunks)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("Example text", size=10, overlap=10)


# =========================
# Cosine similarity: 3 tests
# =========================

def test_cosine_parallel():
    assert cosine_similarity([1, 0], [2, 0]) == pytest.approx(1)


def test_cosine_orthogonal():
    assert cosine_similarity([1, 0], [0, 1]) == pytest.approx(0)


def test_cosine_opposite():
    assert cosine_similarity([1, 0], [-1, 0]) == pytest.approx(-1)


# =========================
# Citation handling: 5 tests
# =========================

def test_single_citation():
    sources = [{"n": 1}, {"n": 2}]
    assert cited("Answer [1]", sources) == [{"n": 1}]


def test_multiple_citations():
    sources = [{"n": 1}, {"n": 2}, {"n": 3}]
    assert cited("Answer [1] [3]", sources) == [
        {"n": 1}, {"n": 3}
    ]


def test_grouped_citations():
    sources = [{"n": 1}, {"n": 2}, {"n": 3}]
    assert cited("Answer [1, 3]", sources) == [
        {"n": 1}, {"n": 3}
    ]


def test_invented_citations_are_dropped():
    sources = [{"n": 1}, {"n": 2}]
    assert cited("Answer [1] [9]", sources) == [{"n": 1}]


def test_no_citations():
    assert cited("No relevant information.", [{"n": 1}]) == []


# =========================
# PDF processing: 6 tests
# =========================

def test_remove_line_break_hyphenation():
    assert clean_text("recog-\nnition") == "recognition"


def test_preserve_inline_hyphens():
    assert clean_text("text-to-speech") == "text-to-speech"


def test_normalize_whitespace():
    assert clean_text("Hello   \n  World") == "Hello World"


def test_valid_pdf():
    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "KnowledgeHub AI")
        data = pdf.tobytes()

    assert extract_pages(data) == ["KnowledgeHub AI"]


def test_invalid_pdf():
    with pytest.raises(ValueError):
        extract_pages(b"This is not a PDF")


def test_empty_pdf_page():
    with pymupdf.open() as pdf:
        pdf.new_page()
        data = pdf.tobytes()

    with pytest.raises(ValueError, match="No text found"):
        extract_pages(data)
