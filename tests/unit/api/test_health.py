from fastapi.testclient import TestClient

from code_rag.main import app


def test_health_check_returns_application_status() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200

    response_body = response.json()

    assert response_body["status"] == "ok"
    assert response_body["application"]
    assert response_body["version"] == "0.1.0"
    assert response_body["environment"] in {
        "local",
        "test",
        "production",
    }
