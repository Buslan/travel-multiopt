from __future__ import annotations

from typing import List

from app.repositories.mock_data import get_default_stay_days, get_transport_graph
from app.schemas.request import PlanRequest
from app.schemas.response import PlanResponse, PlanSummary, StrategyComparisonItem
from app.services.budget_estimator import BudgetEstimator
from app.services.itinerary_builder import ItineraryBuilder
from app.services.route_optimizer import RouteOptimizer
from app.services.segment_selector import SegmentSelector
from app.utils.weights import get_weights


class TravelPlannerService:
    def __init__(self) -> None:
        self.graph = get_transport_graph()
        self.default_stay_days = get_default_stay_days()
        self.optimizer = RouteOptimizer(self.graph)
        self.selector = SegmentSelector(self.graph)
        self.budget_estimator = BudgetEstimator()
        self.itinerary_builder = ItineraryBuilder()

    def build_plan(self, request: PlanRequest) -> PlanResponse:
        weights = get_weights(request.priority.value)
        ordered_trip = self.optimizer.optimize(
            start_city=request.start_city,
            destinations=request.destinations,
            weights=weights,
            preferred_transport=request.preferred_transport,
        )
        stay_plan = self.itinerary_builder.build_stay_plan(ordered_trip, self.default_stay_days)
        segments = self.selector.build_segments(ordered_trip, weights, request.preferred_transport)
        total_price = self.budget_estimator.estimate_total(segments, stay_plan)
        days_required = self.budget_estimator.estimate_days_required(segments, stay_plan)
        warnings = self.itinerary_builder.collect_warnings(
            request.budget,
            total_price,
            request.days_available,
            days_required,
        )

        reason = self._build_reason_text(request.priority.value)

        return PlanResponse(
            ordered_trip=ordered_trip,
            segments=segments,
            summary=PlanSummary(
                total_hours=round(sum(x["estimated_hours"] for x in segments), 2),
                total_price=total_price,
                within_budget=total_price <= request.budget,
                days_required=days_required,
                optimization_reason=reason,
            ),
            city_stay_plan=stay_plan,
            warnings=warnings,
        )

    def compare_strategies(self, request: PlanRequest) -> List[StrategyComparisonItem]:
        results: List[StrategyComparisonItem] = []
        for strategy in ["cheapest", "fastest", "balanced"]:
            payload = request.model_dump()
            payload["priority"] = strategy
            updated = PlanRequest(**payload)
            plan = self.build_plan(updated)
            results.append(
                StrategyComparisonItem(
                    strategy=strategy,
                    total_price=plan.summary.total_price,
                    total_hours=plan.summary.total_hours,
                    route=plan.ordered_trip,
                )
            )
        return results

    @staticmethod
    def _build_reason_text(priority: str) -> str:
        reasons = {
            "cheapest": "Маршрут ориентирован в первую очередь на снижение общей стоимости поездки.",
            "fastest": "Маршрут ориентирован в первую очередь на сокращение времени в пути.",
            "balanced": "Маршрут построен как компромисс между стоимостью и временем.",
        }
        return reasons.get(priority, reasons["balanced"])
