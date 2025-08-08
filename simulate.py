import pandas as pd
import numpy as np
from datetime import datetime
import random

# Fixed patient list
BASE_PATIENTS = [
    {'Patient_ID': f'P-{1000+i}', 'Age': random.randint(30, 70), 'Gender': random.choice(['Male', 'Female'])}
    for i in range(10)
]

def generate_simulated_data(alert_probability=0.15):
    """Generate realistic patient data with occasional alerts
    
    Parameters:
    alert_probability (float): Probability (0-1) that a patient will show alert symptoms
    """
    data = []
    
    for patient in BASE_PATIENTS:
        # Base normal values
        base_systolic = np.random.normal(130, 10)
        base_diastolic = np.random.normal(85, 8)
        base_hr = np.random.randint(60, 90)
        
        # Decide if this patient will have an alert this time
        has_alert = random.random() < alert_probability
        
        if has_alert:
            # Generate realistic alert patterns (not extreme values immediately)
            alert_severity = random.uniform(0.5, 1.5)  # Mild to moderate alerts
            
            systolic = base_systolic + 30 * alert_severity + random.uniform(0, 10)
            diastolic = base_diastolic + 15 * alert_severity + random.uniform(0, 5)
            hr = base_hr + 20 * alert_severity + random.randint(5, 15)
            spo2 = 90 - 5 * alert_severity - random.uniform(0, 3)
            temp = 98.6 + 1.5 * alert_severity + random.uniform(0, 0.5)
            
            # Make recent trends show deterioration
            systolic_3d_avg = base_systolic + 20 * alert_severity
            systolic_7d_avg = base_systolic + 10 * alert_severity
            
            # Reduced medication adherence
            med_rate = max(0.2, 0.7 - 0.3 * alert_severity)
        else:
            # Normal healthy values
            systolic = np.random.normal(base_systolic, 8)
            diastolic = np.random.normal(base_diastolic, 6)
            hr = np.random.normal(base_hr, 5)
            spo2 = np.random.uniform(96, 100)
            temp = np.random.normal(98.6, 0.5)
            
            # Stable trends
            systolic_3d_avg = base_systolic + random.uniform(-5, 5)
            systolic_7d_avg = base_systolic + random.uniform(-3, 3)
            
            # Good medication adherence
            med_rate = np.random.uniform(0.7, 1.0)
        
        entry = {
            'Patient_ID': patient['Patient_ID'],
            'Age': patient['Age'],
            'Gender': patient['Gender'],
            'Systolic_BP': systolic,
            'Diastolic_BP': diastolic,
            'Heart_Rate': hr,
            'Respiratory_Rate': np.random.randint(12, 20),
            'SpO2': spo2,
            'Body_Temperature': temp,
            'Steps': np.random.randint(500, 10000),
            'Calories_Burned': np.random.randint(1500, 3000),
            'Sleep_Hours': np.random.uniform(4, 9),
            'Weight': np.random.uniform(50, 100),
            'Systolic_BP_3d_avg': systolic_3d_avg,
            'Systolic_BP_7d_avg': systolic_7d_avg,
            'Systolic_BP_3d_std': np.random.uniform(3, 10),
            'Diastolic_BP_3d_avg': diastolic + random.uniform(-5, 5),
            'Diastolic_BP_7d_avg': diastolic + random.uniform(-3, 3),
            'Heart_Rate_lag_1': hr + random.uniform(-5, 5),
            'Heart_Rate_delta_1': random.uniform(-3, 3),
            'Medication_7d_rate': med_rate,
            'Day_of_Week': datetime.now().weekday(),
            'Is_Weekend': 1 if datetime.now().weekday() >= 5 else 0,
            'Alert_Flag': 1 if has_alert else 0  # Mark if this is an alert
        }
        data.append(entry)
    
    return pd.DataFrame(data)

# Example usage:
# Generate data - about 10% chance of alerts per patient per refresh
patient_data = generate_simulated_data(alert_probability=0.10)