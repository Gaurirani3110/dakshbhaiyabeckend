# Test area: me (authentication)
# Covers GET /api/auth/me and the Bearer token check.

from tests.support import make_token


def auth_header(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def test_me_returns_current_user_for_valid_token(client, create_user_and_login):
    session = create_user_and_login({"name": "Me User"})

    response = client.get("/api/auth/me", headers=auth_header(session["token"]))

    assert response.status_code == 200, response.text
    assert response.json() == {
        "user": {
            "id": session["user"]["id"],
            "name": session["user"]["name"],
            "email": session["user"]["email"],
            "role": "user",
            "created_at": session["user"]["created_at"],
        }
    }
    assert "password" not in response.text, "response must not contain a password field"


def test_me_returns_401_without_authorization_header(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401
    error = response.json().get("error")
    assert isinstance(error, str) and error


def test_me_returns_401_for_malformed_authorization_header(client):
    for header in ("Token abc.def.ghi", "Basic dXNlcjpwYXNz", "Bearer"):
        response = client.get("/api/auth/me", headers={"Authorization": header})
        assert response.status_code == 401, f"expected 401 for header '{header}', got {response.status_code}"
        error = response.json().get("error")
        assert isinstance(error, str) and error


def test_me_returns_401_for_token_that_is_not_a_jwt(client):
    response = client.get("/api/auth/me", headers=auth_header("not-a-jwt"))

    assert response.status_code == 401
    error = response.json().get("error")
    assert isinstance(error, str) and error


def test_me_returns_401_for_token_signed_with_wrong_secret(client, create_user_and_login):
    session = create_user_and_login()
    forged = make_token(
        subject=session["user"]["id"],
        email=session["email"],
        secret="wrong-secret-for-this-test-at-least-32-chars",
    )

    response = client.get("/api/auth/me", headers=auth_header(forged))

    assert response.status_code == 401


def test_me_returns_401_for_expired_token(client, create_user_and_login):
    session = create_user_and_login()
    expired = make_token(
        subject=session["user"]["id"],
        email=session["email"],
        expires_in_seconds=-60,
    )

    response = client.get("/api/auth/me", headers=auth_header(expired))

    assert response.status_code == 401


def test_me_returns_401_for_valid_token_whose_user_does_not_exist(client):
    ghost = make_token(subject=999999, role="user", email="ghost@example.com")

    response = client.get("/api/auth/me", headers=auth_header(ghost))

    assert response.status_code == 401


def test_me_returns_401_for_tampered_token(client, create_user_and_login):
    token = create_user_and_login()["token"]

    response = client.get("/api/auth/me", headers=auth_header(token + "x"))

    assert response.status_code == 401
