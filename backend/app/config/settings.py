from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # App
    ENVIRONMENT: str = "development"
    BACKEND_PORT: int = 8000

    # Supabase
    SUPABASE_URL: str = ""
    SUPABASE_ANON_KEY: str = ""
    SUPABASE_SERVICE_KEY: str = ""

    # Database
    DATABASE_URL: str = ""

    # Index
    INDEX_BASE_PERIOD: str = "2025-01"  # YYYY-MM format
    INDEX_BASKET_ROUTES: list[str] = [
        "DEL-BOM",
        "DEL-MAA",
        "BOM-BLR",
        "DEL-BLR",
        "DEL-CCU",
        "BOM-CCU",
        "BLR-HYD",
        "DEL-HYD",
        "BOM-GOI",
        "DEL-LED",
    ]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
