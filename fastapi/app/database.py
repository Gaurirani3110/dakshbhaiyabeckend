"""SQLite connection, table creation, and admin seed user.

PostgreSQL users: read the setup notes at the top of app/models/user_model.py.
The SQL below is the SQLite version of the users table.
"""

import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from app.config import settings
from app.utils.security import hash_password

CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    created_at TEXT NOT NULL
)
"""


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def get_db():
    """FastAPI dependency: one database connection per request."""
    connection = _connect()
    try:
        yield connection
    finally:
        connection.close()


def init_db() -> None:
    if settings.database_path != ":memory:":
        Path(settings.database_path).parent.mkdir(parents=True, exist_ok=True)

    connection = _connect()
    try:
        connection.execute(CREATE_USERS_TABLE)

        existing = connection.execute(
            "SELECT id FROM users WHERE email = ?", (settings.admin_email,)
        ).fetchone()
        if existing is None:
            connection.execute(
                "INSERT INTO users (name, email, password_hash, role, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (
                    settings.admin_name,
                    settings.admin_email,
                    hash_password(settings.admin_password),
                    "admin",
                    datetime.now(timezone.utc).isoformat(),
                ),
            )
        connection.commit()
    finally:
        connection.close()


init_db()
