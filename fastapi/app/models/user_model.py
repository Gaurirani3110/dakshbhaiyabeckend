"""BASIC USER MODEL (SQLite by default)
-------------------------------------------------------------------------------
This file is already complete for SQLite. Controllers should call these
functions instead of writing SQL directly.

Returned user dict fields:
  id (int), name, email, password_hash, role ("user" | "admin"), created_at

Never send password_hash in an API response. Use app/views/user_view.py for output.
-------------------------------------------------------------------------------

IF YOU WANT TO USE POSTGRESQL INSTEAD OF SQLITE:

1. Install the driver:
     cd fastapi
     pip install "psycopg[binary]"

2. Add your connection string to fastapi/.env:
     DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
   (For a hosted database such as Render Postgres or Neon, copy the connection
   string from that dashboard. Hosted databases usually need sslmode=require.)

3. In app/database.py, replace get_db() with a PostgreSQL connection, for example:
     import os
     import psycopg
     from psycopg.rows import dict_row

     def get_db():
         with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as connection:
             yield connection

4. Create the table once (using psql, a migration, or init_db):
     CREATE TABLE IF NOT EXISTS users (
       id SERIAL PRIMARY KEY,
       name TEXT NOT NULL,
       email TEXT NOT NULL UNIQUE,
       password_hash TEXT NOT NULL,
       role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
     );
   Then seed the admin user the same way database.py does.

5. In this file, change the ? placeholders to %s. The INSERT already uses
   "RETURNING id", which works in PostgreSQL too.

Note: the provided tests use SQLite. If you switch the app to PostgreSQL,
keep SQLite for tests or update tests/conftest.py to use a test database.
"""

import sqlite3
from datetime import datetime, timezone


def _row_to_dict(row: sqlite3.Row | None) -> dict | None:
    return dict(row) if row is not None else None


def find_user_by_id(db: sqlite3.Connection, user_id: int) -> dict | None:
    row = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return _row_to_dict(row)


def find_user_by_email(db: sqlite3.Connection, email: str) -> dict | None:
    row = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    return _row_to_dict(row)


def create_user(
    db: sqlite3.Connection,
    *,
    name: str,
    email: str,
    password_hash: str,
    role: str = "user",
) -> dict:
    created_at = datetime.now(timezone.utc).isoformat()
    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash, role, created_at) "
        "VALUES (?, ?, ?, ?, ?) RETURNING id",
        (name, email, password_hash, role, created_at),
    )
    user_id = cursor.fetchone()["id"]
    db.commit()
    return find_user_by_id(db, user_id)


def list_users(db: sqlite3.Connection) -> list[dict]:
    rows = db.execute("SELECT * FROM users ORDER BY id ASC").fetchall()
    return [dict(row) for row in rows]
