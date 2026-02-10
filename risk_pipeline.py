# risk_pipeline.py

def calculate_risk(data: dict):
    """
    Rule-based preventive risk scoring.
    Input keys MUST match exactly.
    """

    # --- Extract inputs safely ---
    age = float(data.get("age", 0))
    bmi = float(data.get("bmi", 0))
    hba1c = float(data.get("hba1c", 0))
    glucose = float(data.get("glucose", 0))
    smoking = data.get("smoking", "never")
    hypertension = int(data.get("hypertension", 0))
    heart_disease = int(data.get("heart_disease", 0))

    score = 0
    contributors = []

    # --- Risk rules ---
    if age >= 30:
        score += 5
        contributors.append("Age above 30")

    if bmi >= 23:
        score += 5
        contributors.append("BMI above healthy range")

    if hba1c >= 5.7:
        score += 20
        contributors.append("Elevated HbA1c")

    elif hba1c >= 5.5:
        score += 10
        contributors.append("Borderline HbA1c")

    if glucose >= 126:
        score += 20
        contributors.append("High blood glucose")

    elif glucose >= 100:
        score += 10
        contributors.append("Impaired fasting glucose")

    if smoking != "never":
        score += 5
        contributors.append("Smoking history")

    if hypertension == 1:
        score += 10
        contributors.append("Hypertension")

    if heart_disease == 1:
        score += 15
        contributors.append("Heart disease history")

    # --- Normalize score ---
    risk_probability = min(score / 100, 1.0)

    # --- Risk level ---
    if risk_probability < 0.25:
        level = "Low"
    elif risk_probability < 0.5:
        level = "Moderate"
    else:
        level = "High"

    # --- Recommendations ---
    tests = []
    actions = []

    if risk_probability >= 0.25:
        tests = [
            "Fasting Plasma Glucose",
            "HbA1c Confirmation Test",
            "Lipid Profile"
        ]
        actions = [
            "Schedule follow-up blood tests",
            "Increase daily physical activity",
            "Adopt a balanced low-sugar diet",
            "Consult a healthcare professional"
        ]

    return {
        "risk_probability": round(risk_probability, 3),
        "risk_level": level,
        "contributors": contributors,
        "recommended_tests": tests,
        "recommended_actions": actions
    }


def generate_decision_support(patient_data: dict):
    return calculate_risk(patient_data)
