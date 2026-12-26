"""Vector search."""
import numpy as np
from .embeddings import embed

TOP_K = 4

def search(question: str, rows: list) -> list[dict]:
    """rows = [(Chunk, document_name)]. The index is rebuilt from the database
    on each call, so deletes and restarts need no extra work."""
    if not rows:
        return []
    import faiss
    vectors = np.stack([np.frombuffer(c.vector, dtype="float32") for c, _ in rows])
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    scores, ids = index.search(embed([question]), min(TOP_K, len(rows)))
    return [{"n": n, "document": rows[i][1], "page": rows[i][0].page,
             "text": rows[i][0].text, "score": round(float(s), 3)}
            for n, (s, i) in enumerate(zip(scores[0], ids[0]), 1)]

