# Test area: login
# Covers POST /api/auth/login.

import jwt
import pytest

from tests.support import (
    DEFAULT_PASSWORD,
    TEST_JWT_SECRET,
    unique_email,
)


def test_login_returns_token_and_public_user(register_user, login_user):
    register_response, payload = register_user({"name": "Login User"})
    assert register_response.status_code == 201, register_response.text

    response = login_user(payload["email"], payload["password"])

    assert response.status_code == 200, response.text
    body = response.json()
    assert isinstance(body.get("token"), str)
    assert len(body["token"].split(".")) == 3, "token must be a JWT with three parts"
    assert body["user"] == register_response.json()["user"]
    assert payload["password"] not in response.text, "password must never be returned"


def test_login_accepts_email_with_different_case_and_spaces(register_user, login_user):
    register_response, payload = register_user()
    assert register_response.status_code == 201, register_response.text

    response = login_user(f"  {payload['email'].upper()}  ", payload["password"])

    assert response.status_code == 200, response.text
    assert isinstance(response.json().get("token"), str)


def test_login_rejects_wrong_password_and_unknown_email_with_same_401(register_user, login_user):
    register_response, payload = register_user()
    assert register_response.status_code == 201, register_response.text

    wrong_password = login_user(payload["email"], "WrongPassword1")
    unknown_email = login_user(unique_email("nobody"), DEFAULT_PASSWORD)

    for response in (wrong_password, unknown_email):
        assert response.status_code == 401, response.text
        error = response.json().get("error")
        assert isinstance(error, str) and error

    assert wrong_password.json()["error"] == unknown_email.json()["error"], (
        "both failures must use the same message so the API does not reveal which emails exist"
    )


def test_login_rejects_missing_or_wrong_type_fields_with_422(client, register_user):
    register_response, payload = register_user()
    assert register_response.status_code == 201, register_response.text
    email = payload["email"]
    password = payload["password"]

    cases = [
        {},
        {"email": email},
        {"password": password},
        {"email": None, "password": password},
        {"email": 123, "password": password},
    ]

    for body in cases:
        response = client.post("/api/auth/login", json=body)
        assert response.status_code == 422, f"expected 422 for {body}, got {response.status_code}"
        error = response.json().get("error")
        assert isinstance(error, str) and error


def test_login_token_is_hs256_jwt_with_user_claims_and_expiry(register_user, login_user):
    register_response, payload = register_user()
    assert register_response.status_code == 201, register_response.text
    user = register_response.json()["user"]

    response = login_user(payload["email"], payload["password"])
    assert response.status_code == 200, response.text

    decoded = jwt.decode(response.json()["token"], TEST_JWT_SECRET, algorithms=["HS256"])

    assert decoded["sub"] == str(user["id"])
    assert decoded["role"] == "user"
    assert decoded["email"] == payload["email"]
    assert isinstance(decoded["iat"], int)
    assert isinstance(decoded["exp"], int)
    lifetime = decoded["exp"] - decoded["iat"]
    assert 3500 <= lifetime <= 3700, f"expected about 3600 seconds lifetime, got {lifetime}"

    # A token signed with a different secret must not verify with the app secret.
    forged = jwt.encode(
        {"sub": str(user["id"]), "role": "user", "email": payload["email"], "exp": decoded["exp"]},
        "a-different-secret-that-is-long-enough-123",
        algorithm="HS256",
    )
    with pytest.raises(jwt.InvalidSignatureError):
        jwt.decode(forged, TEST_JWT_SECRET, algorithms=["HS256"])
