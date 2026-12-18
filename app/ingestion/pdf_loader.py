from pathlib import Path

import pymupdf


def extract_pdf_pages(pdf_path: str | Path) -> list[dict]:
    """Extract text from a PDF, preserving page numbers."""

    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("The provided file must be a PDF.")

    extracted_pages = []

    with pymupdf.open(path) as document:

        if document.is_encrypted:
            raise ValueError("This PDF is password-protected.")

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()

            extracted_pages.append({
                "source": path.name,
                "page_number": page_number,
                "text": text
            })

    return extracted_pages