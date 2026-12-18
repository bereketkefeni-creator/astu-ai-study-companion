from app.generation.answer_generator import AnswerGenerator
from app.tools.retrieval_tool import RetrievalTool
from app.tools.quiz_tool import QuizTool
from app.tools.study_planner_tool import StudyPlannerTool


class StudyAgent:

    def __init__(
        self,
        retrieval_tool: RetrievalTool,
        quiz_tool: QuizTool,
        study_planner_tool: StudyPlannerTool,
        answer_generator: AnswerGenerator
    ):
        self.retrieval_tool = retrieval_tool
        self.quiz_tool = quiz_tool
        self.study_planner_tool = study_planner_tool
        self.answer_generator = answer_generator

    def execute(
        self,
        intent: str,
        topic: str,
        available_hours: float | None = None,
        num_questions: int = 5
    ):

        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        valid_intents = {"answer", "quiz", "plan", "prepare"}

        if intent not in valid_intents:
            raise ValueError(f"Unsupported intent: {intent}")

        if intent in {"plan", "prepare"}:
            if available_hours is None or available_hours <= 0:
                raise ValueError("Valid available hours are required.")

        # Step 1: Retrieve relevant lecture materials
        chunks = self.retrieval_tool.execute(
            query=topic,
            top_k=5
        )

        if not chunks:
            return {"message": "No relevant lecture materials found."}

        results = {}

        # Step 2: Execute the requested operation
        if intent == "answer":

            results["answer"] = self.answer_generator.generate_answer(
                question=topic,
                retrieved_chunks=chunks
            )

        elif intent == "quiz":

            results["quiz"] = self.quiz_tool.execute(
                topic=topic,
                retrieved_chunks=chunks,
                num_questions=num_questions
            )

        elif intent == "plan":

            results["study_plan"] = self.study_planner_tool.execute(
                topic=topic,
                available_hours=available_hours,
                retrieved_chunks=chunks
            )

        elif intent == "prepare":

            results["study_plan"] = self.study_planner_tool.execute(
                topic=topic,
                available_hours=available_hours,
                retrieved_chunks=chunks
            )

            results["quiz"] = self.quiz_tool.execute(
                topic=topic,
                retrieved_chunks=chunks,
                num_questions=num_questions
            )

        results["sources"] = [
            {
                "source": chunk["source"],
                "page_number": chunk["page_number"],
                "score": chunk["score"]
            }
            for chunk in chunks
        ]

        return results
