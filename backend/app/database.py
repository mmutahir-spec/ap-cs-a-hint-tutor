import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "hint_tutor.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_connection() as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS sessions ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "question TEXT NOT NULL, code TEXT NOT NULL, hint TEXT NOT NULL, "
            "level INTEGER NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
        )
        connection.commit()

def save_session(question, code, hint, level):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO sessions (question, code, hint, level) VALUES (?, ?, ?, ?)",
            (question, code, hint, level)
        )
        connection.commit()
        return int(cursor.lastrowid)

def get_recent_sessions(limit=10):
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, question, hint, level, created_at FROM sessions "
            "ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
