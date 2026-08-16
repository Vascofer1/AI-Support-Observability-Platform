def test_create_and_list_service(client):
    response = client.post(
        "/services",
        json={
            "name": "orders-service",
            "description": "Handles orders.",
        },
    )

    assert response.status_code == 201
    created = response.json()
    assert created["name"] == "orders-service"
    assert created["id"] == 1

    response = client.get("/services")

    assert response.status_code == 200
    services = response.json()
    assert len(services) == 1
    assert services[0]["name"] == "orders-service"


def test_duplicate_service_name_returns_409(client):
    payload = {"name": "orders-service"}

    assert client.post("/services", json=payload).status_code == 201

    response = client.post("/services", json=payload)

    assert response.status_code == 409
