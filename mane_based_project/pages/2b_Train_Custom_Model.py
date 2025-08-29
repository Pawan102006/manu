
import streamlit as st
import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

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

if st.button("🔙 Back to ML Dashboard"):
    st.switch_page("pages/2_🤖_ML_Dashboard.py")