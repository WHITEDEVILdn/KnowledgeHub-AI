"""API routes. Swagger docs are at /docs."""
import hashlib
import logging
import time
from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from . import rag
from .core import Chunk, Document, User, check_password, current_user, get_db, hash_password, make_token

app = FastAPI(title="KnowledgeHub AI")
FRONTEND = Path(__file__).parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=FRONTEND), name="static")
hits: dict[str, list[float]] = {}

def limit(key: str, per_minute: int = 10):
    now = time.time()
    recent = [t for t in hits.get(key, []) if now - t < 60]
    if len(recent) >= per_minute:
        raise HTTPException(429, "Too many requests. Wait a minute")
    hits[key] = recent + [now]

class Login(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=200)
    password: str = Field(min_length=8, max_length=100)

class Query(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    document_id: int | None = None

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent.parent / "frontend" / "index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/register")
def register(body: Login, db: Session = Depends(get_db)):
    limit("register", 5)
    email = body.email.lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(409, "That email is already registered")
    user = User(email=email, password=hash_password(body.password))
    db.add(user)
    db.commit()
    return {"token": make_token(user.id)}

@app.post("/api/login")
def login(body: Login, db: Session = Depends(get_db)):
    email = body.email.lower()
    limit("login:" + email)
    user = db.scalar(select(User).where(User.email == email))
    if not user or not check_password(body.password, user.password):
        raise HTTPException(401, "Wrong email or password")
    return {"token": make_token(user.id)}

@app.get("/api/documents")
def documents(user: User = Depends(current_user), db: Session = Depends(get_db)):
    q = (select(Document.id, Document.name, Document.pages, func.count(Chunk.id))
         .join(Chunk).where(Document.user_id == user.id).group_by(Document.id))
    return [dict(zip(("id", "name", "pages", "chunks"), r)) for r in db.execute(q)]

@app.post("/api/documents")
def upload(file: UploadFile, user: User = Depends(current_user), db: Session = Depends(get_db)):
    limit(f"upload:{user.id}")
    data = file.file.read(10 * 1024 * 1024 + 1)
    if len(data) > 10 * 1024 * 1024:
        raise HTTPException(413, "The limit is 10 MB")
    if not data.startswith(b"%PDF"):
        raise HTTPException(400, "Only PDF files are supported")
    digest = hashlib.sha256(data).hexdigest()
    if db.scalar(select(Document).where(Document.user_id == user.id, Document.digest == digest)):
        raise HTTPException(409, "You already uploaded this file")
    try:
        pages = rag.extract_pages(data)
    except ValueError as e:
        raise HTTPException(400, str(e))
    parts = [(n, t) for n, page in enumerate(pages, 1) for t in rag.chunk_text(page)]
    vectors = rag.embed([t for _, t in parts])
    # The PDF itself is not saved, so the file name never touches the disk.
    doc = Document(user_id=user.id, name=Path(file.filename or "file.pdf").name,
                   digest=digest, pages=len(pages),
                   chunks=[Chunk(page=n, text=t, vector=v.tobytes())
                           for (n, t), v in zip(parts, vectors)])
    db.add(doc)
    db.commit()
    return {"id": doc.id}

@app.delete("/api/documents/{doc_id}")
def delete(doc_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    doc = db.get(Document, doc_id)
    if not doc or doc.user_id != user.id:
        raise HTTPException(404, "Document not found")
    db.delete(doc)
    db.commit()
    return {"deleted": True}

def retrieve(body: Query, user: User, db: Session) -> list[dict]:
    q = select(Chunk, Document.name).join(Document).where(Document.user_id == user.id)
    if body.document_id:
        q = q.where(Document.id == body.document_id)
    return rag.search(body.question, db.execute(q).all())

@app.post("/api/search")
def semantic_search(body: Query, user: User = Depends(current_user), db: Session = Depends(get_db)):
    start = time.perf_counter()
    results = retrieve(body, user, db)
    return {"results": results, "ms": round((time.perf_counter() - start) * 1000)}

@app.post("/api/ask")
def ask(body: Query, user: User = Depends(current_user), db: Session = Depends(get_db)):
    limit(f"ask:{user.id}")
    sources = retrieve(body, user, db)
    if not sources:
        return {"answer": "Upload a document first.", "sources": []}
    try:
        text = rag.answer(body.question, sources)
    except Exception:
        logging.exception("Gemini request failed")
        raise HTTPException(502, "Gemini is unavailable. Check your key, model name and quota")
    return {"answer": text, "sources": rag.cited(text, sources)}
