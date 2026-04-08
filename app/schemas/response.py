from typing import Dict, List

from pydantic import BaseModel


class RouteSegment(BaseModel):
    origin: str
    destination: str
    transport: str
    estimated_hours: float
    estimated_price: float
    score: float


class PlanSummary(BaseModel):
    total_hours: float
    total_price: float
    within_budget: bool
    days_required: float
    optimization_reason: str


class PlanResponse(BaseModel):
    ordered_trip: List[str]
    segments: List[RouteSegment]
    summary: PlanSummary
    city_stay_plan: Dict[str, int]
    warnings: List[str]


class StrategyComparisonItem(BaseModel):
    strategy: str
    total_price: float
    total_hours: float
    route: List[str]
