import pandas as pd
import numpy as np

# Load the existing dataset
df = pd.read_csv('../data/Patient_data.csv')

# Generate synthetic data
synthetic_data = {
    'Patient ID': [f"P{str(i).zfill(3)}" for i in range(1, 101)],  # Generate Patient IDs (P001, P002, ..., P100)
    'Age': np.random.randint(18, 80, size=100),  # Random ages between 18 and 80
    'BMI': np.random.uniform(25, 35, size=100),
    'Heart Rate (BPM)': np.random.randint(60, 100, size=100),
    'Systolic_BP': np.random.randint(110, 160, size=100),  # Random systolic BP values
    'Diastolic_BP': np.random.randint(70, 110, size=100),  # Random diastolic BP values
    'Blood Pressure (mmHg)': [f"{np.random.randint(110, 160)}/{np.random.randint(70, 110)}" for _ in range(100)],
    'Blood Glucose (mg/dL)': np.random.randint(90, 250, size=100),
    'Blood Oxygen (%)': np.random.randint(90, 100, size=100),
    'Body Temperature (°C)': np.random.uniform(36.5, 37.5, size=100),
    'ECG Status': np.random.choice(['Normal', 'Mild Arrhythmia', 'Atrial Fibrillation', 'Ventricular Tachycardia', 'Bradycardia'], size=100),
    'Gait Speed (m/s)': np.random.uniform(0.8, 1.5, size=100)
}

# Create a DataFrame for synthetic data
synthetic_df = pd.DataFrame(synthetic_data)

# Round BMI, Body Temperature, and Gait Speed to 1 decimal place
synthetic_df['BMI'] = synthetic_df['BMI'].round(1)
synthetic_df['Body Temperature (°C)'] = synthetic_df['Body Temperature (°C)'].round(1)
synthetic_df['Gait Speed (m/s)'] = synthetic_df['Gait Speed (m/s)'].round(1)

# Append synthetic data to the existing dataset
updated_df = pd.concat([df, synthetic_df], ignore_index=True)

# Save the updated dataset
updated_df.to_csv('../data/Patient_data.csv', index=False)