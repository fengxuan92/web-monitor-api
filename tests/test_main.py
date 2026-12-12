"""API tests (no real network requests required)."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "Web Monitor API"


def test_check_rejects_invalid_url():
    response = client.post("/check", json={"url": "not-a-valid-url"})
    assert response.status_code == 422


def test_report_endpoint_works():
    response = client.get("/report")
    assert response.status_code == 200
