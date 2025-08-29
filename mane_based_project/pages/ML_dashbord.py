import streamlit as st

st.set_page_config(page_title="ML Projects", layout="wide")
st.title("🤖 Machine Learning Dashboard")

st.markdown("### 🔍 Choose an ML Tool")
cols = st.columns(2)

if cols[0].button("📚 Predict Marks (Pretrained Model)"):
    st.switch_page("pages/2a_Marks_Predictor.py")

if cols[1].button("🧠 Train Your Own Model"):
    st.switch_page("pages/2b_Train_Custom_Model.py")