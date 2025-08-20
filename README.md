# Fall Prevention API

This API predicts the fall risk probability for patients based on their health vitals like heart rate, blood pressure, blood glucose, etc. The API uses a pre-trained XGBoost machine learning model to provide predictions.

## Endpoints

### POST /predict_fall_risk/
Predicts fall risk based on patient vitals.

**Request Body:**
```json
{
  "heart_rate": 85,
  "blood_pressure": "120/80",
  "blood_glucose": 90,
  "blood_oxygen": 98,
  "gait_speed": 1.3,
  "age": 70,
  "bmi": 24.5
}
