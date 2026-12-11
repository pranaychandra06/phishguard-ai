
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent / "phishguard.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                prediction TEXT NOT NULL,
                risk_score REAL NOT NULL,
                scanned_at TEXT NOT NULL
            )
        """)


def save_scan(url, prediction, risk_score):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO scans
            (url, prediction, risk_score, scanned_at)
            VALUES (?, ?, ?, ?)
        """, (
            url,
            prediction,
            risk_score,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))


def get_history():
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute("""
            SELECT url, prediction, risk_score, scanned_at
            FROM scans
            ORDER BY id DESC
        """).fetchall()


def clear_history():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM scans")
