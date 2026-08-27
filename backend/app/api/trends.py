"""Trends API — provides price trend data and analytics."""

from fastapi import APIRouter, Query

router = APIRouter(prefix="/api", tags=["trends"])


@router.get("/trends")
async def get_trends(
    route_code: str | None = Query(None, description="Filter by route"),
    days: int = Query(30, description="Number of days of history"),
):
    """Get price trend data for routes."""
    return {
        "routes": [
            {
                "route_code": "DEL-BOM",
                "data_points": [
                    {"date": "2025-04-01", "avg_fare": 4800, "min_fare": 3200, "max_fare": 6500, "observation_count": 15},
                    {"date": "2025-04-08", "avg_fare": 4950, "min_fare": 3300, "max_fare": 6800, "observation_count": 14},
                    {"date": "2025-04-15", "avg_fare": 5100, "min_fare": 3400, "max_fare": 7100, "observation_count": 16},
                ],
            },
            {
                "route_code": "DEL-BLR",
                "data_points": [
                    {"date": "2025-04-01", "avg_fare": 5200, "min_fare": 3800, "max_fare": 7200, "observation_count": 12},
                    {"date": "2025-04-08", "avg_fare": 5350, "min_fare": 3900, "max_fare": 7400, "observation_count": 13},
                    {"date": "2025-04-15", "avg_fare": 5500, "min_fare": 4000, "max_fare": 7600, "observation_count": 11},
                ],
            },
        ],
        "days": days,
    }


@router.get("/lead-time")
async def get_lead_time(
    route_code: str | None = Query(None),
    airline_code: str | None = Query(None),
):
    """Get lead-time analysis (fare vs. advance booking days)."""
    return {
        "route_filter": route_code,
        "airline_filter": airline_code,
        "buckets": [
            {"bucket": "T+1", "avg_fare": 6200, "min_fare": 4500, "max_fare": 8900, "observation_count": 150},
            {"bucket": "T+7", "avg_fare": 5400, "min_fare": 3800, "max_fare": 7500, "observation_count": 200},
            {"bucket": "T+15", "avg_fare": 4800, "min_fare": 3200, "max_fare": 6800, "observation_count": 180},
            {"bucket": "T+30", "avg_fare": 4300, "min_fare": 2900, "max_fare": 6200, "observation_count": 160},
            {"bucket": "T+45", "avg_fare": 4100, "min_fare": 2800, "max_fare": 5900, "observation_count": 120},
        ],
    }
