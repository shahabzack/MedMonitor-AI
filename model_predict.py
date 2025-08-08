# model.py
import pandas as pd
import joblib

# Load trained model once
MODEL_PATH = "MODEL/LR_hypten_model.pkl"
model = joblib.load(MODEL_PATH)

FEATURES = [
    'Age', 'Systolic_BP', 'Diastolic_BP', 'Heart_Rate', 'Respiratory_Rate',
    'SpO2', 'Body_Temperature', 'Steps', 'Calories_Burned', 'Sleep_Hours',
    'Weight',
    'Systolic_BP_3d_avg', 'Systolic_BP_7d_avg', 'Systolic_BP_3d_std',
    'Diastolic_BP_3d_avg', 'Diastolic_BP_7d_avg',
    'Heart_Rate_lag_1', 'Heart_Rate_delta_1',
    'Medication_7d_rate', 'Day_of_Week', 'Is_Weekend','Gender'
]

def predict(df: pd.DataFrame) -> pd.Series:
    # Preprocessing: map Gender if needed
    if 'Gender' in df.columns:
        df['Gender'] = df['Gender'].map({'Male': 0, 'Female': 1})
    # Ensure columns match
    df_features = df[FEATURES]
    predictions = model.predict(df_features)
    return predictions
