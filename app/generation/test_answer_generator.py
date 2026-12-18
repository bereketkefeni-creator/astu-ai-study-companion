from app.retrieval.retriever import Retriever
from app.generation.answer_generator import AnswerGenerator


def main():

    print("Initializing Retriever...")

    retriever = Retriever()

    print("Initializing Gemini...")

    generator = AnswerGenerator()

    question = "What is the difference between supervised learning and unsupervised learning?"
    print("\nRetrieving relevant lecture materials...")

    retrieved_chunks = retriever.retrieve(
        question,
        top_k=3
    )

    print("\nGenerating answer...\n")

    answer = generator.generate_answer(
        question,
        retrieved_chunks
    )

    print("=" * 60)
    print("ASTU AI STUDY COMPANION")
    print("=" * 60)

    print("\nQUESTION:")
    print(question)

    print("\nANSWER:")
    print(answer)

    print("\nRETRIEVED SOURCES:")

    for chunk in retrieved_chunks:
        print(
            f"- {chunk['source']}, "
            f"Page {chunk['page_number']}, "
            f"Similarity: {chunk['score']:.4f}"
        )


if __name__ == "__main__":
    main()