from core.runtime_paths import get_app_root

import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = get_app_root() / "memory" / "shiva_memory.db"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_database():

    with closing(sqlite3.connect(DB_PATH)) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE NOT NULL,
                value TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


def save_memory(key, value):

    with closing(sqlite3.connect(DB_PATH)) as conn:

        conn.execute("""
            INSERT INTO memories (key, value)
            VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET
                value = excluded.value
        """, (key.lower().strip(), value))

        conn.commit()

    return "Memory saved successfully."


def recall_memory(key):

    with closing(sqlite3.connect(DB_PATH)) as conn:

        result = conn.execute("""
            SELECT value FROM memories
            WHERE key = ?
        """, (key.lower().strip(),)).fetchone()

    return result[0] if result else "Memory not found."


def get_all_memories():

    with closing(sqlite3.connect(DB_PATH)) as conn:

        return conn.execute("""
            SELECT key, value FROM memories
            ORDER BY id
        """).fetchall()


def delete_memory(key):

    with closing(sqlite3.connect(DB_PATH)) as conn:

        cursor = conn.execute("""
            DELETE FROM memories
            WHERE key = ?
        """, (key.lower().strip(),))

        conn.commit()

        if cursor.rowcount:
            return "Memory deleted successfully."

    return "Memory not found."


def save_conversation(question, answer):

    with closing(sqlite3.connect(DB_PATH)) as conn:

        conn.execute("""
            INSERT INTO conversations (question, answer)
            VALUES (?, ?)
        """, (question, answer))

        conn.commit()


def get_chat_history(limit=20):

    with closing(sqlite3.connect(DB_PATH)) as conn:

        return conn.execute("""
            SELECT question, answer, created_at
            FROM conversations
            ORDER BY id DESC
            LIMIT ?
        """, (max(1, min(int(limit), 100)),)).fetchall()


if __name__ == "__main__":

    create_database()

    print("SHIVA AI Memory System Started")
    print("Database Created Successfully")
    print("Database Location:", DB_PATH)
    print("Memory System Ready")
