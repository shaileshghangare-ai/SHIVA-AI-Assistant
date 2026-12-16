from core.runtime_paths import get_app_root
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta

DB_PATH = get_app_root() / "reminders" / "reminders.db"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_database():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reminders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                reminder_time TEXT NOT NULL,
                status TEXT DEFAULT 'Pending'
            )
        """)


def add_reminder(task, reminder_time):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            INSERT INTO reminders (task, reminder_time)
            VALUES (?, ?)
        """, (
            task,
            reminder_time.isoformat(timespec="seconds")
        ))

        return cursor.lastrowid


def get_reminders():
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute("""
            SELECT id, task, reminder_time, status
            FROM reminders
            ORDER BY reminder_time
        """).fetchall()


def cancel_reminder(reminder_id):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            UPDATE reminders
            SET status = 'Cancelled'
            WHERE id = ? AND status = 'Pending'
        """, (reminder_id,))

        return cursor.rowcount > 0


def complete_reminder(reminder_id):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            UPDATE reminders
            SET status = 'Completed'
            WHERE id = ? AND status = 'Pending'
        """, (reminder_id,))

        return cursor.rowcount > 0


create_database()


if __name__ == "__main__":
    print("SHIVA AI Reminder Database Ready")