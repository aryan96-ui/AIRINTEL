"""Anomaly Detection for AIRINTEL

Uses Isolation Forest (unsupervised) to detect unusual fare patterns.
No labeled anomaly data needed — works well for this use case.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from typing import Any
import logging

logger = logging.getLogger(__name__)


class AnomalyDetector:
    """Detect fare anomalies using Isolation Forest.

    Features used:
    - total_fare
    - advance_days
    - fare_per_km (if distance available)
    - day_of_week
    """

    def __init__(self, contamination: float = 0.05, random_state: int = 42):
        self.contamination = contamination
        self.random_state = random_state
        self.model: IsolationForest | None = None
        self.scaler: StandardScaler | None = None

    def detect(self, fare_df: pd.DataFrame) -> list[dict[str, Any]]:
        """Run anomaly detection on fare data.

        Args:
            fare_df: DataFrame with columns including total_fare, advance_days

        Returns:
            List of anomaly records
        """
        if fare_df.empty or len(fare_df) < 10:
            logger.warning("Insufficient data for anomaly detection")
            return []

        df = fare_df.copy()

        # Engineer features
        df["day_of_week"] = pd.to_datetime(df["travel_date"]).dt.dayofweek
        features = ["total_fare", "advance_days", "day_of_week"]

        X = df[features].values

        # Scale features
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X)

        # Train Isolation Forest
        self.model = IsolationForest(
            contamination=self.contamination,
            random_state=self.random_state,
            n_estimators=100,
        )
        predictions = self.model.fit_predict(X_scaled)
        scores = self.model.decision_function(X_scaled)

        # Extract anomalies (prediction == -1)
        anomaly_mask = predictions == -1
        anomalies = []

        for idx in df.index[anomaly_mask]:
            row = df.loc[idx]
            score = float(scores[df.index.get_loc(idx)])

            # Map score to severity
            severity = self._score_to_severity(score)

            anomalies.append({
                "route_code": f"{row['origin_iata']}-{row['destination_iata']}",
                "origin_iata": row["origin_iata"],
                "destination_iata": row["destination_iata"],
                "airline_code": row.get("airline_code", ""),
                "travel_date": str(row["travel_date"]),
                "total_fare": float(row["total_fare"]),
                "advance_days": int(row["advance_days"]),
                "anomaly_score": round(score, 6),
                "severity": severity,
                "description": self._generate_description(row, score, severity),
            })

        logger.info(f"Detected {len(anomalies)} anomalies out of {len(df)} records")
        return anomalies

    def _score_to_severity(self, score: float) -> str:
        """Map anomaly score to severity level."""
        if score < -0.3:
            return "critical"
        elif score < -0.15:
            return "high"
        elif score < -0.05:
            return "medium"
        else:
            return "low"

    def _generate_description(
        self, row: pd.Series, score: float, severity: str
    ) -> str:
        """Generate human-readable anomaly description."""
        fare = row["total_fare"]
        advance = row["advance_days"]
        route = f"{row['origin_iata']}-{row['destination_iata']}"

        if fare > row.get("total_fare", 0):
            direction = "significantly higher"
        else:
            direction = "unusually low"

        return (
            f"Fare of ₹{fare:,.0f} on {route} ({advance} days advance) is "
            f"{direction} than expected (severity: {severity})"
        )

    def get_feature_importance(self) -> dict[str, float] | None:
        """Get feature importance from the trained model."""
        if self.model is None:
            return None

        # Isolation Forest doesn't have direct feature importance
        # but we can estimate from tree structure
        importances = np.zeros(self.model.n_features_in_)

        for tree in self.model.estimators_:
            # Count feature usage in splits
            feature_counts = np.bincount(
                tree.tree_.feature[tree.tree_.feature >= 0],
                minlength=self.model.n_features_in_,
            )
            importances += feature_counts

        # Normalize
        if importances.sum() > 0:
            importances /= importances.sum()

        feature_names = ["total_fare", "advance_days", "day_of_week"]
        return dict(zip(feature_names, importances.tolist()))
