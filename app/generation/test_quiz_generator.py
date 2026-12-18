from app.retrieval.retriever import Retriever
from app.generation.answer_generator import AnswerGenerator
from app.generation.quiz_generator import QuizGenerator


def main():

    print("Initializing Retriever...")
    retriever = Retriever()

    print("Initializing Answer Generator...")
    answer_generator = AnswerGenerator()

    print("Initializing Quiz Generator...")
    quiz_generator = QuizGenerator(answer_generator)

    topic = "Supervised learning and unsupervised learning"

    print("\nRetrieving lecture materials...")
    chunks = retriever.retrieve(topic, top_k=5)

    if not chunks:
        print("No relevant lecture materials found.")
        return

    print("\nGenerating quiz...\n")

    quiz = quiz_generator.generate_quiz(
        topic=topic,
        retrieved_chunks=chunks,
        num_questions=5
    )

    print("=" * 60)
    print("ASTU AI STUDY COMPANION - QUIZ")
    print("=" * 60)

    print(quiz.model_dump_json(indent=2))


if __name__ == "__main__":
    main()