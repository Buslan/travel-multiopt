from __future__ import annotations

from typing import Dict, List, Sequence


class ItineraryBuilder:
    def build_stay_plan(self, route: Sequence[str], default_stay_days: Dict[str, int]) -> Dict[str, int]:
        plan: Dict[str, int] = {}
        for city in route[1:]:
            plan[city] = default_stay_days.get(city, 1)
        return plan

    def collect_warnings(self, budget: float, total_price: float, days_available: int, days_required: float) -> List[str]:
        warnings: List[str] = []
        if total_price > budget:
            warnings.append("Маршрут превышает указанный бюджет. Стоит уменьшить число точек или сменить приоритет на cheapest.")
        if days_required > days_available:
            warnings.append("Поездка не помещается в доступное число дней. Нужна коррекция длительности пребывания.")
        if not warnings:
            warnings.append("Сценарий выглядит реалистично для MVP-версии расчёта.")
        return warnings
