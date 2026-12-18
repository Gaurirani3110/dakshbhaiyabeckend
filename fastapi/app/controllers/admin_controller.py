"""Admin controller. Read README.md for the API contract."""

from fastapi import HTTPException
from psycopg import Connection

from app.config import user_model
from app.views.user_view import present_user_list


def list_users(db: Connection, current_admin: dict) -> dict:
    # TODO: load user_model.list_users(db) and return the public user list.
    raise HTTPException(status_code=501, detail="Not implemented: list_users")

