
from fastapi.testclient import TestClient

from src.main import create_app


def test_health_endpoint(tmp_path):

    app = create_app(
        database_path=tmp_path / "test.db"
    )

    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_audit_endpoint(tmp_path):

    app = create_app(
        database_path=tmp_path / "test.db"
    )

    client = TestClient(app)

    payload = {
        "transcript_id": "TEST-001",
        "turns": [
            {
                "turn_id": "T1",
                "speaker": "agent",
                "text": "Your investment has guaranteed returns."
            }
        ]
    }

    response = client.post("/audit", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "FLAGGED"
    assert result["violation_count"] > 0
    assert result["audit_id"]


def test_invalid_empty_turns(tmp_path):

    app = create_app(
        database_path=tmp_path / "test.db"
    )

    client = TestClient(app)

    response = client.post(
        "/audit",
        json={
            "transcript_id": "TEST-002",
            "turns": []
        }
    )

    assert response.status_code == 422


def test_audit_history(tmp_path):

    app = create_app(
        database_path=tmp_path / "test.db"
    )

    client = TestClient(app)

    payload = {
        "transcript_id": "TEST-003",
        "turns": [
            {
                "turn_id": "T1",
                "speaker": "agent",
                "text": "Hello. How can I help?"
            }
        ]
    }

    client.post("/audit", json=payload)

    response = client.get("/audits")

    assert response.status_code == 200
    assert len(response.json()["audits"]) == 1
