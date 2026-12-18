from app.retrieval.retriever import Retriever


class RetrievalTool:

    def __init__(self, retriever: Retriever):
        self.retriever = retriever

    def execute(self, query: str, top_k: int = 5):

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        results = self.retriever.retrieve(
            question=query,
            top_k=top_k
        )

        return results