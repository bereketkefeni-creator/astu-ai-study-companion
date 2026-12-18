from pydantic import BaseModel, Field
from app.generation.quiz_schemas import QuizResponse


class AskRequest(BaseModel):
    question: str = Field(min_length=3)


class SourceReference(BaseModel):
    source: str
    page_number: int
    score: float


class AskResponse(BaseModel):
    answer: str
    sources: list[SourceReference]


class QuizRequest(BaseModel):
    topic: str = Field(min_length=3)
    num_questions: int = Field(default=5, ge=1, le=10)


class QuizAPIResponse(BaseModel):
    quiz: QuizResponse
    sources: list[SourceReference]
    
class StudyPlanRequest(BaseModel):
    topic: str = Field(min_length=3)
    available_hours: float = Field(gt=0, le=24)


class StudyPlanResponse(BaseModel):
    study_plan: str
    sources: list[SourceReference]
    
class PrepareRequest(BaseModel):
    topic: str = Field(min_length=3)
    available_hours: float = Field(gt=0, le=24)
    num_questions: int = Field(default=5, ge=1, le=10)


class PrepareResponse(BaseModel):
    study_plan: str
    quiz: QuizResponse
    sources: list[SourceReference]