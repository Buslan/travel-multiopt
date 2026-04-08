from __future__ import annotations

from typing import Dict, List, Sequence

from app.models.domain import OptimizationWeights, TransportOption


class SegmentSelector:
    def __init__(self, graph: Dict[str, List[TransportOption]]):
        self.graph = graph

    def build_segments(
        self,
        route: Sequence[str],
        weights: OptimizationWeights,
        preferred_transport: Sequence[str] | None = None,
    ) -> List[dict]:
        preferences = set(preferred_transport or [])
        segments: List[dict] = []
        for idx in range(len(route) - 1):
            origin = route[idx]
            destination = route[idx + 1]
            options = [x for x in self.graph.get(origin, []) if x.destination == destination]
            if not options:
                raise ValueError(f"No route found between {origin} and {destination}")

            best = min(options, key=lambda opt: self._score(opt, weights, preferences))
            segments.append(
                {
                    "origin": best.origin,
                    "destination": best.destination,
                    "transport": best.transport,
                    "estimated_hours": round(best.hours, 2),
                    "estimated_price": round(best.price, 2),
                    "score": round(self._score(best, weights, preferences), 2),
                }
            )
        return segments

    def _score(
        self,
        option: TransportOption,
        weights: OptimizationWeights,
        preferences: set[str],
    ) -> float:
        score = option.price * weights.price_weight + option.hours * 1000 * weights.time_weight
        if preferences and option.transport in preferences:
            score *= 0.9
        return score
