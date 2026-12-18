"""Auth controllers. Read README.md for the API contract."""

from fastapi import HTTPException
from pymongo.collection import Collection

from app.config import user_model
from app.fixed.schemas import LoginRequest, RegisterRequest
from app.fixed.security import create_access_token, hash_password, verify_password
from app.views.user_view import present_user


def register(payload: RegisterRequest, db: Collection) -> dict:
    # TODO: read name/email/password from payload (ignore role)
    # TODO: validate input; if invalid raise HTTPException(status_code=422, detail="...")
    # TODO: if email exists (user_model.find_user_by_email) raise HTTPException(status_code=409, detail="...")
    # TODO: create user with hash_password + user_model.create_user(..., role="user")
    # return {"user": present_user(user)}

    raise HTTPException(status_code=501, detail="Not implemented: register")


def login(payload: LoginRequest, db: Collection) -> dict:
    # TODO: read email/password from payload
    # TODO: find user and check verify_password(password, user["password_hash"])
    # TODO: if missing/wrong raise HTTPException(status_code=401, detail="Invalid email or password")
    # return {"token": create_access_token(user), "user": present_user(user)}

    raise HTTPException(status_code=501, detail="Not implemented: login")


def me(current_user: dict) -> dict:
    # current_user comes from get_current_user dependency
    # return {"user": present_user(current_user)}

    raise HTTPException(status_code=501, detail="Not implemented: me")

