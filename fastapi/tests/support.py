"""Shared constants and token helper for tests. Do not edit to make tests pass."""

import time
import uuid

import jwt

DEFAULT_PASSWORD = "Passw0rd!"

TEST_JWT_SECRET = "test-secret-key-at-least-32-characters-long"
TEST_ADMIN_NAME = "Admin User"
TEST_ADMIN_EMAIL = "admin@example.com"
TEST_ADMIN_PASSWORD = "Admin@12345"


def unique_email(prefix: str = "user") -> str:
    return f"{prefix}.{uuid.uuid4().hex}@example.com"


def make_token(
    subject: str | int = "1",
    role: str = "user",
    email: str = "user@example.com",
    expires_in_seconds: int = 3600,
    secret: str = TEST_JWT_SECRET,
) -> str:
    """Create a JWT for tests that need a forged, expired, or missing-user token."""
    now = int(time.time())
    payload = {
        "sub": str(subject),
        "role": role,
        "email": email,
        "iat": now - 5,
        "exp": now + expires_in_seconds,
    }
    return jwt.encode(payload, secret, algorithm="HS256")
