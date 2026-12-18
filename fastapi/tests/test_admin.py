# Test area: admin (authorization)
# Covers GET /api/admin/users and the role check.

import json

from tests.support import TEST_ADMIN_EMAIL, make_token

PUBLIC_USER_KEYS = {"created_at", "email", "id", "name", "role"}


def auth_header(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def test_admin_users_returns_401_without_token(client):
    response = client.get("/api/admin/users")

    assert response.status_code == 401
    error = response.json().get("error")
    assert isinstance(error, str) and error


def test_admin_users_returns_401_with_invalid_token(client):
    response = client.get("/api/admin/users", headers=auth_header("not-a-jwt"))

    assert response.status_code == 401
    error = response.json().get("error")
    assert isinstance(error, str) and error


def test_admin_users_returns_403_for_normal_user(client, create_user_and_login):
    session = create_user_and_login()

    response = client.get("/api/admin/users", headers=auth_header(session["token"]))

    assert response.status_code == 403
    error = response.json().get("error")
    assert isinstance(error, str) and error
    assert "users" not in response.json(), "a forbidden response must not include the user list"


def test_admin_users_returns_403_when_token_claims_admin_but_database_user_is_not_admin(
    client, create_user_and_login
):
    session = create_user_and_login()
    forged = make_token(
        subject=session["user"]["id"],
        role="admin",
        email=session["email"],
    )

    response = client.get("/api/admin/users", headers=auth_header(forged))

    assert response.status_code == 403


def test_admin_users_lists_every_user_sorted_by_id_without_password_fields(
    client, register_user, admin_login
):
    first, first_payload = register_user({"name": "First User"})
    second, second_payload = register_user({"name": "Second User"})
    assert first.status_code == 201, first.text
    assert second.status_code == 201, second.text

    admin_response = admin_login()
    assert admin_response.status_code == 200, admin_response.text
    admin = admin_response.json()
    assert admin["user"]["role"] == "admin"
    assert admin["user"]["email"] == TEST_ADMIN_EMAIL
    assert isinstance(admin["token"], str)

    response = client.get("/api/admin/users", headers=auth_header(admin["token"]))

    assert response.status_code == 200, response.text
    body = response.json()
    assert isinstance(body.get("users"), list), "response body must contain a users array"

    users = body["users"]
    emails = [user["email"] for user in users]
    assert TEST_ADMIN_EMAIL in emails, "admin must be in the list"
    assert first_payload["email"] in emails, "first registered user must be in the list"
    assert second_payload["email"] in emails, "second registered user must be in the list"

    ids = [user["id"] for user in users]
    assert ids == sorted(ids), "users must be sorted by id ascending"
    assert len(set(ids)) == len(ids), "each user must appear only once"

    for user in users:
        assert set(user.keys()) == PUBLIC_USER_KEYS

    assert "password" not in json.dumps(body), "response must not contain password fields"
