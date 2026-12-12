"""SQLite persistence for website check results."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "checks.db"


def get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            status_code INTEGER,
            ok INTEGER,
            response_time_ms INTEGER,
            checked_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def save_check(result: dict) -> None:
    """Persist a single check result."""
    conn = get_conn()
    try:
        conn.execute(
            """
            INSERT INTO checks (url, status_code, ok, response_time_ms, checked_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                result["url"],
                result.get("status_code"),
                1 if result.get("ok") else 0,
                result.get("response_time_ms"),
                result["checked_at"],
            ),
        )
        conn.commit()
    finally:
        conn.close()


def get_recent(limit: int = 10) -> list[dict]:
    """Return the most recent checks, newest first."""
    conn = get_conn()
    try:
        rows = conn.execute(
            "SELECT * FROM checks ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
