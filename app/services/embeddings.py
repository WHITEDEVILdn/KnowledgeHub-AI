"""Embeddings."""
from functools import lru_cache
import numpy as np

@lru_cache(maxsize=1)
def model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

def normalize(v: np.ndarray) -> np.ndarray:
    v = np.asarray(v, dtype="float32")
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)

def embed(texts: list[str]) -> np.ndarray:
    return normalize(model().encode(texts, batch_size=32))

def cosine_similarity(a, b) -> float:
    """For learning: dot product of unit vectors."""
    return float(np.dot(normalize(a), normalize(b)))

