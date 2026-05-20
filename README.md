# Events Pipeline

A reproducible multi-stage data pipeline built with **DVC** and analysed with a **Marimo** notebook.

## Setup

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd events-pipeline

# 2. Install dependencies (requires uv)
uv sync

# 3. Reproduce the full pipeline
uv run dvc repro
```

`dvc repro` runs the three stages in order and writes outputs under `data/`:

| Stage | Input | Output |
|-------|-------|--------|
| `clean` | `data/raw/events.csv` | `data/clean/events.csv` |
| `transform` | `data/clean/events.csv` | `data/transformed/events.csv` |
| `features` | `data/transformed/events.csv` | `data/features/events.csv` |

## Pipeline stages

### clean
Drops rows with missing fields, invalid `event_type` values, or non-positive `duration_seconds`. Normalises `timestamp` to `YYYY-MM-DDTHH:MM:SS`.

Valid event types: `click`, `scroll`, `view`, `login`, `purchase`.

### transform
Adds a `date` column (`YYYY-MM-DD`) derived from `timestamp`.

### features
Adds `duration_minutes` (duration_seconds ÷ 60) and `weekday` (full day name). Row count is unchanged.

## Notebook

```bash
uv run marimo run notebooks/report.py
# or, for the interactive editor:
uv run marimo edit notebooks/report.py
```

The notebook loads `data/features/events.csv` and shows:
- Histogram of event durations
- Average duration by day of week
- Duration box-plots by event type
