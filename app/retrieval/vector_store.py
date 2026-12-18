import faiss
import numpy as np


class VectorStore:
    """
    Stores and searches text embeddings using FAISS.
    """

    def __init__(self, dimension: int):
        self.dimension = dimension

        # Create a FAISS index using cosine similarity.
        self.index = faiss.IndexFlatIP(dimension)

    def add_embeddings(self, embeddings: np.ndarray):
        """
        Add normalized embeddings to the FAISS index.
        """

        embeddings = np.asarray(embeddings, dtype=np.float32)

        if embeddings.ndim != 2:
            raise ValueError("Embeddings must be a 2D array.")

        if embeddings.shape[1] != self.dimension:
            raise ValueError("Embedding dimension mismatch.")

        if not np.isfinite(embeddings).all():
            raise ValueError("Embeddings contain invalid values.")

        # Normalize vectors so inner product becomes cosine similarity.
        normalized_embeddings = embeddings.copy()

        faiss.normalize_L2(normalized_embeddings)

        self.index.add(normalized_embeddings)

    def search(self, query_embedding: np.ndarray, top_k: int = 3):
        """
        Find the most similar vectors to a query embedding.
        """

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        if self.index.ntotal == 0:
            raise ValueError("The vector index is empty.")

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        ).reshape(1, -1)

        if query_embedding.shape[1] != self.dimension:
            raise ValueError("Query embedding dimension mismatch.")

        if not np.isfinite(query_embedding).all():
            raise ValueError("Query embedding contains invalid values.")

        faiss.normalize_L2(query_embedding)

        k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(query_embedding, k)

        return scores[0], indices[0]