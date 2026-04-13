"""Database helper module."""
import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.environ.get('DB_PATH', 'app.db')


@contextmanager
def get_connection():
    """Get a database connection as a context manager."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def get_user(user_id: int) -> dict | None:
    """Fetch a user by ID using parameterized query."""
    with get_connection() as conn:
        cursor = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
