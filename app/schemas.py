from pydantic import BaseModel, model_validator
from typing import Union


class PatientVitals(BaseModel):
    Patient_ID: str
    Age: float
    BMI: float
    Heart_Rate: int
    Systolic_BP: float  # Systolic BP
    Diastolic_BP: float  # Diastolic BP
    Blood_Glucose: int
    Blood_Oxygen: int
    Body_Temperature: float
    ECG_Status: Union[str, None] = None  # ECG status (optional)
    Gait_Speed: float
    Blood_Pressure: str = None  # Combined blood pressure string (Systolic/Diastolic)

    @model_validator(mode='before')
    def combine_blood_pressure(cls, values):
        """Combine systolic and diastolic BP into one field."""
        if isinstance(values, dict):
            systolic_bp = values.get('Systolic_BP')
            diastolic_bp = values.get('Diastolic_BP')
        else:
            systolic_bp = values.Systolic_BP
            diastolic_bp = values.Diastolic_BP

        # Combine systolic and diastolic BP into a single string
        if systolic_bp is not None and diastolic_bp is not None:
            blood_pressure_str = f"{systolic_bp}/{diastolic_bp}"
            if isinstance(values, dict):
                values['Blood_Pressure'] = blood_pressure_str
            else:
                values.Blood_Pressure = blood_pressure_str

        return values


class PatientVitalsCreate(PatientVitals):
    pass


class PatientVitalsResponse(PatientVitals):
    class Config:
        from_attributes = True  # Ensures Pydantic works with ORM models
