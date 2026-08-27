"""Anomalies API — provides anomaly detection results."""

from fastapi import APIRouter, Query

router = APIRouter(prefix="/api", tags=["anomalies"])


@router.get("/anomalies")
async def get_anomalies(
    severity: str | None = Query(None, enum=["low", "medium", "high", "critical"]),
    route_code: str | None = Query(None),
    limit: int = Query(50, ge=1, le=200),
):
    """Get detected fare anomalies."""
    return {
        "anomalies": [
            {
                "id": "1",
                "route_code": "DEL-BOM",
                "airline_code": "SG",
                "travel_date": "2025-04-10",
                "total_fare": 12500,
                "expected_range": {"min": 3800, "max": 7200},
                "anomaly_score": -0.35,
                "severity": "critical",
                "description": "Fare of ₹12,500 on DEL-BOM is significantly higher than expected",
                "detected_at": "2025-04-10T12:00:00Z",
            },
            {
                "id": "2",
                "route_code": "BOM-BLR",
                "airline_code": "6E",
                "travel_date": "2025-04-12",
                "total_fare": 1800,
                "expected_range": {"min": 3200, "max": 5500},
                "anomaly_score": -0.22,
                "severity": "high",
                "description": "Fare of ₹1,800 on BOM-BLR is unusually low",
                "detected_at": "2025-04-12T12:00:00Z",
            },
        ],
        "total": 7,
        "by_severity": {
            "critical": 2,
            "high": 3,
            "medium": 1,
            "low": 1,
        },
    }
