from enum import Enum

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    ROUTINE = "routine"
    CAUTION = "caution"
    URGENT = "urgent"
    UNKNOWN = "unknown"


class Evidence(BaseModel):
    document_id: str
    document_title: str
    section: str
    excerpt: str
    source_url: str | None = None


class ClinicalResponse(BaseModel):
    answer: str

    risk_level: RiskLevel = RiskLevel.UNKNOWN

    escalation_required: bool = False

    escalation_reason: str | None = None

    recommended_next_step: str

    evidence: list[Evidence] = Field(default_factory=list)

    confidence: float | None = Field(
        default=None,
        ge=0,
        le=1,
    )

    limitations: list[str] = Field(default_factory=list)

    status: str = "pending_implementation"