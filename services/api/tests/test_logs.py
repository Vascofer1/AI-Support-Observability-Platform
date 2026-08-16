def test_create_log_for_existing_service(client):
    service_response = client.post(
        "/services",
        json={"name": "orders-service"},
    )
    service_id = service_response.json()["id"]

    response = client.post(
        "/logs",
        json={
            "service_id": service_id,
            "level": "ERROR",
            "message": "Database connection timeout",
        },
    )

    assert response.status_code == 201
    log = response.json()
    assert log["service_id"] == service_id
    assert log["level"] == "ERROR"
    assert log["message"] == "Database connection timeout"


def test_create_log_for_unknown_service_returns_404(client):
    response = client.post(
        "/logs",
        json={
            "service_id": 999,
            "level": "ERROR",
            "message": "Unknown service",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found."
