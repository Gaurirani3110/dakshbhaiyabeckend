"""CONTROLLER LAYER (auth).

Stubs only. Replace the HTTPException(501) lines with the real logic.

Read the API contract in README.md before you start. The tests in
tests/test_register.py, tests/test_login.py, and tests/test_me.py show the
exact behavior that is expected.
"""

from fastapi import HTTPException
from pymongo.collection import Collection

from app.models import user_model
from app.models.user import LoginRequest, RegisterRequest
from app.utils.security import create_access_token, hash_password, verify_password
from app.views.user_view import present_user


def register(payload: RegisterRequest, db: Collection) -> dict:
    # Steps:
    # 1. Read name, email, password from payload. Ignore payload.role.
    # 2. Trim name and email, lowercase email. Do not trim the password.
    # 3. Validate. If a rule fails, raise HTTPException(status_code=422, detail="..."):
    #      name: 2 to 80 characters after trim
    #      email: simple format like name@example.com, at most 254 characters
    #      password: 8 to 72 characters
    # 4. If user_model.find_user_by_email(db, email) already exists, raise 409.
    # 5. Create the user with a hashed password:
    #      user_model.create_user(db, name=name, email=email,
    #                             password_hash=hash_password(password), role="user")
    # 6. Return {"user": present_user(user)}. The route sends status 201.
    raise HTTPException(status_code=501, detail="Not implemented: register")


def login(payload: LoginRequest, db: Collection) -> dict:
    # Steps:
    # 1. Read email and password from payload.
    # 2. Trim and lowercase the email. Do not trim the password.
    # 3. If the email is empty or the password is empty, raise 422.
    # 4. user = user_model.find_user_by_email(db, email)
    # 5. If user is None or verify_password(password, user["password_hash"]) is False,
    #    raise HTTPException(status_code=401, detail="Invalid email or password").
    #    Use the SAME message in both cases.
    # 6. Return {"token": create_access_token(user), "user": present_user(user)}.
    raise HTTPException(status_code=501, detail="Not implemented: login")


def me(current_user: dict) -> dict:
    # Steps:
    # 1. The get_current_user dependency loads the database user row for you.
    # 2. Return {"user": present_user(current_user)}.
    raise HTTPException(status_code=501, detail="Not implemented: me")
