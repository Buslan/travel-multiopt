from __future__ import annotations

from typing import Dict, List


class BudgetEstimator:
    def estimate_total(self, segments: List[dict], stay_plan: Dict[str, int]) -> float:
        transport_total = sum(segment["estimated_price"] for segment in segments)
        hotel_total = sum(days * 2500 for city, days in stay_plan.items() if city)
        food_total = sum(days * 1200 for city, days in stay_plan.items() if city)
        return round(transport_total + hotel_total + food_total, 2)

    def estimate_days_required(self, segments: List[dict], stay_plan: Dict[str, int]) -> float:
        travel_days = sum(segment["estimated_hours"] for segment in segments) / 24
        return round(travel_days + sum(stay_plan.values()), 2)
