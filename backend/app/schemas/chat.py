from enum import Enum

from pydantic import BaseModel, Field


class Intent(str, Enum):
    CLINICAL = "clinical"
    OPERATIONAL = "operational"
    UNKNOWN = "unknown"


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)

    session_id: str | None = None


class ChatResponse(BaseModel):
    message: str

    intent: Intent

    response: str

    status: str

    session_id: str | None = None