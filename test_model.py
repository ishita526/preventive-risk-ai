import joblib
import pandas as pd

# Load model
model = joblib.load("risk_model.pkl")

# Base patient data
raw_input = {
    "age": 45,
    "hypertension": 1,
    "heart_disease": 0,
    "bmi": 32.5,
    "HbA1c_level": 7.1,
    "blood_glucose_level": 180,
    "gender": "Male",
    "smoking_history": "former"
}

# Convert to DataFrame
df = pd.DataFrame([raw_input])

# One-hot encode
df = pd.get_dummies(df)

# Align with model features
df = df.reindex(columns=model.feature_names_in_, fill_value=0)

# Predict probability
probability = model.predict_proba(df)[0][1]

print("Diabetes Risk Probability:", round(probability, 2))
