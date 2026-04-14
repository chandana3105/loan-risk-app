import pickle
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT_DIR / "model" / "model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict_loan(data):
    prediction = model.predict([data])[0]
    probability = model.predict_proba([data])[0][1]
    return prediction, probability