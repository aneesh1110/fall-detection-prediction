from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy.future import select

from app.database import get_db
from app.models import PatientVitals as PatientVitalsModel
from app.schemas import PatientVitalsCreate, PatientVitalsResponse, PatientVitals
from app.services import predict_ecg_status, predict_fall_risk

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Fall Prevention API is running!"}


@app.post("/add_patient", response_model=PatientVitalsResponse)
def add_patient(patient: PatientVitalsCreate, db: Session = Depends(get_db)):
    """Add a patient's vitals to the database."""
    # Split the blood_pressure string into systolic and diastolic values
    systolic_bp, diastolic_bp = map(float, patient.Blood_Pressure.split("/"))

    new_patient = PatientVitalsModel(
        Patient_ID=patient.Patient_ID,
        Heart_Rate=patient.Heart_Rate,
        Systolic_BP=systolic_bp,
        Diastolic_BP=diastolic_bp,
        Blood_Glucose=patient.Blood_Glucose,
        Blood_Oxygen=patient.Blood_Oxygen,
        Body_Temperature=patient.Body_Temperature,
        Gait_Speed=patient.Gait_Speed,
        Age=patient.Age,
        BMI=patient.BMI,
        ECG_Status=patient.ECG_Status,
        Blood_Pressure=patient.Blood_Pressure,  # Store the combined blood pressure string
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    return new_patient


@app.get("/patients", response_model=list[PatientVitalsResponse])
def get_patients(db: Session = Depends(get_db)):
    """Retrieve all patient vitals from the database."""
    result = db.execute(select(PatientVitalsModel))
    return result.scalars().all()


@app.post("/predict-fall-risk/")
def predict_fall_risk_endpoint(patient_data: PatientVitals):
    """Predict the fall risk probability."""
    risk_probability = predict_fall_risk(patient_data)
    return {"patient_id": patient_data.Patient_ID, "fall_risk_probability": risk_probability}


@app.post("/predict")
def predict(patient_data: PatientVitals):
    """Predict the ECG status based on vitals."""
    prediction = predict_ecg_status(patient_data)
    return {"ecg_status": prediction}
