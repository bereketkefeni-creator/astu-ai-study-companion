import pytest
import pymupdf

from app.ingestion.pdf_loader import extract_pdf_pages


def create_test_pdf(path):
    """Create a small PDF for testing."""
    document = pymupdf.open()

    page1 = document.new_page()
    page1.insert_text((72, 72), "Machine learning is fascinating.")

    page2 = document.new_page()
    page2.insert_text((72, 72), "Artificial intelligence is powerful.")

    document.save(path)
    document.close()


def test_extract_pdf_pages_returns_page_content(tmp_path):
    pdf_path = tmp_path / "test.pdf"
    create_test_pdf(pdf_path)

    pages = extract_pdf_pages(pdf_path)

    assert len(pages) == 2
    assert "Machine learning" in pages[0]["text"]
    assert "Artificial intelligence" in pages[1]["text"]


def test_extract_pdf_pages_preserves_metadata(tmp_path):
    pdf_path = tmp_path / "lecture.pdf"
    create_test_pdf(pdf_path)

    pages = extract_pdf_pages(pdf_path)

    assert pages[0]["source"] == "lecture.pdf"
    assert pages[0]["page_number"] == 1
    assert pages[1]["page_number"] == 2


def test_extract_pdf_pages_rejects_missing_file(tmp_path):
    missing_path = tmp_path / "missing.pdf"

    with pytest.raises(FileNotFoundError):
        extract_pdf_pages(missing_path)


def test_extract_pdf_pages_rejects_non_pdf_file(tmp_path):
    text_file = tmp_path / "document.txt"
    text_file.write_text("This is not a PDF.")

    with pytest.raises(ValueError, match="must be a PDF"):
        extract_pdf_pages(text_file)