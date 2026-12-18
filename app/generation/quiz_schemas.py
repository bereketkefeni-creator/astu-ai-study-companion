from typing import Literal

from pydantic import BaseModel, Field, model_validator


class QuizOptions(BaseModel):
    A: str = Field(min_length=1)
    B: str = Field(min_length=1)
    C: str = Field(min_length=1)
    D: str = Field(min_length=1)


class QuizQuestion(BaseModel):
    question: str = Field(min_length=5)

    options: QuizOptions

    correct_answer: Literal["A", "B", "C", "D"]

    explanation: str = Field(min_length=5)

    source: str = Field(min_length=1)

    page_number: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_options(self):
        option_values = [
            self.options.A,
            self.options.B,
            self.options.C,
            self.options.D,
        ]

        if any(not option.strip() for option in option_values):
            raise ValueError("Options cannot be empty.")

        return self


class QuizResponse(BaseModel):
    topic: str = Field(min_length=1)

    questions: list[QuizQuestion] = Field(min_length=1)