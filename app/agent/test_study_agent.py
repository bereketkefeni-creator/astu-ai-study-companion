from app.retrieval.retriever import Retriever

from app.generation.answer_generator import AnswerGenerator
from app.generation.quiz_generator import QuizGenerator
from app.generation.study_planner import StudyPlanner

from app.tools.retrieval_tool import RetrievalTool
from app.tools.quiz_tool import QuizTool
from app.tools.study_planner_tool import StudyPlannerTool

from app.agent.study_agent import StudyAgent


def main():

    print("Initializing Retriever...")
    retriever = Retriever()

    print("Initializing generators...")
    answer_generator = AnswerGenerator()
    quiz_generator = QuizGenerator(answer_generator)
    study_planner = StudyPlanner()

    print("Initializing tools...")

    retrieval_tool = RetrievalTool(retriever)
    quiz_tool = QuizTool(quiz_generator)
    study_planner_tool = StudyPlannerTool(study_planner)

    print("Initializing Study Agent...")

    agent = StudyAgent(
        retrieval_tool=retrieval_tool,
        quiz_tool=quiz_tool,
        study_planner_tool=study_planner_tool,
        answer_generator=answer_generator
    )

    # Test a combined request
    print("\nPreparing student for an exam...\n")

    result = agent.execute(
        intent="prepare",
        topic="Supervised learning and unsupervised learning",
        available_hours=5,
        num_questions=10
    )

    print("=" * 60)
    print("ASTU AI STUDY COMPANION")
    print("=" * 60)

    for section, content in result.items():

        print(f"\n{'=' * 20} {section.upper()} {'=' * 20}")

        if section == "sources":
            for source in content:
                print(
                    f"{source['source']} | "
                    f"Page {source['page_number']} | "
                    f"Score {source['score']:.4f}"
                )
        else:
            print(content)


if __name__ == "__main__":
    main()