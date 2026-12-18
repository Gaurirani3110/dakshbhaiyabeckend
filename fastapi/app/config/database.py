"""PostgreSQL connection and starter admin account."""

import psycopg
from psycopg.rows import dict_row

from app.config.config import settings
from app.fixed.security import hash_password


def get_db():
    """Yield one PostgreSQL connection for a request."""
    with psycopg.connect(settings.database_url, row_factory=dict_row) as connection:
        yield connection


def init_db() -> None:
    """Create the users table and add the configured admin if missing."""
    with psycopg.connect(settings.database_url, row_factory=dict_row) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS users (
                id BIGSERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
                created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            )"""
        )
        connection.execute(
            """INSERT INTO users (name, email, password_hash, role)
               VALUES (%s, %s, %s, 'admin') ON CONFLICT (email) DO NOTHING""",
            (settings.admin_name, settings.admin_email, hash_password(settings.admin_password)),
        )
