"""Password and JWT helpers. These are already complete.

Use them in your controllers and auth dependencies:

    hash_password("Passw0rd!")              -> bcrypt hash string
    verify_password("Passw0rd!", stored)    -> True or False
    create_access_token(user_dict)          -> HS256 JWT string
    decode_access_token(token)              -> payload dict, or raises jwt.PyJWTError
"""

from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.config.config import settings

SALT_ROUNDS = 10


def hash_password(plain_password: str) -> str:
    hashed = bcrypt.hashpw(plain_password.encode("utf-8"), bcrypt.gensalt(rounds=SALT_ROUNDS))
    return hashed.decode("utf-8")


def verify_password(plain_password: str, password_hash: str | None) -> bool:
    if not password_hash:
        return False
    try:
        return bcrypt.checkpw(plain_password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def create_access_token(user: dict) -> str:
    """Create a token for a user row.

    Payload:
      sub   -> user id as a string (JWT standard)
      role  -> role at login time (the admin check must still read the database)
      email -> email at login time
      iat   -> issued-at time
      exp   -> expiry time
    """
    now = datetime.now(timezone.utc)
    payload = {
        "sub": str(user["id"]),
        "role": user["role"],
        "email": user["email"],
        "iat": now,
        "exp": now + timedelta(seconds=settings.jwt_expires_in_seconds),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> dict:
    """Return the payload if the token is valid. Raises jwt.PyJWTError otherwise."""
    return jwt.decode(
        token,
        settings.jwt_secret,
        algorithms=[settings.jwt_algorithm],
        options={"require": ["sub", "exp", "iat"]},
    )
