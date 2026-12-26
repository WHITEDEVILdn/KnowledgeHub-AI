
"""Text chunking with overlapping word boundaries."""

SIZE = 800
OVERLAP = 150


def chunk_text(
    text: str, size: int = SIZE, overlap: int = OVERLAP
) -> list[str]:
    """Split text into overlapping chunks using word boundaries."""
    if not 0 <= overlap < size:
        raise ValueError("Invalid chunk size or overlap")

    text = text.strip()
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + size, len(text))

        if end < len(text):
            boundary = text.rfind(" ", start, end + 1)
            if boundary > start + overlap:
                end = boundary

        chunks.append(text[start:end].strip())

        if end == len(text):
            break

        next_start = end - overlap

        # Prefer a word boundary within the overlap.
        boundary = text.find(" ", next_start, end)

        if boundary != -1 and boundary + 1 < end:
            next_start = boundary + 1

        # Preserve character overlap when no boundary exists.
        start = next_start

    return chunks
