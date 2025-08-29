import streamlit as st
import joblib
import numpy as np
import os

st.set_page_config(page_title="Predict with Uploaded Model", layout="wide")
st.title("📤 Upload Trained Model & Predict")

MODEL_PATH = "uploaded_model.model"

# Step 1: Upload Model
uploaded_file = st.file_uploader("Upload a trained `.model` file", type=["model"])
if uploaded_file:
    with open(MODEL_PATH, "wb") as f:
        f.write(uploaded_file.read())
    st.success("✅ Model uploaded successfully!")

# Step 2: Load the Model
model = None
if os.path.exists(MODEL_PATH):
    try:
        model = joblib.load(MODEL_PATH)
        st.success("Model loaded and ready for prediction!")
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")

# Step 3: Take Input and Predict
if model:
    try:
        st.markdown("### 🔢 Enter Input Values for Prediction")
        n_features = model.n_features_in_
        input_values = []

        for i in range(n_features):
            val = st.number_input(f"Feature {i+1}", value=0.0, key=f"input_{i}")
            input_values.append(val)

        if st.button("📈 Predict"):
            prediction = model.predict([input_values])[0]
            st.metric(label="🔮 Predicted Output", value=round(prediction, 2))
    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")

# Back to ML Dashboard
st.divider()
if st.button("🔙 Back to ML Dashboard"):
    st.switch_page("pages/2_🤖_ML_Dashboard.py")
