from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_embedding_model() -> SentenceTransformer:
    """
    Load the pretrained sentence embedding model.
    """
    model = SentenceTransformer(MODEL_NAME)
    return model


def generate_embeddings(
    texts: list[str],
    model: SentenceTransformer
):
    """
    Convert a list of text passages into numerical embeddings.

    Args:
        texts: List of text passages.
        model: Loaded SentenceTransformer model.

    Returns:
        NumPy array containing the embeddings.
    """

    if not texts:
        raise ValueError("The text list cannot be empty.")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings