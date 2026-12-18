"""Authentication and authorization dependencies (FastAPI's version of middleware).

Stubs only. Replace the HTTPException(501) lines with the real logic.
"""

from fastapi import Depends, Header, HTTPException
from pymongo.collection import Collection

from app.database import get_db
from app.models import user_model
from app.utils.security import decode_access_token


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Collection = Depends(get_db),
) -> dict:
    # Steps:
    # 1. Read the Authorization header. It must look like "Bearer <token>"
    #    with a non-empty token. If it is missing or malformed, raise 401.
    # 2. Call decode_access_token(token) inside try/except. Catch jwt.PyJWTError
    #    (import jwt). On any error, raise 401.
    # 3. Read payload["sub"] as the user id (it is a string). Convert it to int.
    # 4. user = user_model.find_user_by_id(db, user_id)
    #    If the user does not exist, raise 401.
    # 5. Return the database user row (a dict). FastAPI passes it to the route.
    #
    # Important: return the user from the database, not data from the token.
    # The role check must use the current database role.
    raise HTTPException(status_code=501, detail="Not implemented: get_current_user")


def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    # Steps:
    # 1. This runs after get_current_user, so current_user is a database user row.
    # 2. If current_user["role"] == "admin", return current_user.
    # 3. Otherwise raise HTTPException(status_code=403, detail="Admin access required").
    raise HTTPException(status_code=501, detail="Not implemented: require_admin")
