"""Auth dependencies (FastAPI version of middleware). Read README.md for the API contract."""

import jwt
from fastapi import Depends, Header, HTTPException
from psycopg import Connection

from app.config.database import get_db
from app.config import user_model
from app.fixed.security import decode_access_token


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Connection = Depends(get_db),
) -> dict:
    # TODO: require a Bearer token; decode_access_token and catch jwt.PyJWTError.
    # TODO: load the database user by payload["sub"]; raise 401 if invalid or missing.
    # TODO: return the current user.
    raise HTTPException(status_code=501, detail="Not implemented: get_current_user")


def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    # TODO: return current_user when role is admin; otherwise raise 403.
    raise HTTPException(status_code=501, detail="Not implemented: require_admin")

