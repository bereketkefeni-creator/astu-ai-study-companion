import pytest

from app.ingestion.chunker import chunk_pages


def test_chunk_pages_returns_multiple_chunks():
    pages = [
        {
            "text": "A" * 1000,
            "source": "test.pdf",
            "page_number": 1,
        }
    ]

    chunks = chunk_pages(
        pages,
        chunk_size=500,
        chunk_overlap=75,
    )

    assert len(chunks) == 3


def test_chunk_pages_preserves_metadata():
    pages = [
        {
            "text": "A" * 1000,
            "source": "lecture.pdf",
            "page_number": 3,
        }
    ]

    chunks = chunk_pages(pages)

    assert len(chunks) > 0

    for chunk in chunks:
        assert chunk["source"] == "lecture.pdf"
        assert chunk["page_number"] == 3
        assert "chunk_id" in chunk


def test_chunk_pages_respects_chunk_size():
    pages = [
        {
            "text": "A" * 2000,
            "source": "test.pdf",
            "page_number": 1,
        }
    ]

    chunks = chunk_pages(
        pages,
        chunk_size=500,
        chunk_overlap=75,
    )

    for chunk in chunks:
        assert len(chunk["text"]) <= 500


def test_chunk_pages_preserves_overlap():
    pages = [
        {
            "text": "A" * 1000,
            "source": "test.pdf",
            "page_number": 1,
        }
    ]

    chunks = chunk_pages(
        pages,
        chunk_size=500,
        chunk_overlap=75,
    )

    assert chunks[0]["text"][-75:] == chunks[1]["text"][:75]


def test_chunk_pages_skips_empty_pages():
    pages = [
        {
            "text": "   ",
            "source": "empty.pdf",
            "page_number": 1,
        }
    ]

    chunks = chunk_pages(pages)

    assert chunks == []


def test_chunk_pages_rejects_invalid_chunk_size():
    pages = [{"text": "Hello world", "source": "test.pdf", "page_number": 1}]

    with pytest.raises(ValueError):
        chunk_pages(pages, chunk_size=0)


def test_chunk_pages_rejects_invalid_overlap():
    pages = [{"text": "Hello world", "source": "test.pdf", "page_number": 1}]

    with pytest.raises(ValueError):
        chunk_pages(pages, chunk_size=100, chunk_overlap=100)