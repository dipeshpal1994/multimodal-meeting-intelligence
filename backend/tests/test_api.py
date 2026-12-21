from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, headers={"x-api-key": "local-development-key"})


def test_health_endpoints() -> None:
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").status_code == 200


def test_protected_endpoint_requires_key() -> None:
    anonymous = TestClient(app)
    assert anonymous.post("/v1/meetings", json={}).status_code == 401


def test_meeting_analysis_extracts_decisions_and_actions() -> None:
    response = client.post(
        "/v1/meetings",
        json={
            "title": "Review",
            "transcript": "Alice: We decided to use PostgreSQL. Bob: I will prepare migration by Friday.",
        },
    )
    assert response.status_code == 202
    body = response.json()
    assert body["decisions"]
    assert body["action_items"]


def test_search_finds_indexed_meeting() -> None:
    client.post("/v1/meetings", json={"title": "Security", "transcript": "We reviewed encryption and access controls."})
    response = client.post("/v1/search", json={"query": "encryption"})
    assert response.json()["results"]
