"""
Stage 3 – features
Reads data/transformed/events.csv and writes data/features/events.csv.

Adds two columns to every row:
  duration_minutes  – duration_seconds / 60 (float, 4 decimal places)
  weekday           – full day-of-week name derived from `date`
                      (Monday, Tuesday, …, Sunday)

Row count is unchanged.
"""

import pandas as pd
from pathlib import Path

INPUT  = Path("data/transformed/events.csv")
OUTPUT = Path("data/features/events.csv")


def main() -> None:
    df = pd.read_csv(INPUT)

    df["duration_minutes"] = (df["duration_seconds"] / 60).round(4)
    df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"features: {len(df)} rows written to {OUTPUT}")


if __name__ == "__main__":
    main()
