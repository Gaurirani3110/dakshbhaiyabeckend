"""Auth dependencies (FastAPI version of middleware). Read README.md for the API contract."""

import jwt
from fastapi import Depends, Header, HTTPException
from pymongo.collection import Collection

from app.config.database import get_db
from app.config import user_model
from app.fixed.security import decode_access_token


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Collection = Depends(get_db),
) -> dict:
    # TODO: read Authorization header ("Bearer <token>")
    # TODO: decode token with decode_access_token(token) (catch jwt.PyJWTError)
    # TODO: load user with user_model.find_user_by_id(db, int(payload["sub"]))
    # TODO: if missing/invalid raise HTTPException(status_code=401, detail="...")
    # return user

    raise HTTPException(status_code=501, detail="Not implemented: get_current_user")


def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    # TODO: if current_user["role"] == "admin" return current_user
    # TODO: otherwise raise HTTPException(status_code=403, detail="Admin access required")

    raise HTTPException(status_code=501, detail="Not implemented: require_admin")

