Overview

This project builds an end-to-end machine learning system to predict loan default risk based on applicant financial and credit information. The goal is to assist financial institutions in making data-driven lending decisions.

Features
Predict loan approval / default risk
Outputs probability score for risk assessment
Interactive web app built using Streamlit
End-to-end ML pipeline (data → model → deployment)

Model Details
Models tested: Logistic Regression, Random Forest, XGBoost
Final model: XGBoost
Evaluation metrics:
ROC-AUC
Precision / Recall
Achieved strong performance with improved recall for high-risk applicants

Key Insights
Credit history is the most significant factor in predicting loan approval
Higher loan-to-income ratio increases default risk
Applicants with unstable employment history show higher risk

Tech Stack
Python
Pandas, NumPy
Scikit-learn
XGBoost
Streamlit