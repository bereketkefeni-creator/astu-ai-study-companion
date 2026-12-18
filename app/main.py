from contextlib import asynccontextmanager
from fastapi import HTTPException

from app.api.schemas import (
    AskRequest,
    AskResponse,
    QuizRequest,
    QuizAPIResponse,
    StudyPlanRequest,
    StudyPlanResponse,
    PrepareRequest,
    PrepareResponse
)
from fastapi import FastAPI

from app.retrieval.retriever import Retriever

from app.generation.answer_generator import AnswerGenerator
from app.generation.quiz_generator import QuizGenerator
from app.generation.study_planner import StudyPlanner

from app.tools.retrieval_tool import RetrievalTool
from app.tools.quiz_tool import QuizTool
from app.tools.study_planner_tool import StudyPlannerTool

from app.agent.study_agent import StudyAgent


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Initializing ASTU AI Study Companion...")

    # Initialize core components
    retriever = Retriever()
    answer_generator = AnswerGenerator()

    # Initialize generators
    quiz_generator = QuizGenerator(answer_generator)
    study_planner = StudyPlanner(answer_generator)

    # Initialize tools
    retrieval_tool = RetrievalTool(retriever)
    quiz_tool = QuizTool(quiz_generator)
    study_planner_tool = StudyPlannerTool(study_planner)

    # Initialize StudyAgent
    app.state.agent = StudyAgent(
        retrieval_tool=retrieval_tool,
        quiz_tool=quiz_tool,
        study_planner_tool=study_planner_tool,
        answer_generator=answer_generator
    )

    print("ASTU AI Study Companion initialized successfully!")

    yield

    print("Shutting down ASTU AI Study Companion...")


app = FastAPI(
    title="ASTU AI Study Companion",
    description="An AI-powered study assistant for ASTU students.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ASTU AI Study Companion"
    }


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):

    try:
        result = app.state.agent.execute(
            intent="answer",
            topic=request.question
        )

        if "message" in result:
            raise HTTPException(
                status_code=404,
                detail=result["message"]
            )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/quiz", response_model=QuizAPIResponse)
def generate_quiz(request: QuizRequest):
    try:
        result = app.state.agent.execute(
            intent="quiz",
            topic=request.topic,
            num_questions=request.num_questions
        )

        if "message" in result:
            raise HTTPException(status_code=404, detail=result["message"])

        return {
            "quiz": result["quiz"],
            "sources": result["sources"]
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

@app.post("/plan", response_model=StudyPlanResponse)
def generate_study_plan(request: StudyPlanRequest):
    try:
        result = app.state.agent.execute(
            intent="plan",
            topic=request.topic,
            available_hours=request.available_hours
        )

        if "message" in result:
            raise HTTPException(status_code=404, detail=result["message"])

        return {
            "study_plan": result["study_plan"],
            "sources": result["sources"]
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/prepare", response_model=PrepareResponse)
def prepare_for_exam(request: PrepareRequest):
    try:
        result = app.state.agent.execute(
            intent="prepare",
            topic=request.topic,
            available_hours=request.available_hours,
            num_questions=request.num_questions
        )

        if "message" in result:
            raise HTTPException(status_code=404, detail=result["message"])

        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))