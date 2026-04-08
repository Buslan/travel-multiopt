from __future__ import annotations

from typing import Dict, List, Sequence

from app.models.domain import OptimizationWeights, TransportOption


class RouteOptimizer:
    def __init__(self, graph: Dict[str, List[TransportOption]]):
        self.graph = graph

    def optimize(
        self,
        start_city: str,
        destinations: Sequence[str],
        weights: OptimizationWeights,
        preferred_transport: Sequence[str] | None = None,
    ) -> List[str]:
        remaining = list(destinations)
        route = [start_city]
        current = start_city
        preferences = set(preferred_transport or [])

        while remaining:
            best_city = min(
                remaining,
                key=lambda city: self._best_leg_score(current, city, weights, preferences),
            )
            route.append(best_city)
            remaining.remove(best_city)
            current = best_city

        return self._two_opt_refinement(route, weights, preferences)

    def _best_leg_score(
        self,
        origin: str,
        destination: str,
        weights: OptimizationWeights,
        preferred_transport: set[str],
    ) -> float:
        candidates = [opt for opt in self.graph.get(origin, []) if opt.destination == destination]
        if not candidates:
            return float("inf")

        scored = []
        for option in candidates:
            score = option.price * weights.price_weight + option.hours * 1000 * weights.time_weight
            if preferred_transport and option.transport in preferred_transport:
                score *= 0.9
            scored.append(score)
        return min(scored)

    def _two_opt_refinement(
        self,
        route: List[str],
        weights: OptimizationWeights,
        preferred_transport: set[str],
    ) -> List[str]:
        best_route = route[:]
        improved = True

        while improved:
            improved = False
            for i in range(1, len(best_route) - 1):
                for j in range(i + 1, len(best_route)):
                    candidate = best_route[:i] + best_route[i:j][::-1] + best_route[j:]
                    if self._route_score(candidate, weights, preferred_transport) < self._route_score(
                        best_route, weights, preferred_transport
                    ):
                        best_route = candidate
                        improved = True
        return best_route

    def _route_score(
        self,
        route: Sequence[str],
        weights: OptimizationWeights,
        preferred_transport: set[str],
    ) -> float:
        score = 0.0
        for idx in range(len(route) - 1):
            score += self._best_leg_score(route[idx], route[idx + 1], weights, preferred_transport)
        return score
