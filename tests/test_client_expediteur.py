import pytest
from fastapi.testclient import TestClient


def test_create_client_expediteur(client: TestClient):
    response = client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Boutique XYZ",
            "prenom": "Hassan",
            "email": "contact@boutique-xyz.ma",
            "telephone": "0520123456",
            "adresse": "15 Rue du Commerce, Casablanca"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nom"] == "Boutique XYZ"
    assert data["email"] == "contact@boutique-xyz.ma"
    assert data["type"] == "client_expediteur"
    assert "id" in data


def test_get_clients_expediteurs(client: TestClient):
    client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Entreprise A",
            "prenom": "Ali",
            "email": "ali@entreprise-a.ma",
            "telephone": "0520111111",
            "adresse": "100 Avenue Mohammed V"
        }
    )
    client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Entreprise B",
            "prenom": "Salma",
            "email": "salma@entreprise-b.ma",
            "telephone": "0520222222",
            "adresse": "200 Boulevard Hassan II"
        }
    )

    response = client.get("/clients-expediteurs/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_client_expediteur_by_id(client: TestClient):
    create_response = client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Société ABC",
            "prenom": "Rachid",
            "email": "rachid@societe-abc.ma",
            "telephone": "0520333333",
            "adresse": "50 Rue Oued Sebou"
        }
    )
    client_id = create_response.json()["id"]

    response = client.get(f"/clients-expediteurs/{client_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nom"] == "Société ABC"
    assert data["email"] == "rachid@societe-abc.ma"


def test_update_client_expediteur(client: TestClient):
    create_response = client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Magasin DEF",
            "prenom": "Nadia",
            "email": "nadia@magasin-def.ma",
            "telephone": "0520444444",
            "adresse": "75 Avenue Moulay Youssef"
        }
    )
    client_id = create_response.json()["id"]

    response = client.put(
        f"/clients-expediteurs/{client_id}",
        json={
            "nom": "Magasin DEF Plus",
            "prenom": "Nadia",
            "email": "nadia@magasin-def.ma",
            "telephone": "0520555555",
            "adresse": "75 Avenue Moulay Youssef"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["nom"] == "Magasin DEF Plus"
    assert data["telephone"] == "0520555555"


def test_delete_client_expediteur(client: TestClient):
    create_response = client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Commerce GHI",
            "prenom": "Youssef",
            "email": "youssef@commerce-ghi.ma",
            "telephone": "0520666666",
            "adresse": "120 Rue Prince Moulay Abdellah"
        }
    )
    client_id = create_response.json()["id"]

    response = client.delete(f"/clients-expediteurs/{client_id}")
    assert response.status_code == 204

    get_response = client.get(f"/clients-expediteurs/{client_id}")
    assert get_response.status_code == 404
