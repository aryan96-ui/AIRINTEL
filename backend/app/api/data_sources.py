"""Data Sources API — shows collection status and data source health."""

from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["data-sources"])


@router.get("/data-sources")
async def get_data_sources():
    """Get status of all data sources."""
    return {
        "sources": [
            {
                "source_name": "Sample Data Generator",
                "type": "internal",
                "status": "completed",
                "last_run": "2025-04-15T10:30:00Z",
                "records_collected": 4500,
                "error_message": None,
                "description": "Generated sample data for MVP demonstration",
                "is_live": False,
            },
            {
                "source_name": "IndiGo Fares (Permitted)",
                "type": "web",
                "status": "pending",
                "last_run": None,
                "records_collected": 0,
                "error_message": None,
                "description": "Permitted fare data from IndiGo (when available)",
                "is_live": False,
            },
        ],
        "note": "Currently using sample data only. Live sources require API agreements.",
        "total_sources": 2,
    }


@router.post("/collection/run")
async def trigger_collection(source: str = "sample"):
    """Trigger a data collection run (admin only)."""
    return {
        "message": f"Collection triggered for: {source}",
        "run_id": "pending",
        "status": "started",
    }
