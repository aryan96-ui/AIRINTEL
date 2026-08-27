"""Airfare Index API — provides index values and history."""

from fastapi import APIRouter, Query
from datetime import date

router = APIRouter(prefix="/api", tags=["index"])


@router.get("/index")
async def get_index(
    route_code: str | None = Query(None, description="Filter by route, e.g., DEL-BOM"),
    granularity: str = Query("daily", enum=["daily", "weekly", "monthly"]),
    start_date: date | None = None,
    end_date: date | None = None,
):
    """Get airfare price index values.

    Returns aggregate and per-route index time series.
    """
    # Sample response structure
    return {
        "base_period": "2025-01",
        "granularity": granularity,
        "route_filter": route_code,
        "current_index": 117.42,
        "data": [
            {
                "date": "2025-01-15",
                "route_code": "ALL",
                "index_value": 100.00,
            },
            {
                "date": "2025-02-15",
                "route_code": "ALL",
                "index_value": 105.23,
            },
            {
                "date": "2025-03-15",
                "route_code": "ALL",
                "index_value": 112.45,
            },
            {
                "date": "2025-04-15",
                "route_code": "ALL",
                "index_value": 117.42,
            },
        ],
    }


@router.get("/index/summary")
async def get_index_summary():
    """Get current index summary with daily/monthly changes."""
    return {
        "current_index": 117.42,
        "daily_change": 2.31,
        "monthly_change": 8.73,
        "base_period": "2025-01",
        "route_count": 10,
    }
