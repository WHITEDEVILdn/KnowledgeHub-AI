"""Database tables and session management."""
from sqlalchemy import ForeignKey, LargeBinary
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship
from .config import engine

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]

class Document(Base):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    name: Mapped[str]
    digest: Mapped[str]          # SHA-256, used to detect duplicates
    pages: Mapped[int]
    chunks: Mapped[list["Chunk"]] = relationship(cascade="all, delete-orphan")

class Chunk(Base):
    __tablename__ = "chunks"
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"), index=True)
    page: Mapped[int]
    text: Mapped[str]
    vector: Mapped[bytes] = mapped_column(LargeBinary)  # float32 embedding

Base.metadata.create_all(engine)

def get_db():
    with Session(engine) as db:
        yield db

