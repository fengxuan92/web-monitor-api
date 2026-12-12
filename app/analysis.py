"""Uptime statistics computed from stored checks using pandas."""

import pandas as pd

from .storage import get_conn


def summary_report() -> dict:
    """Aggregate all recorded checks into an uptime summary."""
    conn = get_conn()
    try:
        df = pd.read_sql_query("SELECT * FROM checks", conn)
    finally:
        conn.close()

    if df.empty:
        return {"message": "No checks recorded yet. Call POST /check first."}

    total = len(df)
    ok_count = int(df["ok"].sum())

    response_times = df["response_time_ms"].dropna()
    avg_ms = round(float(response_times.mean()), 1) if not response_times.empty else None

    return {
        "total_checks": total,
        "successful": ok_count,
        "failed": total - ok_count,
        "uptime_percent": round(ok_count / total * 100, 2),
        "avg_response_ms": avg_ms,
        "sites_checked": int(df["url"].nunique()),
    }
