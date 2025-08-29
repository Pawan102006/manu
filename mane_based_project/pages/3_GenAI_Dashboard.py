import streamlit as st
from openai import OpenAI
import os
import datetime

st.set_page_config(page_title="Gen AI Web Coder", layout="wide")
st.title("🧠 Gen AI — Web Page Generator")
st.write("Generate modern webpages using a prompt and Gemini 2.5 Flash.")

# Load Gemini/OpenAI client

client = OpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

# Prompt Input
user_prompt = st.text_input("💬 Describe your webpage (e.g., 'A landing page for a fitness app')")

if user_prompt and st.button("🚀 Generate Webpage"):
    with st.spinner("Generating..."):
        msg = [
            {"role": "system", "content": """You are a professional front-end web developer.

Whenever the user asks for a webpage, you generate a fully self-contained HTML file. All HTML, CSS, and JavaScript must be inline within a single file using <style> and <script> tags. Do not link to external files.

Do not explain the code or provide any additional text. Simply output the complete index.html code in one markdown block that is copy-paste ready.

Make the design clean, responsive, and modern by default. Use only minimal HTML5, CSS, and JavaScript unless otherwise requested."""},
            {"role": "user", "content": user_prompt}
        ]
        try:
            response = client.chat.completions.create(model="gemini-2.5-pro", messages=msg)
            raw_code = response.choices[0].message.content
            import datetime

# Save generated code as downloadable file
            filename = f"generated_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
            st.download_button(
                label="💾 Download HTML File",
                data=raw_code,
                file_name=filename,
                mime="text/html"
            )

            st.success("Web page generated!")

            # Display Code
            st.markdown("### 🧾 Generated Code")
            st.code(raw_code, language="html")

            # Live Preview
            st.markdown("### 🌐 Live Preview")
            st.components.v1.html(raw_code, height=500, scrolling=True)
        except Exception as e:
            st.error(f"Error: {e}")

# Back
st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("app.py")
