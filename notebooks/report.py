import marimo

__generated_with = "0.13.6"
app = marimo.App(width="medium", title="Events Pipeline Report")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import altair as alt
    from pathlib import Path
    return Path, alt, mo, pd


@app.cell
def _(Path, mo, pd):
    DATA_PATH = Path("data/features/events.csv")

    if not DATA_PATH.exists():
        mo.stop(True, mo.callout(
            mo.md(f"**File not found:** `{DATA_PATH}`\n\nRun `dvc repro` first."),
            kind="danger",
        ))

    df = pd.read_csv(DATA_PATH, parse_dates=["timestamp", "date"])
    mo.md(f"Loaded **{len(df):,} events** from `{DATA_PATH}`")
    return DATA_PATH, df


@app.cell
def _(df, mo):
    mo.md(f"""
    ## Dataset overview

    | Metric | Value |
    |--------|-------|
    | Rows | {len(df):,} |
    | Unique users | {df['user_id'].nunique():,} |
    | Date range | {df['date'].min().date()} → {df['date'].max().date()} |
    | Event types | {', '.join(sorted(df['event_type'].unique()))} |
    | Avg duration | {df['duration_minutes'].mean():.2f} min |
    | Max duration | {df['duration_minutes'].max():.2f} min |
    """)
    return


@app.cell
def _(alt, df, mo):
    hist = (
        alt.Chart(df, title="Distribution of Event Durations")
        .mark_bar(color="#4C8BF5", opacity=0.85)
        .encode(
            alt.X(
                "duration_minutes:Q",
                bin=alt.Bin(maxbins=40),
                title="Duration (minutes)",
            ),
            alt.Y("count():Q", title="Number of events"),
            tooltip=[
                alt.Tooltip("duration_minutes:Q", bin=alt.Bin(maxbins=40), title="Duration bin (min)"),
                alt.Tooltip("count():Q", title="Count"),
            ],
        )
        .properties(width=620, height=340)
    )

    mo.ui.altair_chart(hist)
    return (hist,)


@app.cell
def _(alt, df, mo):
    WEEKDAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    by_day = (
        alt.Chart(df, title="Average Duration by Day of Week")
        .mark_bar(color="#34A853", opacity=0.85)
        .encode(
            alt.X("weekday:N", sort=WEEKDAY_ORDER, title="Day of week"),
            alt.Y("mean(duration_minutes):Q", title="Mean duration (min)"),
            tooltip=[
                alt.Tooltip("weekday:N", title="Day"),
                alt.Tooltip("mean(duration_minutes):Q", title="Avg duration (min)", format=".2f"),
                alt.Tooltip("count():Q", title="Event count"),
            ],
        )
        .properties(width=500, height=300)
    )

    mo.ui.altair_chart(by_day)
    return WEEKDAY_ORDER, by_day


@app.cell
def _(alt, df, mo):
    by_type = (
        alt.Chart(df, title="Duration Distribution by Event Type")
        .mark_boxplot(extent="min-max")
        .encode(
            alt.X("event_type:N", title="Event type"),
            alt.Y("duration_minutes:Q", title="Duration (minutes)"),
            alt.Color("event_type:N", legend=None),
        )
        .properties(width=500, height=300)
    )

    mo.ui.altair_chart(by_type)
    return (by_type,)


if __name__ == "__main__":
    app.run()
