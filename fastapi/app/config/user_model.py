"""Small PostgreSQL user model used by the controllers."""

from psycopg import Connection


def find_user_by_id(db: Connection, user_id: int) -> dict | None:
    return db.execute("SELECT * FROM users WHERE id = %s", (int(user_id),)).fetchone()


def find_user_by_email(db: Connection, email: str) -> dict | None:
    return db.execute("SELECT * FROM users WHERE email = %s", (email,)).fetchone()


def create_user(
    db: Connection,
    *,
    name: str,
    email: str,
    password_hash: str,
    role: str = "user",
) -> dict:
    return db.execute(
        """INSERT INTO users (name, email, password_hash, role)
           VALUES (%s, %s, %s, %s) RETURNING *""",
        (name, email, password_hash, role),
    ).fetchone()


def list_users(db: Connection) -> list[dict]:
    return db.execute("SELECT * FROM users ORDER BY id ASC").fetchall()
