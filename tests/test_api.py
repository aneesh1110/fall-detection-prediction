from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_predict():
    response = client.post(
        "/predict",
        json={"bmi": 28.5, "heart_rate": 72, "blood_pressure": "130/85", "blood_glucose": 110, "blood_oxygen": 96,
              "body_temperature": 36.8, "gait_speed": 1.2}
    )
    assert response.status_code == 200
    assert "ecg_status" in response.json()
