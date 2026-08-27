"""Trend Analysis for AIRINTEL

Analyzes price trends, lead-time patterns, and route comparisons.
"""

import pandas as pd
import numpy as np
from datetime import date
from typing import Any
import logging

logger = logging.getLogger(__name__)

# Lead time buckets
LEAD_TIME_BUCKETS = [
    ("T+1", 1, 3),
    ("T+7", 4, 7),
    ("T+15", 8, 15),
    ("T+30", 16, 30),
    ("T+45", 31, 60),
]


class TrendAnalyzer:
    """Analyzes fare trends across time, routes, and airlines."""

    def analyze_routes(
        self, fare_df: pd.DataFrame, top_n: int = 10
    ) -> list[dict[str, Any]]:
        """Get trend data per route."""
        if fare_df.empty:
            return []

        df = fare_df.copy()
        df["route_code"] = df["origin_iata"] + "-" + df["destination_iata"]
        df["travel_date"] = pd.to_datetime(df["travel_date"])

        trends = []
        for route, group in df.groupby("route_code"):
            daily = (
                group.groupby("travel_date")["total_fare"]
                .agg(["mean", "min", "max", "count"])
                .reset_index()
            )

            trends.append({
                "route_code": route,
                "data_points": [
                    {
                        "date": row["travel_date"].date().isoformat(),
                        "avg_fare": round(row["mean"], 2),
                        "min_fare": round(row["min"], 2),
                        "max_fare": round(row["max"], 2),
                        "observation_count": int(row["count"]),
                    }
                    for _, row in daily.iterrows()
                ],
            })

        return trends[:top_n]

    def analyze_lead_time(
        self,
        fare_df: pd.DataFrame,
        route_code: str | None = None,
        airline_code: str | None = None,
    ) -> list[dict[str, Any]]:
        """Analyze fare by advance booking lead time."""
        if fare_df.empty:
            return []

        df = fare_df.copy()

        # Filter if specific route/airline requested
        if route_code:
            df["route_code"] = df["origin_iata"] + "-" + df["destination_iata"]
            df = df[df["route_code"] == route_code]

        if airline_code and "airline_code" in df.columns:
            df = df[df["airline_code"] == airline_code]

        # Assign to lead time buckets
        df["lead_time_bucket"] = df["advance_days"].apply(self._assign_bucket)

        # Calculate averages per bucket
        result = []
        for bucket_name, _, _ in LEAD_TIME_BUCKETS:
            bucket_data = df[df["lead_time_bucket"] == bucket_name]

            if not bucket_data.empty:
                result.append({
                    "bucket": bucket_name,
                    "avg_fare": round(float(bucket_data["total_fare"].mean()), 2),
                    "min_fare": round(float(bucket_data["total_fare"].min()), 2),
                    "max_fare": round(float(bucket_data["total_fare"].max()), 2),
                    "observation_count": int(len(bucket_data)),
                })

        return result

    def _assign_bucket(self, advance_days: int) -> str:
        for name, low, high in LEAD_TIME_BUCKETS:
            if low <= advance_days <= high:
                return name
        return "T+45+"  # Beyond our standard buckets

    def get_summary_stats(self, fare_df: pd.DataFrame) -> dict[str, Any]:
        """Get overall summary statistics."""
        if fare_df.empty:
            return {
                "total_observations": 0,
                "unique_routes": 0,
                "unique_airlines": 0,
                "avg_fare": 0,
                "date_range": {"start": None, "end": None},
            }

        df = fare_df.copy()
        df["route_code"] = df["origin_iata"] + "-" + df["destination_iata"]
        df["travel_date"] = pd.to_datetime(df["travel_date"])

        return {
            "total_observations": int(len(df)),
            "unique_routes": int(df["route_code"].nunique()),
            "unique_airlines": int(df.get("airline_code", pd.Series()).nunique()),
            "avg_fare": round(float(df["total_fare"].mean()), 2),
            "date_range": {
                "start": df["travel_date"].min().date().isoformat(),
                "end": df["travel_date"].max().date().isoformat(),
            },
        }
