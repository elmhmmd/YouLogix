import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def setup_data(client: TestClient):
    """Create necessary related entities for testing colis"""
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
            "nom": "Boutique ABC",
            "prenom": "Hassan",
            "email": "hassan@boutique-abc.ma",
            "telephone": "0520123456",
            "adresse": "15 Rue du Commerce"
        }
    )
    client_exp_id = client_exp_response.json()["id"]

    # Create destinataire
    dest_response = client.post(
        "/destinataires/",
        json={
            "nom": "Alami",
            "prenom": "Sara",
            "email": "sara.alami@email.ma",
            "telephone": "0612345678",
            "adresse": "25 Avenue Mohammed V"
        }
    )
    dest_id = dest_response.json()["id"]

    # Create livreur
    livreur_response = client.post(
        "/livreurs/",
        json={
            "nom": "Benali",
            "prenom": "Youssef",
            "email": "y.benali@youlogix.ma",
            "telephone": "0623456789",
            "adresse": "10 Rue des Livreurs",
            "vehicule": "Moto Yamaha",
            "zoneAssignee_id": zone_id
        }
    )
    livreur_id = livreur_response.json()["id"]

    return {
        "zone_id": zone_id,
        "client_exp_id": client_exp_id,
        "dest_id": dest_id,
        "livreur_id": livreur_id
    }


def test_create_colis(client: TestClient, setup_data):
    response = client.post(
        "/colis/",
        json={
            "description": "Colis contenant des livres",
            "poids": 2.5,
            "villeDestination": "Casablanca",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == "Colis contenant des livres"
    assert data["poids"] == 2.5
    assert data["statut"] == "créé"
    assert data["idLivreur"] is None
    assert "id" in data


def test_get_all_colis(client: TestClient, setup_data):
    # Create two colis
    client.post(
        "/colis/",
        json={
            "description": "Colis 1",
            "poids": 1.5,
            "villeDestination": "Casablanca",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    client.post(
        "/colis/",
        json={
            "description": "Colis 2",
            "poids": 3.0,
            "villeDestination": "Rabat",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )

    response = client.get("/colis/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_colis_by_id(client: TestClient, setup_data):
    create_response = client.post(
        "/colis/",
        json={
            "description": "Colis test",
            "poids": 5.0,
            "villeDestination": "Marrakech",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    colis_id = create_response.json()["id"]

    response = client.get(f"/colis/{colis_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["description"] == "Colis test"
    assert data["poids"] == 5.0


def test_update_colis(client: TestClient, setup_data):
    create_response = client.post(
        "/colis/",
        json={
            "description": "Colis original",
            "poids": 2.0,
            "villeDestination": "Fes",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    colis_id = create_response.json()["id"]

    response = client.put(
        f"/colis/{colis_id}",
        json={
            "description": "Colis modifié",
            "poids": 3.5
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["description"] == "Colis modifié"
    assert data["poids"] == 3.5


def test_assign_colis_to_livreur(client: TestClient, setup_data):
    create_response = client.post(
        "/colis/",
        json={
            "description": "Colis à assigner",
            "poids": 1.0,
            "villeDestination": "Tanger",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    colis_id = create_response.json()["id"]

    response = client.put(
        f"/colis/{colis_id}/assign",
        json={"idLivreur": setup_data["livreur_id"]}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["idLivreur"] == setup_data["livreur_id"]


def test_filter_colis_by_statut(client: TestClient, setup_data):
    # Create colis
    create_response = client.post(
        "/colis/",
        json={
            "description": "Colis à filtrer",
            "poids": 2.0,
            "villeDestination": "Casablanca",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    colis_id = create_response.json()["id"]

    # Filter by statut "créé"
    response = client.get("/colis/?statut=créé")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert all(c["statut"] == "créé" for c in data)


def test_delete_colis(client: TestClient, setup_data):
    create_response = client.post(
        "/colis/",
        json={
            "description": "Colis à supprimer",
            "poids": 1.5,
            "villeDestination": "Agadir",
            "idClientExpediteur": setup_data["client_exp_id"],
            "idDestinataire": setup_data["dest_id"],
            "idZone": setup_data["zone_id"]
        }
    )
    colis_id = create_response.json()["id"]

    response = client.delete(f"/colis/{colis_id}")
    assert response.status_code == 204

    get_response = client.get(f"/colis/{colis_id}")
    assert get_response.status_code == 404
