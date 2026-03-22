from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_existing_patient():
    payload = {
        "name": "Jane Doe",
        "age": 48,
        "pregnancies": 1,
        "glucose": 155,
        "blood_pressure": 82,
        "skin_thickness": 28,
        "insulin": 140,
        "bmi": 31.2,
        "diabetes_pedigree_function": 0.45
    }

    create_response = client.post("/patients", json=payload)
    patient_id = create_response.json()["id"]

    predict_response = client.post(f"/predict/{patient_id}")
    assert predict_response.status_code == 200

    data = predict_response.json()
    assert data["patient_id"] == patient_id
    assert "prediction" in data
    assert "risk_level" in data
    assert "summary" in data