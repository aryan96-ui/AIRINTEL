"""Dashboard API — provides summary data for the main dashboard."""

from fastapi import APIRouter
from datetime import datetime

router = APIRouter(prefix="/api", tags=["dashboard"])


@router.get("/dashboard")
async def get_dashboard():
    """Dashboard summary with key metrics.

    In production, this queries the database.
    MVP uses computed values from the in-memory pipeline.
    """
    return {
        "airfare_index": 117.42,
        "daily_change": 2.31,
        "monthly_change": 8.73,
        "active_routes": 10,
        "anomalies_count": 7,
        "total_fare_quotes": 4500,
        "last_updated": datetime.utcnow().isoformat(),
        "status": "sample_data",  # Clearly labeled as sample
    }
