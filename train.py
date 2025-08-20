import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
import pickle

# Load dataset
data = pd.read_csv("data/Patient_Vitals.csv")

# Debug: Print column names
print("Columns in dataset:", data.columns)

# Debug: Print dataset head
print(data.head())

# Preprocess data
data['systolic_bp'] = data['Blood Pressure (mmHg)'].apply(lambda x: int(x.split('/')[0]))
data['diastolic_bp'] = data['Blood Pressure (mmHg)'].apply(lambda x: int(x.split('/')[1]))

# Features: BMI, heart rate, systolic BP, diastolic BP, blood glucose, blood oxygen, body temperature, gait speed
features = ["BMI", "Heart Rate (BPM)", "systolic_bp", "diastolic_bp", "Blood Glucose (mg/dL)", "Blood Oxygen (%)",
            "Body Temperature (°C)", "Gait Speed (m/s)"]
X = data[features]

# Target: Fall risk (0 = Low, 1 = High)
# For now, we'll generate a synthetic target based on some rules
data["fall_risk"] = (
    (data["Gait Speed (m/s)"] < 0.8) |  # Slow gait speed increases risk
    (data["Blood Oxygen (%)"] < 92) |   # Low blood oxygen increases risk
    (data["BMI"] > 30)                  # High BMI increases risk
).astype(int)

y = data["fall_risk"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Normalize data
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train XGBoost model
model = xgb.XGBClassifier(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
model.fit(X_train, y_train)

# Save model and scaler
with open("models/trained_model.pkl", "wb") as model_file:
    pickle.dump(model, model_file)

with open("models/scaler.pkl", "wb") as scaler_file:
    pickle.dump(scaler, scaler_file)