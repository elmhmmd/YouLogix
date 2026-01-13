import pytest
from fastapi.testclient import TestClient


def test_create_livreur(client: TestClient):
    # First create a zone
    zone_response = client.post(
        "/zones/",
        json={"nom": "Casablanca", "codePostal": "20000"}
    )
    zone_id = zone_response.json()["id"]

    # Create livreur
    response = client.post(
        "/livreurs/",
        json={
            "nom": "Alami",
            "prenom": "Mohamed",
            "email": "m.alami@youlogix.ma",
            "telephone": "0612345678",
            "adresse": "123 Rue Mohammed V, Casablanca",
            "vehicule": "Moto Yamaha",
            "zoneAssignee_id": zone_id
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nom"] == "Alami"
    assert data["prenom"] == "Mohamed"
    assert data["email"] == "m.alami@youlogix.ma"
    assert data["vehicule"] == "Moto Yamaha"
    assert data["zoneAssignee_id"] == zone_id
    assert data["type"] == "livreur"
    assert "id" in data


def test_get_livreurs(client: TestClient):
    # Create two livreurs
    client.post(
        "/livreurs/",
        json={
            "nom": "Alami",
            "prenom": "Mohamed",
            "email": "m.alami@youlogix.ma",
            "telephone": "0612345678",
            "adresse": "123 Rue Mohammed V",
            "vehicule": "Moto"
        }
    )
    client.post(
        "/livreurs/",
        json={
            "nom": "Benali",
            "prenom": "Fatima",
            "email": "f.benali@youlogix.ma",
            "telephone": "0623456789",
            "adresse": "456 Avenue Hassan II",
            "vehicule": "Voiture"
        }
    )

    response = client.get("/livreurs/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_livreur_by_id(client: TestClient):
    create_response = client.post(
        "/livreurs/",
        json={
            "nom": "Chakir",
            "prenom": "Ahmed",
            "email": "a.chakir@youlogix.ma",
            "telephone": "0634567890",
            "adresse": "789 Boulevard Zerktouni",
            "vehicule": "Moto Honda"
        }
    )
    livreur_id = create_response.json()["id"]

    response = client.get(f"/livreurs/{livreur_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nom"] == "Chakir"
    assert data["email"] == "a.chakir@youlogix.ma"


def test_update_livreur(client: TestClient):
    # Create zone first
    zone_response = client.post(
        "/zones/",
        json={"nom": "Rabat", "codePostal": "10000"}
    )
    zone_id = zone_response.json()["id"]

    # Create livreur
    create_response = client.post(
        "/livreurs/",
        json={
            "nom": "Diouri",
            "prenom": "Sara",
            "email": "s.diouri@youlogix.ma",
            "telephone": "0645678901",
            "adresse": "321 Rue Allal Ben Abdellah",
            "vehicule": "Moto Suzuki"
        }
    )
    livreur_id = create_response.json()["id"]

    # Update livreur
    response = client.put(
        f"/livreurs/{livreur_id}",
        json={
            "nom": "Diouri",
            "prenom": "Sara",
            "email": "s.diouri@youlogix.ma",
            "telephone": "0645678901",
            "adresse": "321 Rue Allal Ben Abdellah",
            "vehicule": "Camionnette Toyota",
            "zoneAssignee_id": zone_id
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["vehicule"] == "Camionnette Toyota"
    assert data["zoneAssignee_id"] == zone_id


def test_delete_livreur(client: TestClient):
    create_response = client.post(
        "/livreurs/",
        json={
            "nom": "Ezzaki",
            "prenom": "Karim",
            "email": "k.ezzaki@youlogix.ma",
            "telephone": "0656789012",
            "adresse": "654 Avenue des FAR",
            "vehicule": "Scooter"
        }
    )
    livreur_id = create_response.json()["id"]

    response = client.delete(f"/livreurs/{livreur_id}")
    assert response.status_code == 204

    get_response = client.get(f"/livreurs/{livreur_id}")
    assert get_response.status_code == 404
