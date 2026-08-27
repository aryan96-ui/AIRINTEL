"""Airlines API — provides airline information."""

from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["airlines"])


@router.get("/airlines")
async def get_airlines():
    """Get list of all airlines in the dataset."""
    return {
        "airlines": [
            {"id": "1", "name": "IndiGo", "code": "6E", "share": "6E"},
            {"id": "2", "name": "SpiceJet", "code": "SG", "share": "SG"},
            {"id": "3", "name": "Air India", "code": "AI", "share": "AI"},
            {"id": "4", "name": "Go First", "code": "G8", "share": "G8"},
            {"id": "5", "name": "AirAsia India", "code": "IX", "share": "IX"},
            {"id": "6", "name": "Vistara", "code": "UK", "share": "UK"},
            {"id": "7", "name": "Akasa Air", "code": "QP", "share": "QP"},
        ],
        "total": 7,
    }
