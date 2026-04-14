import streamlit as st
import numpy as np
import sys
import pandas as pd
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

from src.predict import predict_loan

st.title("Loan Risk Assessment System")

st.write("Enter applicant details:")

person_age = st.number_input("Age", value=30)
person_income = st.number_input("Income", value=50000)
person_home_ownership = st.selectbox("Home Ownership", ["RENT", "OWN", "MORTGAGE", "OTHER"])
person_emp_length = st.number_input("Employment Length", value=5.0)
loan_intent = st.selectbox("Loan Intent", ["EDUCATION", "MEDICAL", "VENTURE", "PERSONAL", "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"])
loan_grade = st.selectbox("Loan Grade", ["A", "B", "C", "D", "E", "F", "G"])
loan_amnt = st.number_input("Loan Amount", value=10000)
loan_int_rate = st.number_input("Interest Rate", value=10.0)
loan_percent_income = st.number_input("Loan Percent Income", value=0.2)
cb_person_default_on_file = st.selectbox("Default on File", ["N", "Y"])
cb_person_cred_hist_length = st.number_input("Credit History Length", value=5)

if st.button("Predict"):
    input_df = pd.DataFrame([{
        "person_age": person_age,
        "person_income": person_income,
        "person_home_ownership": person_home_ownership,
        "person_emp_length": person_emp_length,
        "loan_intent": loan_intent,
        "loan_grade": loan_grade,
        "loan_amnt": loan_amnt,
        "loan_int_rate": loan_int_rate,
        "loan_percent_income": loan_percent_income,
        "cb_person_default_on_file": cb_person_default_on_file,
        "cb_person_cred_hist_length": cb_person_cred_hist_length
    }])

    prediction, probability = predict_loan(input_df)

    if prediction == 1:
        st.error(f"High Risk | Risk Score: {probability:.2f}")
    else:
        st.success(f"Low Risk | Risk Score: {probability:.2f}")