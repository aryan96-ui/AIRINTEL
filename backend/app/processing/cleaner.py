"""Data Cleaning Pipeline for AIRINTEL

Pipeline: Raw Data → Duplicates → Normalize → Validate → Clean
"""

import pandas as pd
import numpy as np
from typing import Any
import logging

logger = logging.getLogger(__name__)

# Airline name normalization mapping
AIRLINE_NORMALIZATION = {
    "6E": "IndiGo",
    "SG": "SpiceJet",
    "AI": "Air India",
    "G8": "Go First",
    "IX": "AirAsia India",
    "I5": "AirAsia India",
    "QP": "Akasa Air",
    "UK": "Vistara",
}

# Valid Indian airport IATA codes (major ones)
VALID_IATA_CODES = {
    "DEL", "BOM", "BLR", "MAA", "CCU", "HYD", "GOI", "LED",
    "PNQ", "AMD", "JAI", "LKO", "COK", "TRV", "PAT", "BHO",
    "NAG", "RJA", "VTZ", "IXZ", "SHL", "IMF", "UDR", "IDR",
    "JLR", "RPR", "PAT", "PAT", "IXR", "PAT",
}


class FareDataCleaner:
    """Cleans raw fare observation data.

    Steps:
    1. Convert to DataFrame
    2. Remove exact duplicates
    3. Normalize airline names
    4. Normalize airport codes
    5. Validate dates
    6. Validate fare values (no negatives, no zero fares)
    7. Handle missing values (drop incomplete records)
    8. Flag suspicious outliers (don't delete — flag for review)
    9. Return clean DataFrame
    """

    def __init__(self):
        self.stats = {
            "input_records": 0,
            "duplicates_removed": 0,
            "invalid_airports_removed": 0,
            "invalid_fares_removed": 0,
            "missing_values_removed": 0,
            "outliers_flagged": 0,
            "output_records": 0,
        }

    def clean(self, raw_data: list[dict[str, Any]]) -> pd.DataFrame:
        """Run the full cleaning pipeline."""
        self._reset_stats()

        df = pd.DataFrame(raw_data)
        self.stats["input_records"] = len(df)
        logger.info(f"Cleaning pipeline started: {len(df)} raw records")

        if df.empty:
            return df

        # Step 1: Remove exact duplicates
        df = self._remove_duplicates(df)

        # Step 2: Normalize airline names
        df = self._normalize_airlines(df)

        # Step 3: Validate and normalize airport codes
        df = self._validate_airports(df)

        # Step 4: Validate dates
        df = self._validate_dates(df)

        # Step 5: Validate fare values
        df = self._validate_fares(df)

        # Step 6: Handle missing values
        df = self._handle_missing(df)

        # Step 7: Flag outliers
        df = self._flag_outliers(df)

        self.stats["output_records"] = len(df)
        logger.info(f"Cleaning pipeline complete: {self.stats}")
        return df

    def get_stats(self) -> dict[str, int]:
        return self.stats.copy()

    def _reset_stats(self):
        for key in self.stats:
            self.stats[key] = 0

    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        df = df.drop_duplicates(
            subset=[
                "airline_code",
                "origin_iata",
                "destination_iata",
                "travel_date",
                "advance_days",
            ],
            keep="first",
        )
        self.stats["duplicates_removed"] = before - len(df)
        return df

    def _normalize_airlines(self, df: pd.DataFrame) -> pd.DataFrame:
        df["airline_name"] = df["airline_code"].map(AIRLINE_NORMALIZATION).fillna(
            df.get("airline_name", df["airline_code"])
        )
        return df

    def _validate_airports(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        mask = df["origin_iata"].isin(VALID_IATA_CODES) & df[
            "destination_iata"
        ].isin(VALID_IATA_CODES)
        df = df[mask]
        self.stats["invalid_airports_removed"] = before - len(df)
        return df

    def _validate_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        df["travel_date"] = pd.to_datetime(df["travel_date"], errors="coerce")
        df = df.dropna(subset=["travel_date"])
        return df

    def _validate_fares(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        # Remove records with zero or negative fares
        df = df[
            (df["total_fare"] > 0)
            & (df["base_fare"] > 0)
            & (df["taxes"] >= 0)
        ]
        self.stats["invalid_fares_removed"] = before - len(df)
        return df

    def _handle_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        required_cols = [
            "airline_code",
            "origin_iata",
            "destination_iata",
            "travel_date",
            "total_fare",
        ]
        df = df.dropna(subset=required_cols)
        self.stats["missing_values_removed"] = before - len(df)
        return df

    def _flag_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Flag suspicious fare outliers using IQR method.

        Don't remove — flag for review.
        """
        df["is_outlier"] = False

        if len(df) < 4:
            return df

        q1 = df["total_fare"].quantile(0.25)
        q3 = df["total_fare"].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outlier_mask = (df["total_fare"] < lower_bound) | (
            df["total_fare"] > upper_bound
        )
        df.loc[outlier_mask, "is_outlier"] = True
        self.stats["outliers_flagged"] = int(outlier_mask.sum())

        return df
