"""
Stage 1 – clean
Reads data/raw/events.csv and writes data/clean/events.csv.

Drops rows that have:
  - any missing field
  - an invalid event_type  (only: click, scroll, view, login, purchase are valid)
  - a non-positive duration_seconds

Normalises timestamp to ISO 8601 without sub-second precision:
  YYYY-MM-DDTHH:MM:SS
"""

import pandas as pd
from pathlib import Path

VALID_EVENT_TYPES = {"click", "scroll", "view", "login", "purchase"}

INPUT  = Path("data/raw/events.csv")
OUTPUT = Path("data/clean/events.csv")

TIMESTAMP_FORMATS = [
    "%Y-%m-%dT%H:%M:%S.%f",   # 2026-04-28T00:51:56.561
    "%Y-%m-%dT%H:%M:%S",       # 2026-04-06T23:44:55
    "%Y-%m-%d %H:%M:%S",       # 2026-02-28 10:29:30
    "%m/%d/%Y %H:%M:%S",       # 01/25/2026 06:45:26
]


def parse_timestamp(ts: str) -> pd.Timestamp | None:
    """Try every known format; return None if none match."""
    for fmt in TIMESTAMP_FORMATS:
        try:
            return pd.Timestamp(pd.to_datetime(ts, format=fmt))
        except (ValueError, TypeError):
            pass
    return None


def main() -> None:
    df = pd.read_csv(INPUT, dtype=str)

    # 1. Drop rows with any missing field
    df = df.dropna()
    df = df[df.apply(lambda r: all(str(v).strip() != "" for v in r), axis=1)]

    # 2. Normalise and validate event_type (case-insensitive, strip whitespace)
    df["event_type"] = df["event_type"].str.strip().str.lower()
    df = df[df["event_type"].isin(VALID_EVENT_TYPES)]

    # 3. Validate duration_seconds is a positive integer/float
    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")
    df = df.dropna(subset=["duration_seconds"])
    df = df[df["duration_seconds"] > 0]

    # 4. Parse and normalise timestamps
    df["timestamp"] = df["timestamp"].apply(parse_timestamp)
    df = df.dropna(subset=["timestamp"])
    df["timestamp"] = df["timestamp"].dt.strftime("%Y-%m-%dT%H:%M:%S")

    # 5. Restore duration_seconds as integer
    df["duration_seconds"] = df["duration_seconds"].astype(int)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"clean: {len(df)} rows written to {OUTPUT}")


if __name__ == "__main__":
    main()
