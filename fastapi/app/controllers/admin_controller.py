"""CONTROLLER LAYER (admin).

Stubs only. Replace the HTTPException(501) line with the real logic.
"""

import sqlite3

from fastapi import HTTPException

from app.models import user_model
from app.views.user_view import present_user_list


def list_users(db: sqlite3.Connection, current_admin: dict) -> dict:
    # Steps:
    # 1. The require_admin dependency has already checked that the caller is an admin.
    # 2. users = user_model.list_users(db)   (already sorted by id ascending)
    # 3. Return present_user_list(users).
    raise HTTPException(status_code=501, detail="Not implemented: list_users")
