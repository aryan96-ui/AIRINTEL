#!/usr/bin/env python3
"""AIRINTEL — Sample Data Generator

Generates realistic sample fare data for MVP demonstration.
Clearly labeled as SAMPLE data — never claimed to be live.
"""

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.collectors.sample_collector import SampleDataCollector
from backend.app.processing.cleaner import FareDataCleaner
from backend.app.index_engine.calculator import AirfareIndexCalculator
from backend.app.analytics.anomaly_detector import AnomalyDetector


async def main():
    print("=" * 60)
    print("AIRINTEL — Sample Data Pipeline")
    print("=" * 60)

    # Step 1: Collect sample data
    print("\n[1/4] Collecting sample fare data...")
    collector = SampleDataCollector(days_back=30, observations_per_day=15)
    raw_data = await collector.run()
    print(f"   [OK] Generated {len(raw_data)} raw fare observations")

    # Step 2: Clean data
    print("\n[2/4] Cleaning data...")
    cleaner = FareDataCleaner()
    clean_df = cleaner.clean(raw_data)
    stats = cleaner.get_stats()
    print(f"   [OK] Clean records: {len(clean_df)}")
    print(f"   [OK] Duplicates removed: {stats['duplicates_removed']}")
    print(f"   [OK] Outliers flagged: {stats['outliers_flagged']}")

    # Step 3: Calculate index
    print("\n[3/4] Calculating airfare index...")
    calculator = AirfareIndexCalculator(base_period="2025-01")
    index_records = calculator.calculate(clean_df, granularity="daily")
    summary = calculator.get_summary(index_records)
    print(f"   [OK] Index records: {len(index_records)}")
    print(f"   [OK] Current index: {summary['current_index']}")
    print(f"   [OK] Daily change: {summary['daily_change']}%")

    # Step 4: Detect anomalies
    print("\n[4/4] Detecting anomalies...")
    detector = AnomalyDetector(contamination=0.05)
    anomalies = detector.detect(clean_df)
    severity_counts = {}
    for a in anomalies:
        s = a["severity"]
        severity_counts[s] = severity_counts.get(s, 0) + 1
    print(f"   [OK] Anomalies detected: {len(anomalies)}")
    for sev, count in sorted(severity_counts.items()):
        print(f"     - {sev}: {count}")

    # Summary
    print("\n" + "=" * 60)
    print("PIPELINE SUMMARY")
    print("=" * 60)
    print(f"Raw observations: {len(raw_data)}")
    print(f"Clean records:    {len(clean_df)}")
    print(f"Index records:    {len(index_records)}")
    print(f"Anomalies:        {len(anomalies)}")
    print(f"Current index:    {summary['current_index']}")
    print(f"\nAll data is SAMPLE data for MVP demonstration.")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
