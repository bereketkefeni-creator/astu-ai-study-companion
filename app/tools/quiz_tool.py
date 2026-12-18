from app.generation.quiz_generator import QuizGenerator


class QuizTool:

    def __init__(self, quiz_generator: QuizGenerator):
        self.quiz_generator = quiz_generator

    def execute(
        self,
        topic: str,
        retrieved_chunks: list[dict],
        num_questions: int = 5
    ):

        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        return self.quiz_generator.generate_quiz(
            topic=topic,
            retrieved_chunks=retrieved_chunks,
            num_questions=num_questions
        )