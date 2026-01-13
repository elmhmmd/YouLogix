import pytest
from fastapi.testclient import TestClient


def test_create_zone(client: TestClient):
    response = client.post(
        "/zones/",
        json={"nom": "Casablanca", "codePostal": "20000"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nom"] == "Casablanca"
    assert data["codePostal"] == "20000"
    assert "id" in data


def test_get_zones(client: TestClient):
    # Create zones first
    client.post("/zones/", json={"nom": "Casablanca", "codePostal": "20000"})
    client.post("/zones/", json={"nom": "Rabat", "codePostal": "10000"})

    # Get all zones
    response = client.get("/zones/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["nom"] == "Casablanca"
    assert data[1]["nom"] == "Rabat"


def test_get_zone_by_id(client: TestClient):
    # Create a zone
    create_response = client.post(
        "/zones/",
        json={"nom": "Marrakech", "codePostal": "40000"}
    )
    zone_id = create_response.json()["id"]

    # Get the zone by ID
    response = client.get(f"/zones/{zone_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nom"] == "Marrakech"
    assert data["codePostal"] == "40000"


def test_get_zone_not_found(client: TestClient):
    response = client.get("/zones/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Zone not found"


def test_update_zone(client: TestClient):
    # Create a zone
    create_response = client.post(
        "/zones/",
        json={"nom": "Fes", "codePostal": "30000"}
    )
    zone_id = create_response.json()["id"]

    # Update the zone
    response = client.put(
        f"/zones/{zone_id}",
        json={"nom": "Fes Centre", "codePostal": "30100"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["nom"] == "Fes Centre"
    assert data["codePostal"] == "30100"
    assert data["id"] == zone_id


def test_update_zone_not_found(client: TestClient):
    response = client.put(
        "/zones/999",
        json={"nom": "Test", "codePostal": "00000"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Zone not found"


def test_delete_zone(client: TestClient):
    # Create a zone
    create_response = client.post(
        "/zones/",
        json={"nom": "Tanger", "codePostal": "90000"}
    )
    zone_id = create_response.json()["id"]

    # Delete the zone
    response = client.delete(f"/zones/{zone_id}")
    assert response.status_code == 204

    # Verify it's deleted
    get_response = client.get(f"/zones/{zone_id}")
    assert get_response.status_code == 404


def test_delete_zone_not_found(client: TestClient):
    response = client.delete("/zones/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Zone not found"
