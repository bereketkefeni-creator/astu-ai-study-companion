from app.generation.answer_generator import AnswerGenerator
from google.genai import errors

class StudyPlanner:

    def __init__(self, generator: AnswerGenerator):
        self.generator = generator

    def generate_plan(
        self,
        topic: str,
        available_hours: float,
        retrieved_chunks: list[dict]
    ):

        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        if available_hours <= 0:
            raise ValueError("Available hours must be positive.")

        if not retrieved_chunks:
            return "No relevant lecture materials found."

        # Prepare lecture context
        context = ""

        for chunk in retrieved_chunks:
            context += f"""
Source: {chunk['source']}
Page: {chunk['page_number']}
Content: {chunk['text']}
"""

        # Prepare the prompt
        prompt = f"""
You are an experienced university academic study planner.

Create a personalized study plan for a university student.

SUBJECT:
{topic}

AVAILABLE STUDY TIME:
{available_hours} hours

LECTURE MATERIALS:
{context}

INSTRUCTIONS:

1. Identify the important topics from the lecture materials.
2. Prioritize topics according to their relevance.
3. Divide the available time into realistic study sessions.
4. Include short breaks.
5. Include active recall and practice questions.
6. Include a final revision session.
7. Do not allocate more time than the student has available.
8. Do not invent topics that are not supported by the materials.
9. Reference lecture pages where appropriate.

Present the result as a clear timetable.

Also explain why you prioritized the topics in that order.
"""

        # Generate the study plan
        try:
            response = self.generator.client.models.generate_content(
                model=self.generator.model,
                contents=prompt
    )

        except errors.APIError as error:
            raise RuntimeError(
                f"Study plan generation failed. Gemini API error: {error}"
            ) from error

        if not response.text:
            raise RuntimeError("Gemini returned an empty study plan.")

        return response.text.strip()