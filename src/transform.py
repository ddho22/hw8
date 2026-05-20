"""
Stage 2 – transform
Reads data/clean/events.csv and writes data/transformed/events.csv.

Adds a `date` column containing the date portion of `timestamp`
in YYYY-MM-DD format.
"""

import pandas as pd
from pathlib import Path

INPUT  = Path("data/clean/events.csv")
OUTPUT = Path("data/transformed/events.csv")


def main() -> None:
    df = pd.read_csv(INPUT)

    df["date"] = pd.to_datetime(df["timestamp"]).dt.strftime("%Y-%m-%d")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"transform: {len(df)} rows written to {OUTPUT}")


if __name__ == "__main__":
    main()
