from app.retrieval.retriever import Retriever
from app.generation.study_planner import StudyPlanner


def main():

    print("Initializing Retriever...")
    retriever = Retriever()

    print("Initializing Study Planner...")
    planner = StudyPlanner()

    topic = "Machine Learning"
    available_hours = 5

    print("\nRetrieving lecture materials...")

    chunks = retriever.retrieve(
        topic,
        top_k=5
    )

    print("\nGenerating personalized study plan...\n")

    plan = planner.generate_plan(
        topic=topic,
        available_hours=available_hours,
        retrieved_chunks=chunks
    )

    print("=" * 60)
    print("ASTU AI STUDY COMPANION - STUDY PLAN")
    print("=" * 60)

    print(plan)


if __name__ == "__main__":
    main()