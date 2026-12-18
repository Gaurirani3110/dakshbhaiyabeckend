# Test area: register
# Covers POST /api/auth/register.

import re
import sqlite3

from app.config import settings
from tests.support import DEFAULT_PASSWORD, unique_email

PUBLIC_USER_KEYS = {"created_at", "email", "id", "name", "role"}


def test_register_creates_user_and_returns_only_public_fields(client, register_user):
    response, payload = register_user({"name": "Asha Rao"})

    assert response.status_code == 201, response.text
    user = response.json().get("user")
    assert user is not None, "response body must contain a user object"
    assert isinstance(user["id"], int)
    assert user["name"] == "Asha Rao"
    assert user["email"] == payload["email"]
    assert user["role"] == "user"
    assert isinstance(user["created_at"], str) and user["created_at"]
    assert set(user.keys()) == PUBLIC_USER_KEYS
    assert payload["password"] not in response.text, "password must never be returned"


def test_register_trims_name_and_normalizes_email(register_user):
    raw_email = unique_email("Mixed.Case")
    response, _ = register_user(
        {
            "name": "  Asha Rao  ",
            "email": f"  {raw_email.upper()}  ",
        }
    )

    assert response.status_code == 201, response.text
    assert response.json()["user"]["name"] == "Asha Rao"
    assert response.json()["user"]["email"] == raw_email.lower()


def test_register_ignores_client_role(register_user):
    response, _ = register_user({"role": "admin"})

    assert response.status_code == 201, response.text
    assert response.json()["user"]["role"] == "user"


def test_register_rejects_duplicate_email_with_409(register_user):
    first, first_payload = register_user()
    assert first.status_code == 201, first.text

    second, _ = register_user({"email": f"  {first_payload['email'].upper()}  "})

    assert second.status_code == 409, second.text
    error = second.json().get("error")
    assert isinstance(error, str) and error


def test_register_rejects_invalid_input_with_422(register_user):
    valid = {
        "name": "Valid Name",
        "email": unique_email(),
        "password": DEFAULT_PASSWORD,
    }

    # None stands for a missing or non-string value here.
    cases = [
        ("missing name", {**valid, "name": None}),
        ("name too short after trim", {**valid, "name": " A "}),
        ("name too long", {**valid, "name": "A" * 81}),
        ("name is not a string", {**valid, "name": 12345}),
        ("missing email", {**valid, "email": None}),
        ("email has no @", {**valid, "email": "plain-address"}),
        ("email has no dot in the domain", {**valid, "email": "user@example"}),
        ("email has a space", {**valid, "email": "user name@example.com"}),
        ("missing password", {**valid, "password": None}),
        ("password shorter than 8 characters", {**valid, "password": "Short1!"}),
        ("password longer than 72 characters", {**valid, "password": "Aa1" + "x" * 70}),
        ("password is not a string", {**valid, "password": 12345678}),
    ]

    for label, body in cases:
        response, _ = register_user(body)
        assert response.status_code == 422, f"{label}: expected 422, got {response.status_code}"
        error = response.json().get("error")
        assert isinstance(error, str) and error, f"{label}: response needs an error string"


def test_register_stores_bcrypt_hash_never_plain_password(register_user):
    response, payload = register_user()
    assert response.status_code == 201, response.text

    connection = sqlite3.connect(settings.database_path)
    try:
        row = connection.execute(
            "SELECT password_hash, role FROM users WHERE email = ?", (payload["email"],)
        ).fetchone()
    finally:
        connection.close()

    assert row is not None, "user row must exist in the database"
    password_hash, role = row
    assert password_hash != payload["password"]
    assert re.match(r"^\$2[aby]\$", password_hash), "password_hash must be a bcrypt hash"
    assert role == "user"
