import numpy as np
import pytest

import app.retrieval.retriever as retriever_module
from app.retrieval.retriever import Retriever


class FakeVectorStore:
    def __init__(self, dimension):
        self.dimension = dimension

    def add_embeddings(self, embeddings):
        pass

    def search(self, query_embedding, top_k):
        return np.array([0.95, 0.80]), np.array([0, 1])


def fake_embeddings(texts, model):
    return np.ones((len(texts), 3), dtype=np.float32)


def create_retriever(monkeypatch):
    monkeypatch.setattr(
        retriever_module,
        "load_embedding_model",
        lambda: object(),
    )

    monkeypatch.setattr(
        retriever_module,
        "extract_pdf_pages",
        lambda path: [{"text": "Machine learning", "source": "test.pdf",
                       "page_number": 1}],
    )

    monkeypatch.setattr(
        retriever_module,
        "chunk_pages",
        lambda pages, **kwargs: [
            {"chunk_id": "chunk_1", "source": "test.pdf",
             "page_number": 1, "text": "Machine learning"},
            {"chunk_id": "chunk_2", "source": "test.pdf",
             "page_number": 2, "text": "Deep learning"},
        ],
    )

    monkeypatch.setattr(
        retriever_module,
        "generate_embeddings",
        fake_embeddings,
    )

    monkeypatch.setattr(
        retriever_module,
        "VectorStore",
        FakeVectorStore,
    )

    return Retriever()


def test_retriever_returns_relevant_chunks(monkeypatch):
    retriever = create_retriever(monkeypatch)

    results = retriever.retrieve("What is machine learning?", top_k=2)

    assert len(results) == 2
    assert results[0]["chunk_id"] == "chunk_1"
    assert results[0]["score"] == 0.95
    assert results[0]["source"] == "test.pdf"
    assert results[0]["page_number"] == 1


def test_retriever_rejects_empty_question(monkeypatch):
    retriever = create_retriever(monkeypatch)

    with pytest.raises(ValueError, match="cannot be empty"):
        retriever.retrieve("   ")