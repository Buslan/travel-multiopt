from fastapi import APIRouter

from app.repositories.mock_data import get_all_cities

router = APIRouter()


@router.get("/cities")
def list_cities() -> dict:
    return {"cities": get_all_cities()}
