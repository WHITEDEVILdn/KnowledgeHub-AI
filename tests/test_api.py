
"""API integration tests for KnowledgeHub AI."""

import numpy as np
import pymupdf
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.main import app, hits, rag
from app.database import Base, User, Chunk, get_db


# =========================
# Isolated test environment
# =========================

@pytest.fixture
def client(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(engine)

    def override_db():
        with Session(engine) as db:
            yield db

    def mock_embed(texts):
        return np.array(
            [[1.0, 0.0, 0.0] for _ in texts],
            dtype=np.float32,
        )

    app.dependency_overrides[get_db] = override_db
    monkeypatch.setattr(rag, "embed", mock_embed)
    hits.clear()

    try:
        with TestClient(app) as test_client:
            test_client.test_engine = engine
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
        hits.clear()
        engine.dispose()


def register_user(client, email="test@example.com"):
    response = client.post(
        "/api/register",
        json={
            "email": email,
            "password": "TestPassword123",
        },
    )
    assert response.status_code == 200
    return {
        "Authorization": f"Bearer {response.json()['token']}"
    }


def make_pdf():
    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text(
            (72, 72),
            "KnowledgeHub AI uses semantic search.",
        )
        return pdf.tobytes()


def upload_pdf(client, headers):
    return client.post(
        "/api/documents",
        headers=headers,
        files={
            "file": (
                "test.pdf",
                make_pdf(),
                "application/pdf",
            )
        },
    )


# =========================
# Server health: 1 test
# =========================

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# =========================
# Registration: 4 tests
# =========================

def test_registration(client):
    headers = register_user(client)
    assert headers["Authorization"].startswith("Bearer ")


def test_duplicate_registration(client):
    register_user(client)
    response = client.post(
        "/api/register",
        json={
            "email": "test@example.com",
            "password": "TestPassword123",
        },
    )
    assert response.status_code == 409


def test_invalid_email(client):
    response = client.post(
        "/api/register",
        json={
            "email": "invalid-email",
            "password": "TestPassword123",
        },
    )
    assert response.status_code == 422


def test_short_password(client):
    response = client.post(
        "/api/register",
        json={
            "email": "test@example.com",
            "password": "123",
        },
    )
    assert response.status_code == 422


# =========================
# Authentication: 4 tests
# =========================

def test_valid_login(client):
    register_user(client)
    response = client.post(
        "/api/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123",
        },
    )
    assert response.status_code == 200
    assert "token" in response.json()


def test_wrong_password(client):
    register_user(client)
    response = client.post(
        "/api/login",
        json={
            "email": "test@example.com",
            "password": "WrongPassword123",
        },
    )
    assert response.status_code == 401


def test_unauthorized_access(client):
    response = client.get("/api/documents")
    assert response.status_code in (401, 403)


def test_password_is_hashed(client):
    register_user(client)

    with Session(client.test_engine) as db:
        user = db.scalar(select(User))
        assert user.password != "TestPassword123"
        assert ":" in user.password


# =========================
# PDF management: 7 tests
# =========================

def test_pdf_upload(client):
    headers = register_user(client)
    response = upload_pdf(client, headers)
    assert response.status_code == 200
    assert "id" in response.json()


def test_document_listing(client):
    headers = register_user(client)
    assert upload_pdf(client, headers).status_code == 200

    response = client.get(
        "/api/documents", headers=headers
    )

    assert response.status_code == 200
    documents = response.json()
    assert len(documents) == 1
    assert documents[0]["name"] == "test.pdf"
    assert documents[0]["pages"] == 1
    assert documents[0]["chunks"] > 0


def test_invalid_file_type(client):
    headers = register_user(client)
    response = client.post(
        "/api/documents",
        headers=headers,
        files={
            "file": (
                "test.txt",
                b"Not a PDF",
                "text/plain",
            )
        },
    )
    assert response.status_code == 400


def test_corrupted_pdf(client):
    headers = register_user(client)
    response = client.post(
        "/api/documents",
        headers=headers,
        files={
            "file": (
                "broken.pdf",
                b"%PDF corrupted data",
                "application/pdf",
            )
        },
    )
    assert response.status_code == 400


def test_duplicate_pdf(client):
    headers = register_user(client)
    data = make_pdf()

    for expected in (200, 409):
        response = client.post(
            "/api/documents",
            headers=headers,
            files={
                "file": (
                    "test.pdf",
                    data,
                    "application/pdf",
                )
            },
        )
        assert response.status_code == expected


