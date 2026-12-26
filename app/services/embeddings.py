
"""Memory-efficient semantic embeddings using ONNX Runtime."""

import os
import tempfile
from functools import lru_cache

import numpy as np

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
BATCH_SIZE = 8

CACHE_DIR = os.getenv(
    "FASTEMBED_CACHE_PATH",
    os.path.join(tempfile.gettempdir(), "knowledgehub-fastembed")
)


@lru_cache(maxsize=1)
def model():
    """Load and cache the CPU-based ONNX embedding model."""
    from fastembed import TextEmbedding

    return TextEmbedding(
        model_name=MODEL_NAME,
        cache_dir=CACHE_DIR,
        threads=2
    )


def normalize(v: np.ndarray) -> np.ndarray:
    """Normalize vectors for cosine similarity search."""
    v = np.asarray(v, dtype="float32")
    return v / np.maximum(
        np.linalg.norm(v, axis=-1, keepdims=True),
        1e-12
    )


def embed(texts: list[str]) -> np.ndarray:
    """Generate normalized 384-dimensional embeddings."""
    if not texts:
        return np.empty((0, 384), dtype=np.float32)

    vectors = np.asarray(
        list(model().embed(texts, batch_size=BATCH_SIZE)),
        dtype=np.float32
    )

    return normalize(vectors)


def cosine_similarity(a, b) -> float:
    """Calculate cosine similarity between two vectors."""
    return float(np.dot(normalize(a), normalize(b)))
