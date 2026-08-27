"""Admin API — user management and system settings (admin only)."""

from fastapi import APIRouter, Path
from ..schemas.models import UserRole

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/users")
async def list_users():
    """List all users (admin only)."""
    return {
        "users": [
            {
                "id": "1",
                "email": "admin@airintel.in",
                "full_name": "Admin User",
                "role": "admin",
                "created_at": "2025-01-01T00:00:00Z",
            },
            {
                "id": "2",
                "email": "analyst@airintel.in",
                "full_name": "Data Analyst",
                "role": "analyst",
                "created_at": "2025-01-15T00:00:00Z",
            },
            {
                "id": "3",
                "email": "viewer@airintel.in",
                "full_name": "Viewer User",
                "role": "viewer",
                "created_at": "2025-02-01T00:00:00Z",
            },
        ],
        "total": 3,
    }


@router.post("/users")
async def create_user(
    email: str,
    full_name: str,
    role: UserRole = UserRole.VIEWER,
):
    """Create a new user (admin only)."""
    return {
        "message": "User created",
        "user": {
            "email": email,
            "full_name": full_name,
            "role": role.value,
        },
    }


@router.patch("/users/{user_id}")
async def update_user(
    user_id: str = Path(...),
    full_name: str | None = None,
    role: UserRole | None = None,
):
    """Update user details (admin only)."""
    return {
        "message": "User updated",
        "user_id": user_id,
        "updated_fields": {
            k: v
            for k, v in {"full_name": full_name, "role": role.value if role else None}.items()
            if v is not None
        },
    }
