import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def setup_complete_data(client: TestClient):
    """Create complete test data with all entities"""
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
            "nom": "Shop ABC",
            "prenom": "Ali",
            "email": "ali@shop-abc.ma",
            "telephone": "0520111111",
            "adresse": "10 Rue Commerce"
        }
    )
    client_exp_id = client_exp_response.json()["id"]

    # Create destinataire
    dest_response = client.post(
        "/destinataires/",
        json={
            "nom": "Alami",
            "prenom": "Sara",
            "email": "sara@email.ma",
            "telephone": "0612345678",
            "adresse": "20 Avenue Mohammed V"
        }
    )
    dest_id = dest_response.json()["id"]

    # Create livreur
    livreur_response = client.post(
        "/livreurs/",
        json={
            "nom": "Benali",
            "prenom": "Karim",
            "email": "k.benali@youlogix.ma",
            "telephone": "0623456789",
            "adresse": "5 Rue Livreurs",
            "vehicule": "Moto",
            "zoneAssignee_id": zone_id
        }
    )
    livreur_id = livreur_response.json()["id"]

    # Create multiple colis for this client
    colis1_response = client.post(
        "/colis/",
        json={
            "description": "Colis 1 from Ali",
            "poids": 2.5,
            "villeDestination": "Rabat",
            "idClientExpediteur": client_exp_id,
            "idDestinataire": dest_id,
            "idZone": zone_id
        }
    )
    colis1_id = colis1_response.json()["id"]

    colis2_response = client.post(
        "/colis/",
        json={
            "description": "Colis 2 from Ali",
            "poids": 1.5,
            "villeDestination": "Casablanca",
            "idClientExpediteur": client_exp_id,
            "idDestinataire": dest_id,
            "idZone": zone_id
        }
    )
    colis2_id = colis2_response.json()["id"]

    # Assign one colis to livreur
    client.put(
        f"/colis/{colis1_id}/assign",
        json={"idLivreur": livreur_id}
    )

    return {
        "zone_id": zone_id,
        "client_exp_id": client_exp_id,
        "dest_id": dest_id,
        "livreur_id": livreur_id,
        "colis1_id": colis1_id,
        "colis2_id": colis2_id
    }


def test_get_client_expediteur_colis(client: TestClient, setup_complete_data):
    """Test getting all colis sent by a specific client"""
    response = client.get(f"/clients-expediteurs/{setup_complete_data['client_exp_id']}/colis")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(c["idClientExpediteur"] == setup_complete_data["client_exp_id"] for c in data)


def test_get_destinataire_colis(client: TestClient, setup_complete_data):
    """Test getting all colis destined for a specific recipient"""
    response = client.get(f"/destinataires/{setup_complete_data['dest_id']}/colis")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(c["idDestinataire"] == setup_complete_data["dest_id"] for c in data)


def test_get_livreur_colis(client: TestClient, setup_complete_data):
    """Test getting all colis assigned to a specific livreur"""
    response = client.get(f"/livreurs/{setup_complete_data['livreur_id']}/colis")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1  # Only one colis was assigned
    assert data[0]["idLivreur"] == setup_complete_data["livreur_id"]
    assert data[0]["id"] == setup_complete_data["colis1_id"]


def test_get_livreur_no_colis(client: TestClient, setup_complete_data):
    """Test getting colis for a livreur with no assignments"""
    # Create a new livreur with no assignments
    new_livreur = client.post(
        "/livreurs/",
        json={
            "nom": "New",
            "prenom": "Livreur",
            "email": "new.livreur@youlogix.ma",
            "telephone": "0634567890",
            "adresse": "15 Rue Test",
            "vehicule": "Voiture"
        }
    )
    new_livreur_id = new_livreur.json()["id"]

    response = client.get(f"/livreurs/{new_livreur_id}/colis")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 0


def test_client_colis_pagination(client: TestClient, setup_complete_data):
    """Test pagination for client colis"""
    response = client.get(f"/clients-expediteurs/{setup_complete_data['client_exp_id']}/colis?skip=0&limit=1")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
