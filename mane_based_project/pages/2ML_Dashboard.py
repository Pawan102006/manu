import streamlit as st
import subprocess
import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt




st.set_page_config(page_title="ML Projects", layout="wide")
st.title("🤖 Machine Learning Dashboard")

st.markdown("### 🔍 Choose an ML Tool")
cols = st.columns(3)







if cols[0].button("📚 Predict Marks"):
    st.markdown("### Option 2: Upload Your Own CSV and Train a Model")

    uploaded_file = st.file_uploader("📂 Upload CSV file", type=["csv"])
    if uploaded_file:
        try:
            df = pd.read_csv(uploaded_file)
            st.write("🔍 Uploaded Data Preview:")
            st.dataframe(df.head())

            # Column selection
            columns = df.columns.tolist()
            target_col = st.selectbox("🎯 Select Target Column", columns)
            feature_cols = st.multiselect("🧮 Select Feature Columns", [col for col in columns if col != target_col])

            if target_col and feature_cols:
                if st.button("🚀 Train Model"):
                    X = df[feature_cols]
                    y = df[target_col]

                    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

                    model = LinearRegression()
                    modle = model.fit(X, y)
                    score = model.score(X_test, y_test)

                    st.success(f"✅ Model trained with {round(score*100, 2)}% accuracy (R² Score)")
                    if st.button("dump modle "):
                        
                        joblib.dump(modle, "new_model.model")
                        st.success("✅ model successfully! dumped")
                    # Plot prediction vs actual
                    y_pred = model.predict(X_test)
                    fig, ax = plt.subplots()
                    ax.scatter(y_test, y_pred)
                    ax.set_xlabel("Actual")
                    ax.set_ylabel("Predicted")
                    ax.set_title("📊 Actual vs Predicted")
                    st.pyplot(fig)

                    
        except Exception as e:
            st.error(f"⚠️ Error processing file: {e}")

if cols[1].button("🧠 Train Model"):
    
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


if cols[2].button("📤 Upload Model"):
    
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






























