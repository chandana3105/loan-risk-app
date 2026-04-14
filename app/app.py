import streamlit as st
import numpy as np
import sys
from pathlib import Path

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

from src.predict import predict_loan

st.title("Loan Risk Assessment System")