"""Auth controllers. Read README.md for the API contract."""

from fastapi import HTTPException
from psycopg import Connection

from app.config import user_model
from app.fixed.schemas import LoginRequest, RegisterRequest
from app.fixed.security import create_access_token, hash_password, verify_password
from app.views.user_view import present_user


def register(payload: RegisterRequest, db: Connection) -> dict:
    # TODO: normalize and validate name, email, and password; raise 422 if invalid.
    # TODO: check user_model.find_user_by_email(db, email); raise 409 if it exists.
    # TODO: create a normal user with hash_password and return its public view.
    raise HTTPException(status_code=501, detail="Not implemented: register")


def login(payload: LoginRequest, db: Connection) -> dict:
    # TODO: normalize the email, find the user, and check verify_password.
    # TODO: raise 401 for either unknown email or wrong password.
    # TODO: return a signed token and the public user view.
    raise HTTPException(status_code=501, detail="Not implemented: login")


def me(current_user: dict) -> dict:
    # TODO: return the public view of current_user.
    raise HTTPException(status_code=501, detail="Not implemented: me")

