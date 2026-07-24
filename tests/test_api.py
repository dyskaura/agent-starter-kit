from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_demo_agent_calculator() -> None:
    response = client.post(
        "/api/v1/agent/run",
        json={"message": "请计算 (12 + 8) * 3", "session_id": "test"},
    )
    assert response.status_code == 200
    assert "60" in response.json()["answer"]
