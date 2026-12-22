from pydantic import BaseModel, Field


class FacilityRisk(BaseModel):
    facility_id: str
    facility_name: str

    item_name: str

    current_stock: int = Field(ge=0)

    average_daily_usage: float = Field(ge=0)

    days_of_stock_remaining: float | None = None

    risk_level: str


class OperationalResponse(BaseModel):
    answer: str

    district: str | None = None

    facilities: list[FacilityRisk] = Field(
        default_factory=list
    )

    total_facilities_analysed: int = 0

    recommended_action: str

    status: str = "pending_implementation"