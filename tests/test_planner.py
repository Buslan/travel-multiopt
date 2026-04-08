from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


REQUEST_BODY = {
    "start_city": "Moscow",
    "destinations": ["Saint Petersburg", "Kazan", "Sochi"],
    "days_available": 8,
    "budget": 50000,
    "priority": "balanced",
    "preferred_transport": ["train", "plane"],
}


def test_plan_endpoint_returns_route() -> None:
    response = client.post("/api/v1/plan", json=REQUEST_BODY)
    assert response.status_code == 200
    payload = response.json()
    assert payload["ordered_trip"][0] == "Moscow"
    assert len(payload["segments"]) == 3
    assert "summary" in payload


def test_compare_strategies() -> None:
    response = client.post("/api/v1/compare-strategies", json=REQUEST_BODY)
    assert response.status_code == 200
    payload = response.json()
    assert len(payload["items"]) == 3
