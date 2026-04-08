from enum import Enum
from typing import List

from pydantic import BaseModel, Field, field_validator


class PriorityEnum(str, Enum):
    cheapest = "cheapest"
    fastest = "fastest"
    balanced = "balanced"


class PlanRequest(BaseModel):
    start_city: str = Field(..., min_length=2, max_length=100)
    destinations: List[str] = Field(..., min_length=1)
    days_available: int = Field(..., ge=1, le=60)
    budget: float = Field(..., gt=0)
    priority: PriorityEnum = PriorityEnum.balanced
    preferred_transport: List[str] = Field(default_factory=list)

    @field_validator("destinations")
    @classmethod
    def validate_destinations(cls, value: List[str]) -> List[str]:
        normalized = [city.strip() for city in value if city.strip()]
        if len(set(normalized)) != len(normalized):
            raise ValueError("Destination list contains duplicates")
        return normalized
