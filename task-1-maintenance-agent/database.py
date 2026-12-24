import sqlite3
from pathlib import Path
from models import ComplaintRecord

DB_PATH = Path(__file__).resolve().parent / "database" / "maintenance.db"

def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                reason TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()

def insert_complaint(record: ComplaintRecord) -> int:
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            """
            INSERT INTO maintenance_complaints (complaint, category, priority, reason, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (record.complaint, record.category, record.priority, record.reason, record.created_at),
        )
        conn.commit()
        return int(cur.lastrowid)
