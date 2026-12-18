from app.ingestion.embedder import (
    load_embedding_model,
    generate_embeddings
)

from app.ingestion.pdf_loader import extract_pdf_pages
from app.ingestion.chunker import chunk_pages
from app.retrieval.vector_store import VectorStore


class Retriever:
    """
    Retrieves relevant lecture material using semantic similarity.
    """

    def __init__(self):

        # Step 1: Load the embedding model.
        self.model = load_embedding_model()

        # Step 2: Extract text from the lecture PDF.
        pages = extract_pdf_pages(
            "data/uploads/lecturenotes.pdf"
        )

        # Step 3: Divide extracted pages into smaller chunks.
        self.chunks = chunk_pages(
            pages,
            chunk_size=500,
            chunk_overlap=75
        )

        # Step 4: Extract text from every chunk.
        texts = [
            chunk["text"]
            for chunk in self.chunks
        ]

        # Step 5: Convert all chunks into embeddings.
        embeddings = generate_embeddings(
            texts,
            self.model
        )

        # Step 6: Create the FAISS vector store.
        self.vector_store = VectorStore(
            dimension=embeddings.shape[1]
        )

        # Step 7: Store the embeddings in FAISS.
        self.vector_store.add_embeddings(embeddings)

    def retrieve(self, question: str, top_k: int = 3):
        """
        Retrieve the most` relevant lecture chunks for a question.
        """

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        # Step 1: Convert the student's question into an embedding.
        query_embedding = generate_embeddings(
            [question],
            self.model
        )

        # Step 2: Search FAISS for similar vectors.
        scores, indices = self.vector_store.search(
            query_embedding,
            top_k
        )

        # Step 3: Map FAISS indices back to their original chunks.
        results = []

        for score, index in zip(scores, indices):

            chunk = self.chunks[int(index)]

            results.append({
                "score": float(score),
                "chunk_id": chunk["chunk_id"],
                "source": chunk["source"],
                "page_number": chunk["page_number"],
                "text": chunk["text"]
            })

        return results