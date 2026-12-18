import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Locate the project root and load environment variables.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE)


class AnswerGenerator:
    """
    Generates answers grounded in retrieved lecture materials.
    """

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        self.client = genai.Client(api_key=api_key)

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.8-flash"
        )

    def generate_answer(
        self,
        question: str,
        retrieved_chunks: list[dict]
    ):

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        if not retrieved_chunks:
            return (
                "I couldn't find relevant information "
                "in your lecture materials."
            )

        context = ""

        for i, chunk in enumerate(retrieved_chunks, start=1):

            context += f"""
SOURCE {i}
Document: {chunk['source']}
Page: {chunk['page_number']}
Content:
{chunk['text']}
"""

        prompt = f"""
You are an AI university study assistant.

Answer the student's question using ONLY the
provided lecture materials.

Rules:
1. Do not invent information.
2. Explain concepts clearly.
3. If the materials don't contain the answer, say so.
4. Cite the document and page number.
5. Use simple examples when appropriate.

LECTURE MATERIALS:
{context}

STUDENT QUESTION:
{question}

YOUR ANSWER:
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()