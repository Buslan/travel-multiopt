from app.models.domain import OptimizationWeights


PRIORITY_MAP = {
    "cheapest": OptimizationWeights(price_weight=0.75, time_weight=0.25),
    "fastest": OptimizationWeights(price_weight=0.20, time_weight=0.80),
    "balanced": OptimizationWeights(price_weight=0.50, time_weight=0.50),
}



def get_weights(priority: str) -> OptimizationWeights:
    return PRIORITY_MAP.get(priority, PRIORITY_MAP["balanced"])
