from __future__ import annotations

from collections import defaultdict
from typing import Dict, List

from app.models.domain import TransportOption


_RAW_TRANSPORT_DATA = [
    ("Moscow", "Saint Petersburg", "train", 4.5, 3200),
    ("Moscow", "Saint Petersburg", "plane", 1.5, 5500),
    ("Moscow", "Kazan", "train", 11.0, 4200),
    ("Moscow", "Kazan", "plane", 1.7, 4900),
    ("Moscow", "Sochi", "train", 23.0, 6500),
    ("Moscow", "Sochi", "plane", 2.5, 8300),
    ("Saint Petersburg", "Kazan", "plane", 2.2, 6100),
    ("Saint Petersburg", "Kazan", "train", 20.0, 5000),
    ("Saint Petersburg", "Sochi", "plane", 3.5, 9000),
    ("Saint Petersburg", "Sochi", "train", 33.0, 7200),
    ("Kazan", "Sochi", "plane", 2.8, 7100),
    ("Kazan", "Sochi", "train", 32.0, 5400),
    ("Kazan", "Nizhny Novgorod", "train", 6.0, 2700),
    ("Moscow", "Nizhny Novgorod", "train", 4.0, 1800),
    ("Nizhny Novgorod", "Saint Petersburg", "train", 14.0, 3500),
    ("Sochi", "Yekaterinburg", "plane", 3.3, 9500),
    ("Moscow", "Yekaterinburg", "plane", 2.3, 7900),
    ("Kazan", "Yekaterinburg", "train", 13.0, 4100),
    ("Saint Petersburg", "Yekaterinburg", "plane", 2.8, 8800),
]

_DEFAULT_STAY_DAYS = {
    "Moscow": 1,
    "Saint Petersburg": 2,
    "Kazan": 2,
    "Sochi": 3,
    "Nizhny Novgorod": 1,
    "Yekaterinburg": 2,
}


def get_all_cities() -> List[str]:
    cities = set()
    for origin, destination, *_ in _RAW_TRANSPORT_DATA:
        cities.add(origin)
        cities.add(destination)
    return sorted(cities)



def get_default_stay_days() -> Dict[str, int]:
    return dict(_DEFAULT_STAY_DAYS)



def get_transport_graph() -> Dict[str, List[TransportOption]]:
    graph: Dict[str, List[TransportOption]] = defaultdict(list)
    for origin, destination, transport, hours, price in _RAW_TRANSPORT_DATA:
        graph[origin].append(
            TransportOption(
                origin=origin,
                destination=destination,
                transport=transport,
                hours=hours,
                price=price,
            )
        )
        graph[destination].append(
            TransportOption(
                origin=destination,
                destination=origin,
                transport=transport,
                hours=hours,
                price=price,
            )
        )
    return dict(graph)
