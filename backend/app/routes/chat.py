from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.llm_services import answer_question


router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    try:
        result = answer_question(request.question)

        return {
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question."
        )