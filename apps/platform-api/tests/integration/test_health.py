from fastapi.testclient import TestClient
from platform_api.bootstrap import create_application


def test_health_endpoint_returns_successful_response() -> None:
    application = create_application()
    client = TestClient(application)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "platform-api",
    }


def test_openapi_documentation_is_available() -> None:
    application = create_application()
    client = TestClient(application)

    response = client.get("/openapi.json")

    assert response.status_code == 200

    document = response.json()

    assert document["info"]["title"] == "Agent Platform API"
    assert document["info"]["version"] == "0.1.1"
    assert "/health" in document["paths"]
