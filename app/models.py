from sqlalchemy import Column, Float, String, Integer
from app.database import Base


class PatientVitals(Base):
    __tablename__ = "patient_vitals"

    BMI = Column(Float, nullable=True)
    Heart_Rate = Column(Integer, nullable=True)
    Blood_Pressure = Column(String(10), nullable=True)
    Blood_Glucose = Column(Integer, nullable=True)
    Blood_Oxygen = Column(Integer, nullable=True)
    Body_Temperature = Column(Float, nullable=True)
    ECG_Status = Column(String(50), nullable=True)
    Gait_Speed = Column(Float, nullable=True)
    Patient_ID = Column(String(10), primary_key=True)  # Primary key
    Age = Column(Float, nullable=True)
    Systolic_BP = Column(Float, nullable=True)
    Diastolic_BP = Column(Float, nullable=True)
