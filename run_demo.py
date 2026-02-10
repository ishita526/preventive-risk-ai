from risk_pipeline import generate_decision_support

patient_data = {
    "age": 45,
    "hypertension": 1,
    "heart_disease": 0,
    "bmi": 32.5,
    "HbA1c_level": 7.1,
    "blood_glucose_level": 180,
    "gender": "Male",
    "smoking_history": "former"
}

result = generate_decision_support(patient_data)
print(result)
