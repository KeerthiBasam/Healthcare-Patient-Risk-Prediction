from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthcare API is running"}


def test_create_patient():
    payload = {
        "name": "John Doe",
        "age": 52,
        "pregnancies": 2,
        "glucose": 165,
        "blood_pressure": 88,
        "skin_thickness": 30,
        "insulin": 150,
        "bmi": 33.4,
        "diabetes_pedigree_function": 0.67
    }

    response = client.post("/patients", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "John Doe"
    assert "id" in data


def test_get_patients():
    response = client.get("/patients")
    assert response.status_code == 200
    assert isinstance(response.json(), list)