import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def setup_colis_data(client: TestClient):
    """Create necessary entities for testing historique statut"""
    # Create zone
    zone_response = client.post(
        "/zones/",
        json={"nom": "Casablanca", "codePostal": "20000"}
    )
    zone_id = zone_response.json()["id"]

    # Create client expediteur
    client_exp_response = client.post(
        "/clients-expediteurs/",
        json={
            "nom": "Boutique XYZ",
            "prenom": "Ahmed",
            "email": "ahmed@boutique-xyz.ma",
            "telephone": "0520111111",
            "adresse": "10 Rue Commerce"
        }
    )
    client_exp_id = client_exp_response.json()["id"]

    # Create destinataire
    dest_response = client.post(
        "/destinataires/",
        json={
            "nom": "Benali",
            "prenom": "Fatima",
            "email": "f.benali@email.ma",
            "telephone": "0612345678",
            "adresse": "20 Avenue Hassan II"
        }
    )
    dest_id = dest_response.json()["id"]

    # Create livreur
    livreur_response = client.post(
        "/livreurs/",
        json={
            "nom": "Alami",
            "prenom": "Karim",
            "email": "k.alami@youlogix.ma",
            "telephone": "0623456789",
            "adresse": "5 Rue Livreurs",
            "vehicule": "Moto",
            "zoneAssignee_id": zone_id
        }
    )
    livreur_id = livreur_response.json()["id"]

    # Create colis
    colis_response = client.post(
        "/colis/",
        json={
            "description": "Colis test",
            "poids": 2.5,
            "villeDestination": "Casablanca",
            "idClientExpediteur": client_exp_id,
            "idDestinataire": dest_id,
            "idZone": zone_id
        }
    )
    colis_id = colis_response.json()["id"]

    return {
        "colis_id": colis_id,
        "livreur_id": livreur_id
    }


def test_create_historique_statut(client: TestClient, setup_colis_data):
    response = client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "ancienStatut": "créé",
            "nouveauStatut": "collecté",
            "idLivreur": setup_colis_data["livreur_id"]
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["idColis"] == setup_colis_data["colis_id"]
    assert data["ancienStatut"] == "créé"
    assert data["nouveauStatut"] == "collecté"
    assert data["idLivreur"] == setup_colis_data["livreur_id"]
    assert "timestamp" in data
    assert "id" in data


def test_create_historique_statut_first_status(client: TestClient, setup_colis_data):
    """Test creating first historique without ancien statut"""
    response = client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "nouveauStatut": "créé"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["ancienStatut"] is None
    assert data["nouveauStatut"] == "créé"


def test_get_all_historiques(client: TestClient, setup_colis_data):
    # Create two historiques
    client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "nouveauStatut": "créé"
        }
    )
    client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "ancienStatut": "créé",
            "nouveauStatut": "collecté",
            "idLivreur": setup_colis_data["livreur_id"]
        }
    )

    response = client.get("/historique-statuts/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_historique_by_id(client: TestClient, setup_colis_data):
    create_response = client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "ancienStatut": "créé",
            "nouveauStatut": "en transit",
            "idLivreur": setup_colis_data["livreur_id"]
        }
    )
    historique_id = create_response.json()["id"]

    response = client.get(f"/historique-statuts/{historique_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nouveauStatut"] == "en transit"


def test_get_historique_by_colis(client: TestClient, setup_colis_data):
    # Create multiple historiques for the same colis
    client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "nouveauStatut": "créé"
        }
    )
    client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "ancienStatut": "créé",
            "nouveauStatut": "collecté"
        }
    )
    client.post(
        "/historique-statuts/",
        json={
            "idColis": setup_colis_data["colis_id"],
            "ancienStatut": "collecté",
            "nouveauStatut": "en transit"
        }
    )

    response = client.get(f"/historique-statuts/colis/{setup_colis_data['colis_id']}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    # Verify it's ordered by timestamp desc (most recent first)
    assert data[0]["nouveauStatut"] == "en transit"
    assert data[1]["nouveauStatut"] == "collecté"
    assert data[2]["nouveauStatut"] == "créé"
