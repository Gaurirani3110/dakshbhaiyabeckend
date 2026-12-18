"""Pytest setup for the FastAPI tests.

Every test run uses a fresh temporary SQLite database and fixed test settings.
The app is imported only after the environment variables are set.
"""

import os
import tempfile
from pathlib import Path

from tests.support import (
    DEFAULT_PASSWORD,
    TEST_ADMIN_EMAIL,
    TEST_ADMIN_NAME,
    TEST_ADMIN_PASSWORD,
    TEST_JWT_SECRET,
    unique_email,
)

os.environ["APP_ENV"] = "test"
os.environ["DATABASE_PATH"] = str(Path(tempfile.mkdtemp(prefix="ujjwalit-fastapi-tests-")) / "test.db")
os.environ["JWT_SECRET"] = TEST_JWT_SECRET
os.environ["JWT_EXPIRES_IN_SECONDS"] = "3600"
os.environ["ADMIN_NAME"] = TEST_ADMIN_NAME
os.environ["ADMIN_EMAIL"] = TEST_ADMIN_EMAIL
os.environ["ADMIN_PASSWORD"] = TEST_ADMIN_PASSWORD

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def register_user(client):
    """POST /api/auth/register. Returns (response, payload_that_was_sent)."""

    def _register(overrides: dict | None = None):
        payload = {
            "name": "Test User",
            "email": unique_email(),
            "password": DEFAULT_PASSWORD,
        }
        if overrides:
            payload.update(overrides)
        response = client.post("/api/auth/register", json=payload)
        return response, payload

    return _register


@pytest.fixture
def login_user(client):
    """POST /api/auth/login."""

    def _login(email, password):
        return client.post("/api/auth/login", json={"email": email, "password": password})

    return _login


@pytest.fixture
def create_user_and_login(register_user, login_user):
    """Register a normal user, log in, and return user, token, email, password."""

    def _create(overrides: dict | None = None):
        register_response, payload = register_user(overrides)
        assert register_response.status_code == 201, (
            f"Could not create a test user (register returned {register_response.status_code}): "
            f"{register_response.text}"
        )

        login_response = login_user(payload["email"], payload["password"])
        assert login_response.status_code == 200, (
            f"Could not log in the test user (login returned {login_response.status_code}): "
            f"{login_response.text}"
        )

        return {
            "user": register_response.json()["user"],
            "token": login_response.json()["token"],
            "email": payload["email"],
            "password": payload["password"],
        }

    return _create


@pytest.fixture
def admin_login(login_user):
    """Log in as the seeded admin user."""

    def _login():
        return login_user(TEST_ADMIN_EMAIL, TEST_ADMIN_PASSWORD)

    return _login
