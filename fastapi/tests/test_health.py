# Test area: health
# This test passes from the start. It checks that the app starts and answers.


def test_health_returns_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
