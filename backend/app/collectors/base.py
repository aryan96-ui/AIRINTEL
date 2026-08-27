from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any
import logging

logger = logging.getLogger(__name__)


class BaseCollector(ABC):
    """Base class for all data collectors.

    All collectors must implement collect() and return a list of raw fare observations.
    """

    def __init__(self, source_name: str):
        self.source_name = source_name
        self.records_collected = 0
        self.started_at: datetime | None = None
        self.completed_at: datetime | None = None
        self.error: str | None = None

    @abstractmethod
    async def collect(self) -> list[dict[str, Any]]:
        """Collect fare data and return raw observations.

        Returns:
            List of dicts with keys:
                airline_code, origin_iata, destination_iata,
                travel_date, base_fare, taxes, total_fare,
                currency, source, collected_at
        """
        ...

    async def run(self) -> list[dict[str, Any]]:
        """Execute collection with timing and error handling."""
        self.started_at = datetime.utcnow()
        logger.info(f"Starting collection: {self.source_name}")

        try:
            data = await self.collect()
            self.records_collected = len(data)
            self.completed_at = datetime.utcnow()
            logger.info(
                f"Collection complete: {self.source_name} — "
                f"{self.records_collected} records in "
                f"{(self.completed_at - self.started_at).total_seconds():.1f}s"
            )
            return data
        except Exception as e:
            self.error = str(e)
            self.completed_at = datetime.utcnow()
            logger.error(f"Collection failed: {self.source_name} — {e}")
            raise

    def get_run_info(self) -> dict[str, Any]:
        return {
            "source": self.source_name,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "records_collected": self.records_collected,
            "status": "completed" if self.error is None else "failed",
            "error_message": self.error,
        }
