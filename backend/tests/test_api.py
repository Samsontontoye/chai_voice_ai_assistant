from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"

    assert data["application"] == "CHAI Voice"


def test_operational_intent():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": (
                "Which facilities have low "
                "malaria test kit stock?"
            ),
            "session_id": "test-session",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["intent"] == "operational"

    assert data["status"] == "not_implemented"


def test_clinical_intent():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": (
                "What should I do about "
                "pregnancy bleeding?"
            )
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["intent"] == "clinical"

    assert data["status"] == "not_implemented"


def test_empty_message_rejected():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": ""
        },
    )

    assert response.status_code == 422


def test_unknown_intent():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": "Hello there"
        },
    )

    assert response.status_code == 200

    assert response.json()["intent"] == "unknown"