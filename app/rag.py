"""Public RAG functions used by the API and tests."""
from .services.pdf_processor import extract_pages
from .services.chunker import chunk_text
from .services.embeddings import embed, cosine_similarity, normalize
from .services.vector_search import search
from .services.gemini_service import answer, cited
