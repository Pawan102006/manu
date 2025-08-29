import streamlit as st
import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt



st.set_page_config(page_title="ML Projects", layout="wide")
st.title("🤖 ML Project Dashboard")
st.write("Currently available: Marks Prediction using Hours Studied")

# Load model
MODEL_PATH = "marks_predictor.model"

def load_model(path):
    if os.path.exists(path):
        return joblib.load(path)
    else:
        return None

model = load_model(MODEL_PATH)

if model:
    st.success("Model loaded successfully!")

    hrs = st.text_input("📚 Enter number of study hours:")
    if hrs:
        try:
            prediction = model.predict([[int(hrs)]])[0]
            st.metric(label="📈 Predicted Marks", value=f"{round(prediction, 2)} / 100")
        except Exception as e:
            st.error(f"Prediction error: {e}")
else:
    st.warning("⚠️ Model file not found. Please upload a valid `.model` file.")


if st.button("🔙 Back to ML Dashboard"):
    st.switch_page("pages/2_🤖_ML_Dashboard.py")
