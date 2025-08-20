import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import numpy as np
import pickle
from app.schemas import PatientVitals
import pickle

# Load trained model and scaler
with open("models/trained_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

with open("models/scaler.pkl", "rb") as scaler_file:
    scaler = pickle.load(scaler_file)


def predict_fall_risk(patient_data):
    """Predict fall risk based on patient vitals."""
    # Extract systolic and diastolic BP from the combined Blood_Pressure string
    systolic_bp = float(patient_data.Blood_Pressure.split('/')[0])  # Convert to float
    diastolic_bp = float(patient_data.Blood_Pressure.split('/')[1])  # Convert to float

    # Extract features in the same order as used during training
    input_features = np.array([[
        patient_data.BMI,  # BMI
        patient_data.Heart_Rate,  # Heart Rate (BPM)
        systolic_bp,  # Systolic BP
        diastolic_bp,  # Diastolic BP
        patient_data.Blood_Glucose,  # Blood Glucose (mg/dL)
        patient_data.Blood_Oxygen,  # Blood Oxygen (%)
        patient_data.Body_Temperature,  # Body Temperature (°C)
        patient_data.Gait_Speed  # Gait Speed (m/s)
    ]])

    # Normalize input using the saved scaler
    input_scaled = scaler.transform(input_features)

    # Predict fall risk probability
    fall_risk_prob = model.predict_proba(input_scaled)[:, 1][0]

    # Convert NumPy float to Python float and round to 2 decimal places
    fall_risk_prob = float(fall_risk_prob)  # Convert to Python float
    fall_risk_prob = round(fall_risk_prob * 100, 2)  # Convert to percentage and round

    return fall_risk_prob


# def train_model():
#     # Load the updated dataset
#     df = pd.read_csv('../data/sample.csv')
#
#     # Define features and target
#     features = ['BMI', 'Heart Rate (BPM)', 'Blood Pressure (mmHg)', 'Blood Glucose (mg/dL)', 'Blood Oxygen (%)',
#                 'Body Temperature (°C)', 'gait_speed']  # Include gait_speed
#     target = 'ECG Status'
#
#     X = df[features]
#     y = df[target]
#
#     # Split the data
#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
#
#     # Train the model
#     model = XGBClassifier()
#     model.fit(X_train, y_train)
#
#     # Save the updated model
#     with open('models/trained_model.pkl', 'wb') as f:
#         pickle.dump(model, f)
#
#     return model


def predict_ecg_status(bmi: float, heart_rate: int, blood_pressure: str, blood_glucose: int, blood_oxygen: int,
                       body_temperature: float, gait_speed: float):
    # Load the trained model
    with open('models/trained_model.pkl', 'rb') as f:
        model = pickle.load(f)

    # Make prediction
    prediction = model.predict(
        [[bmi, heart_rate, blood_pressure, blood_glucose, blood_oxygen, body_temperature, gait_speed]])
    return prediction[0]

