# Loan Risk Prediction App

This project predicts the risk that a loan applicant will default, based on their financial and credit information. The idea is to give a lender a clear, data-backed risk score to support the approval decision instead of relying on gut feel.

It covers the whole path from raw data to a working app: cleaning and preparing the data, training and comparing models, and serving predictions through a Streamlit web app.

## What it does

- Predicts whether an applicant is likely to be approved or to default
- Gives a probability score, not just a yes or no, so the risk level is visible
- Lets you enter an applicant's details in a simple web app and see the result straight away

## Model

I tried logistic regression, random forest and XGBoost, and XGBoost performed best, so it is the final model. I evaluated the models on ROC-AUC, precision and recall, and paid particular attention to recall on high-risk applicants, since missing a risky applicant costs a lender more than a false alarm.

## What the data showed

- Credit history is the strongest single predictor of whether a loan is approved.
- A higher loan-to-income ratio goes along with a higher default risk.
- Applicants with an unstable employment history are riskier.

## Project layout

| Path | What it holds |
|------|---------------|
| `notebooks/loan_Approval.ipynb` | Exploration, feature work and model comparison |
| `src/preprocess.py` | Data cleaning and feature preparation |
| `src/train.py` | Model training |
| `src/predict.py` | Loads the saved model and scores new applicants |
| `model/model.pkl` | The trained model |
| `app/app.py` | The Streamlit app |

## Running it

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

## Built with

Python, pandas, NumPy, scikit-learn, XGBoost and Streamlit.
