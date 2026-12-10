
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "monitoring.db"


def create_database():

    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website_name TEXT NOT NULL,
            url TEXT NOT NULL,
            checked_at TEXT NOT NULL,
            status_code INTEGER,
            response_time_ms REAL,
            status TEXT NOT NULL,
            error_message TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_record(record):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO checks (
            website_name,
            url,
            checked_at,
            status_code,
            response_time_ms,
            status,
            error_message
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        record["website_name"],
        record["url"],
        record["checked_at"],
        record["status_code"],
        record["response_time_ms"],
        record["status"],
        record["error_message"]
    ))

    conn.commit()
    conn.close()
