
"""PDF text extraction and cleaning."""

import re
import pymupdf


def clean_text(text: str) -> str:
    """Remove line-break hyphenation and extra whitespace."""
    text = re.sub(r"(?<=[A-Za-z])-\r?\n\s*(?=[A-Za-z])", "", text)
    return " ".join(text.split())


def extract_pages(data: bytes) -> list[str]:
    """Extract cleaned text from each PDF page."""
    try:
        with pymupdf.open(stream=data, filetype="pdf") as pdf:
            if pdf.needs_pass:
                raise ValueError("This PDF is password protected")

            if pdf.page_count > 300:
                raise ValueError("The limit is 300 pages")

            pages = [clean_text(page.get_text()) for page in pdf]

    except ValueError:
        raise
    except Exception:
        raise ValueError("This file is damaged or is not a PDF")

    if not any(pages):
        raise ValueError(
            "No text found. Scanned PDFs need OCR, which is not supported"
        )

    return pages
