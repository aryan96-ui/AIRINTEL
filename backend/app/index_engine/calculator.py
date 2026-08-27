"""Airfare Price Index Calculator for AIRINTEL

Prototype methodology:
- Fixed basket of major routes
- Base period = 100
- Index = (Current Period Weighted Average / Base Period Weighted Average) × 100

This is a prototype aligned to the problem statement, NOT the official government CPI formula.
"""

import pandas as pd
import numpy as np
from datetime import date, datetime
from typing import Any
import logging

logger = logging.getLogger(__name__)

# Default basket weights (based on approximate passenger volume)
DEFAULT_ROUTE_WEIGHTS = {
    "DEL-BOM": 0.18,
    "DEL-MAA": 0.12,
    "BOM-BLR": 0.10,
    "DEL-BLR": 0.14,
    "DEL-CCU": 0.08,
    "BOM-CCU": 0.05,
    "BLR-HYD": 0.07,
    "DEL-HYD": 0.10,
    "BOM-GOI": 0.06,
    "DEL-LED": 0.10,
}


class AirfareIndexCalculator:
    """Calculates airfare price index from cleaned fare data.

    Steps:
    1. Calculate route-level average fares per day
    2. Define base period averages
    3. Calculate weighted index
    4. Return index time series
    """

    def __init__(
        self,
        base_period: str = "2025-01",
        route_weights: dict[str, float] | None = None,
    ):
        self.base_period = base_period
        self.route_weights = route_weights or DEFAULT_ROUTE_WEIGHTS

        # Normalize weights to sum to 1.0
        total = sum(self.route_weights.values())
        self.route_weights = {
            k: v / total for k, v in self.route_weights.items()
        }

        self.base_averages: dict[str, float] = {}

    def calculate(
        self,
        fare_df: pd.DataFrame,
        granularity: str = "daily",
    ) -> list[dict[str, Any]]:
        """Calculate airfare index from fare data.

        Args:
            fare_df: Cleaned fare data with columns:
                origin_iata, destination_iata, travel_date, total_fare
            granularity: "daily", "weekly", or "monthly"

        Returns:
            List of index records with date, route_code, index_value
        """
        if fare_df.empty:
            logger.warning("Empty fare data — returning empty index")
            return []

        # Create route_code column
        fare_df = fare_df.copy()
        fare_df["route_code"] = (
            fare_df["origin_iata"] + "-" + fare_df["destination_iata"]
        )

        # Step 1: Calculate base period average fares per route
        base_mask = fare_df["travel_date"].dt.to_period("M").astype(str) == self.base_period
        base_data = fare_df[base_mask]

        if base_data.empty:
            logger.warning(
                f"No data for base period {self.base_period} — "
                f"using earliest available period"
            )
            # Fallback: use the earliest month as base
            fare_df["_month"] = fare_df["travel_date"].dt.to_period("M").astype(str)
            earliest_month = fare_df["_month"].min()
            base_mask = fare_df["_month"] == earliest_month
            base_data = fare_df[base_mask]
            self.base_period = earliest_month

        self.base_averages = (
            base_data.groupby("route_code")["total_fare"].mean().to_dict()
        )

        logger.info(f"Base period: {self.base_period}")
        logger.info(f"Base averages: {self.base_averages}")

        # Step 2: Calculate index for each date
        if granularity == "daily":
            fare_df["_period"] = fare_df["travel_date"]
        elif granularity == "weekly":
            fare_df["_period"] = fare_df["travel_date"].dt.to_period("W").apply(
                lambda x: x.start_time.date()
            )
        else:  # monthly
            fare_df["_period"] = fare_df["travel_date"].dt.to_period("M").apply(
                lambda x: x.start_time.date()
            )

        # Group by period and route, compute mean fare
        period_route_avg = (
            fare_df.groupby(["_period", "route_code"])["total_fare"]
            .mean()
            .reset_index()
        )

        # Step 3: Calculate weighted index per period
        index_records = []
        for period_date, group in period_route_avg.groupby("_period"):
            weighted_current = 0.0
            weighted_base = 0.0

            for _, row in group.iterrows():
                route = row["route_code"]
                if route not in self.route_weights:
                    continue

                weight = self.route_weights[route]
                current_fare = row["total_fare"]
                base_fare = self.base_averages.get(route)

                if base_fare and base_fare > 0:
                    weighted_current += weight * current_fare
                    weighted_base += weight * base_fare

            if weighted_base > 0:
                index_value = (weighted_current / weighted_base) * 100.0
            else:
                index_value = 100.0

            index_records.append({
                "date": period_date,
                "route_code": "ALL",  # Aggregate index
                "index_value": round(index_value, 4),
                "base_period": self.base_period,
                "granularity": granularity,
            })

        # Also compute per-route index
        for period_date, group in period_route_avg.groupby("_period"):
            for _, row in group.iterrows():
                route = row["route_code"]
                base_fare = self.base_averages.get(route)
                if base_fare and base_fare > 0:
                    route_index = (row["total_fare"] / base_fare) * 100.0
                else:
                    route_index = 100.0

                index_records.append({
                    "date": period_date,
                    "route_code": route,
                    "index_value": round(route_index, 4),
                    "base_period": self.base_period,
                    "granularity": granularity,
                })

        logger.info(f"Calculated {len(index_records)} index records")
        return index_records

    def get_summary(self, index_records: list[dict]) -> dict[str, Any]:
        """Get summary statistics for the index."""
        if not index_records:
            return {
                "current_index": 100.0,
                "daily_change": 0.0,
                "monthly_change": 0.0,
                "base_period": self.base_period,
                "route_count": 0,
            }

        aggregate = [r for r in index_records if r["route_code"] == "ALL"]

        if not aggregate:
            return {
                "current_index": 100.0,
                "daily_change": 0.0,
                "monthly_change": 0.0,
                "base_period": self.base_period,
                "route_count": 0,
            }

        aggregate.sort(key=lambda x: x["date"])
        current = aggregate[-1]["index_value"]

        daily_change = 0.0
        if len(aggregate) >= 2:
            previous = aggregate[-2]["index_value"]
            if previous > 0:
                daily_change = ((current - previous) / previous) * 100

        monthly_change = 0.0
        if len(aggregate) >= 30:
            month_ago = aggregate[-30]["index_value"]
            if month_ago > 0:
                monthly_change = ((current - month_ago) / month_ago) * 100

        route_count = len(set(r["route_code"] for r in index_records)) - 1  # minus "ALL"

        return {
            "current_index": round(current, 2),
            "daily_change": round(daily_change, 2),
            "monthly_change": round(monthly_change, 2),
            "base_period": self.base_period,
            "route_count": route_count,
        }
