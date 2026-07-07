from fastapi.testclient import TestClient

from backend.app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_generate_tests():
    response = client.post(
        "/api/v1/requirements/generate",
        json={"text": "User can log in with valid credentials.", "title": "Login"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "test_suite" in data
    assert len(data["test_suite"]["test_cases"]) >= 1
