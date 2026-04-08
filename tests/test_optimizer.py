from app.models.domain import OptimizationWeights
from app.repositories.mock_data import get_transport_graph
from app.services.route_optimizer import RouteOptimizer


def test_optimizer_keeps_start_city() -> None:
    optimizer = RouteOptimizer(get_transport_graph())
    route = optimizer.optimize(
        start_city="Moscow",
        destinations=["Kazan", "Saint Petersburg"],
        weights=OptimizationWeights(price_weight=0.5, time_weight=0.5),
        preferred_transport=["train"],
    )
    assert route[0] == "Moscow"
    assert set(route[1:]) == {"Kazan", "Saint Petersburg"}
