from dataclasses import dataclass


@dataclass(slots=True)
class TransportOption:
    origin: str
    destination: str
    transport: str
    hours: float
    price: float


@dataclass(slots=True)
class OptimizationWeights:
    price_weight: float
    time_weight: float
