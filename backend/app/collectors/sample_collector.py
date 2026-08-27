from datetime import datetime, timedelta
from typing import Any
from random import uniform, choice, seed
from .base import BaseCollector

# Major Indian routes for sample data
SAMPLE_ROUTES = [
    ("DEL", "BOM"),
    ("DEL", "MAA"),
    ("BOM", "BLR"),
    ("DEL", "BLR"),
    ("DEL", "CCU"),
    ("BOM", "CCU"),
    ("BLR", "HYD"),
    ("DEL", "HYD"),
    ("BOM", "GOI"),
    ("DEL", "LED"),
]

SAMPLE_AIRLINES = [
    ("6E", "IndiGo"),
    ("SG", "SpiceJet"),
    ("AI", "Air India"),
    ("G8", "Go First"),
    ("IX", "AirAsia India"),
]

# Base fares by route (approximate INR)
ROUTE_BASE_FARES = {
    ("DEL", "BOM"): 4500,
    ("DEL", "MAA"): 5200,
    ("BOM", "BLR"): 3800,
    ("DEL", "BLR"): 5500,
    ("DEL", "CCU"): 5800,
    ("BOM", "CCU"): 6200,
    ("BLR", "HYD"): 3200,
    ("DEL", "HYD"): 4800,
    ("BOM", "GOI"): 4200,
    ("DEL", "LED"): 6500,
}


class SampleDataCollector(BaseCollector):
    """Generates realistic sample fare data for demo/MVP purposes.

    Clearly labeled as SAMPLE data — never claimed to be live.
    """

    def __init__(self, days_back: int = 30, observations_per_day: int = 15):
        super().__init__(source_name="sample_data")
        self.days_back = days_back
        self.observations_per_day = observations_per_day
        seed(42)  # Reproducible sample data

    async def collect(self) -> list[dict[str, Any]]:
        data = []
        today = datetime.utcnow().date()

        for day_offset in range(self.days_back, 0, -1):
            travel_date = today + timedelta(days=day_offset)

            for _ in range(self.observations_per_day):
                route = choice(SAMPLE_ROUTES)
                airline = choice(SAMPLE_AIRLINES)
                base_fare = ROUTE_BASE_FARES[route]

                # Advance days (lead time): 1 to 60 days before travel
                advance_days = day_offset

                # Fare varies by lead time: closer to travel = more expensive
                lead_time_multiplier = 1.0 + (1.0 / max(advance_days, 1)) * 0.3
                fare_variation = uniform(0.85, 1.15)  # ±15% random variation

                total_fare = round(base_fare * lead_time_multiplier * fare_variation, 2)
                taxes = round(total_fare * 0.12, 2)  # ~12% taxes
                base = round(total_fare - taxes, 2)

                data.append({
                    "airline_code": airline[0],
                    "airline_name": airline[1],
                    "origin_iata": route[0],
                    "destination_iata": route[1],
                    "travel_date": travel_date.isoformat(),
                    "advance_days": advance_days,
                    "base_fare": base,
                    "taxes": taxes,
                    "total_fare": total_fare,
                    "currency": "INR",
                    "source": "sample_data",
                    "collected_at": datetime.utcnow().isoformat(),
                })

        return data
