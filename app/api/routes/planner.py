from fastapi import APIRouter, HTTPException

from app.schemas.request import PlanRequest
from app.services.planner import TravelPlannerService

router = APIRouter()
service = TravelPlannerService()


@router.post("/plan")
def create_plan(request: PlanRequest):
    try:
        return service.build_plan(request)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/compare-strategies")
def compare_strategies(request: PlanRequest):
    try:
        return {"items": service.compare_strategies(request)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
