from app.ingestion.embedder import (
    load_embedding_model,
    generate_embeddings
)

import numpy as np


def main():

    model = load_embedding_model()

    sentences = [
        "Machine learning models learn patterns from training data.",

        "Algorithms improve their performance by learning from examples.",

        "The university cafeteria serves lunch every day."
    ]

    embeddings = generate_embeddings(sentences, model)

    # Compare the first sentence with the other two.
    similarity_1 = np.dot(
        embeddings[0],
        embeddings[1]
    ) / (
        np.linalg.norm(embeddings[0]) *
        np.linalg.norm(embeddings[1])
    )

    similarity_2 = np.dot(
        embeddings[0],
        embeddings[2]
    ) / (
        np.linalg.norm(embeddings[0]) *
        np.linalg.norm(embeddings[2])
    )

    print("\nSEMANTIC SIMILARITY REPORT")
    print("-" * 40)

    print("Sentence 1 vs Sentence 2:", similarity_1)
    print("Sentence 1 vs Sentence 3:", similarity_2)


if __name__ == "__main__":
    main()