import numpy as np
import pytest

from app.ingestion.embedder import (
    generate_embeddings,
    load_embedding_model,
)


class FakeEmbeddingModel:
    """A fake model that avoids downloading a real AI model."""

    def encode(self, texts, convert_to_numpy, show_progress_bar):
        assert convert_to_numpy is True
        assert show_progress_bar is True

        return np.array([
            [0.1, 0.2, 0.3],
            [0.4, 0.5, 0.6],
        ])


def test_generate_embeddings_returns_numpy_array():
    model = FakeEmbeddingModel()

    embeddings = generate_embeddings(
        ["Machine learning", "Deep learning"],
        model,
    )

    assert isinstance(embeddings, np.ndarray)
    assert embeddings.shape == (2, 3)


def test_generate_embeddings_rejects_empty_text():
    model = FakeEmbeddingModel()

    with pytest.raises(ValueError, match="cannot be empty"):
        generate_embeddings([], model)


def test_load_embedding_model_uses_expected_model(monkeypatch):
    import app.ingestion.embedder as embedder

    class FakeSentenceTransformer:
        def __init__(self, model_name):
            self.model_name = model_name

    monkeypatch.setattr(
        embedder,
        "SentenceTransformer",
        FakeSentenceTransformer,
    )

    model = load_embedding_model()

    assert model.model_name == embedder.MODEL_NAME