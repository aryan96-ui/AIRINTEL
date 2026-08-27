"""Routes API — provides route information and details."""

from fastapi import APIRouter, Path

router = APIRouter(prefix="/api", tags=["routes"])


@router.get("/routes")
async def get_routes():
    """Get all available routes with airport details."""
    return {
        "routes": [
            {
                "id": "1",
                "route_code": "DEL-BOM",
                "origin": {"iata_code": "DEL", "city": "Delhi", "name": "Indira Gandhi International"},
                "destination": {"iata_code": "BOM", "city": "Mumbai", "name": "Chhatrapati Shivaji International"},
                "distance_km": 1190,
            },
            {
                "id": "2",
                "route_code": "DEL-MAA",
                "origin": {"iata_code": "DEL", "city": "Delhi", "name": "Indira Gandhi International"},
                "destination": {"iata_code": "MAA", "city": "Chennai", "name": "Chennai International"},
                "distance_km": 1760,
            },
            {
                "id": "3",
                "route_code": "BOM-BLR",
                "origin": {"iata_code": "BOM", "city": "Mumbai", "name": "Chhatrapati Shivaji International"},
                "destination": {"iata_code": "BLR", "city": "Bangalore", "name": "Kempegowda International"},
                "distance_km": 840,
            },
        ],
        "total": 10,
    }


@router.get("/routes/{route_id}")
async def get_route_detail(route_id: str = Path(..., description="Route ID")):
    """Get detailed fare data for a specific route."""
    return {
        "route": {
            "id": route_id,
            "route_code": "DEL-BOM",
            "origin": {"iata_code": "DEL", "city": "Delhi"},
            "destination": {"iata_code": "BOM", "city": "Mumbai"},
        },
        "recent_fares": [
            {"date": "2025-04-14", "avg_fare": 5234, "min_fare": 3890, "max_fare": 7100, "observations": 12},
            {"date": "2025-04-15", "avg_fare": 5180, "min_fare": 3750, "max_fare": 6900, "observations": 15},
        ],
        "index_history": [
            {"date": "2025-04-01", "index_value": 115.3},
            {"date": "2025-04-15", "index_value": 117.8},
        ],
    }
