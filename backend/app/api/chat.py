from fastapi import APIRouter

from app.agents.orchestrator import process_message
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/api/v1", tags=["Chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    return await process_message(request)