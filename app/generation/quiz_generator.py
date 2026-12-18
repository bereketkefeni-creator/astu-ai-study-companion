from google.genai import errors, types
from pydantic import ValidationError

from app.generation.answer_generator import AnswerGenerator
from app.generation.quiz_schemas import QuizResponse


class QuizGenerator:

    def __init__(self, generator: AnswerGenerator):
        self.generator = generator

    def generate_quiz(
        self,
        topic: str,
        retrieved_chunks: list[dict],
        num_questions: int = 5
    ) -> QuizResponse:

        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        if not retrieved_chunks:
            raise ValueError("No relevant lecture materials found.")

        if num_questions <= 0:
            raise ValueError("Number of questions must be positive.")

        context = ""

        for chunk in retrieved_chunks:
            context += f"""
Source: {chunk['source']}
Page: {chunk['page_number']}
Content: {chunk['text']}
"""

        prompt = f"""
You are an experienced university instructor.

Generate exactly {num_questions} multiple-choice questions about:
{topic}

Use ONLY the following lecture materials.

LECTURE MATERIALS:
{context}

REQUIREMENTS:

1. Generate exactly {num_questions} questions.
2. Each question must have exactly four options: A, B, C, D.
3. Provide the correct answer.
4. Provide a clear explanation.
5. Include the actual source document and page number
   corresponding to the supporting lecture material.
6. Do not invent facts or source references.
7. Every question must be answerable from the provided materials.
"""

        try:
            response = self.generator.client.models.generate_content(
                model=self.generator.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=QuizResponse
                )
            )

        except errors.APIError as error:
            raise RuntimeError(
                f"Quiz generation failed: {error}"
            ) from error

        if not response.text:
            raise RuntimeError("Gemini returned an empty quiz.")

        try:
            quiz = QuizResponse.model_validate_json(response.text)

        except ValidationError as error:
            raise RuntimeError(
                f"Gemini returned invalid quiz data: {error}"
            ) from error

        if len(quiz.questions) != num_questions:
            raise RuntimeError(
                f"Expected {num_questions} questions, "
                f"but received {len(quiz.questions)}."
            )

        return quiz