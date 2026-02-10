# app.py

import streamlit as st
from risk_pipeline import generate_decision_support

st.set_page_config(page_title="Preventive Risk & Clinical Decision Support")

st.title("Preventive Risk & Clinical Decision Support")
st.caption("Early risk insights from routine health data")

st.header("Patient Information")

age = st.number_input("Age", min_value=1, max_value=120, value=35)
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=24.0)
hba1c = st.number_input("HbA1c Level", min_value=3.0, max_value=15.0, value=5.5)
glucose = st.number_input("Blood Glucose Level", min_value=50, max_value=300, value=110)

gender = st.selectbox("Gender", ["Male", "Female", "Other"])
smoking = st.selectbox("Smoking History", ["never", "former", "current"])
hypertension = st.selectbox("Hypertension", [0, 1])
heart_disease = st.selectbox("Heart Disease", [0, 1])

if st.button("Analyze Risk"):

    # 🔒 FINAL SCHEMA (DO NOT CHANGE KEYS)
    patient_data = {
        "age": age,
        "bmi": bmi,
        "hba1c": hba1c,
        "glucose": glucose,
        "smoking": smoking,
        "hypertension": hypertension,
        "heart_disease": heart_disease
    }

    result = generate_decision_support(patient_data)

    st.divider()
    st.header("Risk Summary")

    st.metric(
        label="Risk Probability",
        value=f"{result['risk_probability'] * 100:.1f}%"
    )

    st.subheader(f"Risk Level: {result['risk_level']}")

    st.subheader("Clinical View")
    st.write("Key Risk Contributors")
    st.json(result["contributors"])

    st.write("Suggested Next Tests")
    st.json(result["recommended_tests"])

    st.subheader("Patient View")
    st.write(
        "Some health indicators suggest monitoring and early preventive action "
        "may significantly reduce future risk."
    )

    st.write("Recommended Actions")
    st.json(result["recommended_actions"])
