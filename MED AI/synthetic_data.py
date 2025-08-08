import pandas as pd
import numpy as np

np.random.seed(42)

n_patients = 100
days = 30

# Patient static info
patient_ids = [f"PID_{i:03d}" for i in range(1, n_patients + 1)]
ages = np.random.randint(30, 80, n_patients)
genders = np.random.choice(["Male", "Female"], n_patients)

# All patients have Hypertension condition only
condition_types = ["Hypertension"] * n_patients

data = []

for pid, age, gender, cond in zip(patient_ids, ages, genders, condition_types):
    # Base vitals (no diabetes glucose values)
    base_hr = np.random.normal(75, 8)
    base_sbp = np.random.normal(135, 10)
    base_dbp = np.random.normal(85, 8)
    base_rr = np.random.normal(18, 2)
    base_spo2 = np.random.normal(97, 1)
    base_temp = np.random.normal(36.7, 0.3)
    base_steps = np.random.randint(2000, 10000)
    base_calories = np.random.randint(1800, 3000)
    base_sleep = np.random.uniform(5, 8)
    base_weight = np.random.normal(70, 15)
    
    for day in range(days):
        date = pd.Timestamp.today().normalize() - pd.Timedelta(days=days - day - 1)
        
        # Daily variation
        hr = base_hr + np.random.normal(0, 5)
        sbp = base_sbp + np.random.normal(0, 7)
        dbp = base_dbp + np.random.normal(0, 5)
        rr = base_rr + np.random.normal(0, 1)
        spo2 = base_spo2 + np.random.normal(0, 0.5)
        temp = base_temp + np.random.normal(0, 0.2)
        steps = max(0, base_steps + np.random.randint(-2000, 2000))
        calories = base_calories + np.random.randint(-300, 300)
        sleep = np.clip(base_sleep + np.random.normal(0, 1), 3, 10)
        glucose = np.nan  # no glucose monitoring for hypertension only patients
        weight = base_weight + np.random.normal(0, 0.3)
        
        # Medication taken? 85% chance yes
        medication = np.random.choice([1, 0], p=[0.85, 0.15])
        
        # Define alert_flag based on thresholds (simple rule for demo)
        alert_flag = 0
        if (sbp > 140) or (dbp > 90) or (hr > 100):
            alert_flag = 1
        
        data.append([
            pid, age, gender, cond, date, round(hr,1), round(sbp,1), round(dbp,1),
            round(rr,1), round(spo2,1), round(temp,2), steps, calories, round(sleep,2),
            np.nan, round(weight,1), medication, alert_flag
        ])

columns = [
    "Patient_ID", "Age", "Gender", "Condition_Type", "Date",
    "Heart_Rate", "Systolic_BP", "Diastolic_BP", "Respiratory_Rate", "SpO2",
    "Body_Temperature", "Steps", "Calories_Burned", "Sleep_Hours",
    "Blood_Glucose", "Weight", "Medication_Taken", "Alert_Flag",
]

df_hypertension = pd.DataFrame(data, columns=columns)

# Save to CSV
df_hypertension.to_csv("hypertension_only_timeseries.csv", index=False)

print("Synthetic hypertension-only dataset generated: hypertension_only_timeseries.csv")
