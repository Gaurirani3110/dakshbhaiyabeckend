"""Admin controller. Read README.md for the API contract."""

from fastapi import HTTPException
from pymongo.collection import Collection

from app.models import user_model
from app.views.user_view import present_user_list


def list_users(db: Collection, current_admin: dict) -> dict:
    # TODO: users = user_model.list_users(db)
    # return present_user_list(users)

    raise HTTPException(status_code=501, detail="Not implemented: list_users")