def test_document_deletion(client):
    headers = register_user(client)
    uploaded = upload_pdf(client, headers)
    assert uploaded.status_code == 200
    doc_id = uploaded.json()["id"]

    response = client.delete(
        f"/api/documents/{doc_id}",
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json() == {"deleted": True}

    with Session(client.test_engine) as db:
        count = db.scalar(
            select(func.count()).select_from(Chunk)
        )
        assert count == 0


def test_missing_document(client):
    headers = register_user(client)
    response = client.delete(
        "/api/documents/99999",
        headers=headers,
    )
    assert response.status_code == 404


# =========================
# User isolation: 3 tests
# =========================

def test_document_isolation(client):
    owner = register_user(client, "owner@example.com")
    other = register_user(client, "other@example.com")

    assert upload_pdf(client, owner).status_code == 200

    response = client.get(
        "/api/documents", headers=other
    )
    assert response.status_code == 200
    assert response.json() == []


def test_cross_user_deletion(client):
    owner = register_user(client, "owner@example.com")
    other = register_user(client, "other@example.com")

    uploaded = upload_pdf(client, owner)
    assert uploaded.status_code == 200
    doc_id = uploaded.json()["id"]

    response = client.delete(
        f"/api/documents/{doc_id}",
        headers=other,
    )
    assert response.status_code == 404


def test_cross_user_search(client):
    owner = register_user(client, "owner@example.com")
    other = register_user(client, "other@example.com")

    assert upload_pdf(client, owner).status_code == 200

    response = client.post(
        "/api/search",
        headers=other,
        json={"question": "What is KnowledgeHub AI?"},
    )
    assert response.status_code == 200
    assert response.json()["results"] == []


# =========================
# Search and AI: 6 tests
# =========================

def test_empty_search(client):
    headers = register_user(client)

    response = client.post(
        "/api/search",
        headers=headers,
        json={"question": "What is semantic search?"},
    )
    assert response.status_code == 200
    assert response.json()["results"] == []


def test_empty_ask(client):
    headers = register_user(client)

    response = client.post(
        "/api/ask",
        headers=headers,
        json={"question": "What is semantic search?"},
    )
    assert response.status_code == 200
    assert response.json()["sources"] == []


def test_invalid_question(client):
    headers = register_user(client)

    response = client.post(
        "/api/ask",
        headers=headers,
        json={"question": "a"},
    )
    assert response.status_code == 422


def test_semantic_search_endpoint(client, monkeypatch):
    headers = register_user(client)
    assert upload_pdf(client, headers).status_code == 200

    def mock_search(question, rows):
        return [{"n": 1, "text": row[0].text}
                for row in rows]

    monkeypatch.setattr(rag, "search", mock_search)

    response = client.post(
        "/api/search",
        headers=headers,
        json={"question": "What is KnowledgeHub AI?"},
    )

    assert response.status_code == 200
    assert len(response.json()["results"]) > 0
    assert "ms" in response.json()


def test_ai_answer_endpoint(client, monkeypatch):
    headers = register_user(client)
    assert upload_pdf(client, headers).status_code == 200

    monkeypatch.setattr(
        rag, "search",
        lambda question, rows: [
            {"n": 1, "text": row[0].text}
            for row in rows
        ],
    )

    monkeypatch.setattr(
        rag, "answer",
        lambda question, sources:
            "KnowledgeHub AI uses semantic search [1].",
    )

    response = client.post(
        "/api/ask",
        headers=headers,
        json={"question": "What does KnowledgeHub AI use?"},
    )

    assert response.status_code == 200
    assert "[1]" in response.json()["answer"]
    assert len(response.json()["sources"]) == 1


def test_gemini_failure(client, monkeypatch):
    headers = register_user(client)
    assert upload_pdf(client, headers).status_code == 200

    monkeypatch.setattr(
        rag, "search",
        lambda question, rows: [
            {"n": 1, "text": row[0].text}
            for row in rows
        ],
    )

    def mock_failure(question, sources):
        raise RuntimeError("Simulated Gemini failure")

    monkeypatch.setattr(rag, "answer", mock_failure)

    response = client.post(
        "/api/ask",
        headers=headers,
        json={"question": "What is KnowledgeHub AI?"},
    )

    assert response.status_code == 502
