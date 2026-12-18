"""Reads environment variables from fastapi/.env (if present) and the environment.

Tests set APP_ENV=test and provide their own values before importing the app,
so the local .env file is skipped during tests.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

if os.getenv("APP_ENV") != "test":
    load_dotenv(BASE_DIR / ".env")


def _to_int(value: str | None, fallback: int) -> int:
    try:
        return int(value) if value is not None else fallback
    except (TypeError, ValueError):
        return fallback


def _resolve_database_path(raw_path: str) -> str:
    if raw_path == ":memory:":
        return raw_path
    path = Path(raw_path)
    return str(path if path.is_absolute() else (BASE_DIR / path).resolve())


class Settings:
    def __init__(self) -> None:
        self.port = _to_int(os.getenv("PORT"), 8000)
        self.database_path = _resolve_database_path(os.getenv("DATABASE_PATH", "./data/app.db"))
        self.jwt_secret = os.getenv("JWT_SECRET", "dev-only-change-me")
        self.jwt_algorithm = "HS256"
        self.jwt_expires_in_seconds = _to_int(os.getenv("JWT_EXPIRES_IN_SECONDS"), 3600)
        self.admin_name = os.getenv("ADMIN_NAME", "Admin User").strip()
        self.admin_email = os.getenv("ADMIN_EMAIL", "admin@example.com").strip().lower()
        self.admin_password = os.getenv("ADMIN_PASSWORD", "Admin@12345")


settings = Settings()
