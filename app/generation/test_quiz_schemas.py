import pytest
from pydantic import ValidationError

from app.generation.quiz_schemas import QuizQuestion, QuizResponse


@pytest.fixture
def valid_question():
    return {
        "question": "What is supervised learning?",
        "options": {
            "A": "Learning with labeled data",
            "B": "Learning without labels",
            "C": "Clustering",
            "D": "Data visualization",
        },
        "correct_answer": "A",
        "explanation": "It uses labeled training examples.",
        "source": "lecturenotes.pdf",
        "page_number": 3,
    }


def test_valid_quiz_question(valid_question):
    question = QuizQuestion(**valid_question)

    assert question.correct_answer == "A"
    assert question.page_number == 3


def test_rejects_invalid_page_number(valid_question):
    valid_question["page_number"] = 0

    with pytest.raises(ValidationError):
        QuizQuestion(**valid_question)


def test_rejects_incomplete_options(valid_question):
    valid_question["options"] = {
        "A": "Learning with labels",
        "B": "Learning without labels",
    }

    with pytest.raises(ValidationError):
        QuizQuestion(**valid_question)


def test_rejects_invalid_correct_answer(valid_question):
    valid_question["correct_answer"] = "E"

    with pytest.raises(ValidationError):
        QuizQuestion(**valid_question)


def test_valid_quiz_response(valid_question):
    response = QuizResponse(
        topic="Supervised Learning",
        questions=[valid_question],
    )

    assert len(response.questions) == 1
    assert response.topic == "Supervised Learning"