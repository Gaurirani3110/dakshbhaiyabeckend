"""BASIC USER MODEL (MongoDB by default)
-------------------------------------------------------------------------------
This file is already complete. Controllers should call these functions instead
of writing database queries directly.

Database: MongoDB (MONGODB_URI / MONGODB_DB in .env.example). The local
collection is "users". Documents use these fields:
  id (int), name, email, password_hash, role ("user" | "admin"), created_at

Never send password_hash in an API response. Use app/views/user_view.py for output.
-------------------------------------------------------------------------------

OPTIONAL: POSTGRESQL (commented out in .env.example, only for later practice)

1. Install the driver:  cd fastapi && pip install "psycopg[binary]"
2. Uncomment DATABASE_URL in .env:
     DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
   (For a hosted database such as Render Postgres or Neon, copy the connection
   string from that dashboard. Hosted databases usually need sslmode=require.)
3. In app/config/database.py, replace the MongoDB collection with a psycopg connection:
     import os
     import psycopg
     from psycopg.rows import dict_row

     def get_db():
         with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as connection:
             yield connection
4. Create the table once (using psql, a migration, or an init function):
     CREATE TABLE IF NOT EXISTS users (
       id SERIAL PRIMARY KEY,
       name TEXT NOT NULL,
       email TEXT NOT NULL UNIQUE,
       password_hash TEXT NOT NULL,
       role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
     );
   Then seed the admin user the same way database.py does.
5. In this file, use db.execute(...) with %s placeholders. Keep the same
   public user shape and never return password_hash.

The provided tests use the local MongoDB test database set in tests/conftest.py.
If you switch the app to PostgreSQL, keep the tests pointing at MongoDB or
update tests/conftest.py yourself.
"""

from datetime import datetime, timezone

from pymongo.collection import Collection


def find_user_by_id(db: Collection, user_id: int) -> dict | None:
    return db.find_one({"id": int(user_id)})


def find_user_by_email(db: Collection, email: str) -> dict | None:
    return db.find_one({"email": email})


def create_user(
    db: Collection,
    *,
    name: str,
    email: str,
    password_hash: str,
    role: str = "user",
) -> dict:
    last_user = db.find().sort("id", -1).limit(1)
    last = next(last_user, None)
    user_id = int(last["id"]) + 1 if last else 1

    db.insert_one(
        {
            "id": user_id,
            "name": name,
            "email": email,
            "password_hash": password_hash,
            "role": role,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return find_user_by_id(db, user_id)


def list_users(db: Collection) -> list[dict]:
    return list(db.find({}).sort("id", 1))
