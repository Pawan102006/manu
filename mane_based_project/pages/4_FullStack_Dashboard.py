import streamlit as st
import requests
import base64
import subprocess





st.set_page_config(page_title="Full Stack Projects", layout="wide")
st.title("🌐 Full Stack Projects Dashboard")
cols = st.columns(3)

if cols[0].button("📷 Webcam Tool"):
    st.session_state.tool = "webcam"
if cols[1].button("📩 Twilio SMS"):
    st.session_state.tool = "sms"
if cols[2].button("💬 WhatsApp"):
    st.session_state.tool = "whatsapp"

cols = st.columns(2)
if cols[0].button("📧 Email with File"):
    st.session_state.tool = "photo/video email"
if cols[1].button("📧 Gmail Text Email"):
    st.session_state.tool = "gmail_email"


if "tool" not in st.session_state:
    st.session_state.tool = None

    
# --- Tool 1: Webcam App ---
if st.session_state.tool == "webcam":
    st.markdown("### 📷 Webcam Tool - Click and Save")
    webcam_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Click & Save Photo</title>
  <style>
    video, canvas {
      display: block;
      margin: 10px auto;
      max-width: 90%;
    }
    button {
      display: block;
      margin: 20px auto;
      padding: 10px 20px;
      font-size: 1rem;
    }
  </style>
</head>
<body>

  <video id="video" autoplay></video>
  <button id="captureBtn">📸 Capture Photo</button>
  <canvas id="canvas" style="display: none;"></canvas>

  <script>
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const button = document.getElementById('captureBtn');
    const context = canvas.getContext('2d');

    // 1. Access webcam
    navigator.mediaDevices.getUserMedia({ video: true })
      .then((stream) => {
        video.srcObject = stream;
      })
      .catch((err) => {
        console.error("Camera access error:", err);
        alert("Please allow camera access to use this feature.");
      });

    // 2. Capture photo and download
    button.addEventListener('click', () => {
      // Set canvas size to video size
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

      // Draw current video frame to canvas
      context.drawImage(video, 0, 0, canvas.width, canvas.height);

      // Convert to image and trigger download
      const dataURL = canvas.toDataURL('image/png');
      const link = document.createElement('a');
      link.href = dataURL;
      link.download = 'captured_photo.png';
      link.click();
    });
  </script>

</body>
</html>
"""
    st.components.v1.html(webcam_html, height=600, scrolling=False)

# --- Tool 2: Twilio SMS Sender ---
elif  st.session_state.tool == "sms":
    subprocess.Popen(["node", "G:\Desktop\Desktop\summer 2025\mane_based_project\js\sms\server.js"])

    st.markdown("### 📩 Twilio SMS Sender (via Node.js backend)")
    phone = st.text_input("📱 Phone number", placeholder="+91...")
    message = st.text_area("💬 Message")
    if st.button("📤 Send SMS"):
        if not phone or not message:
            st.warning("Please enter both number and message.")
        else:
            try:
                res = requests.post("http://localhost:3002/send-sms", json={"to": phone, "message": message})
                if res.status_code == 200:
                    st.success("✅ SMS sent successfully!")
                else:
                    st.error(f"❌ Error: {res.text}")
            except Exception as e:
                st.error(f"❌ Failed to connect: {e}")

# --- Tool 3: WhatsApp Web Sender ---
elif st.session_state.tool == "whatsapp":
    st.markdown("### 💬 Send WhatsApp Message via Web")
    phone = st.text_input("📱 Phone Number (e.g., 919876543210)")
    message = st.text_area("💬 Message")

    if st.button("📲 Open WhatsApp Chat"):
        if not phone or not message:
            st.warning("Please fill both fields.")
        else:
            from urllib.parse import quote
            url = f"https://wa.me/{phone}?text={quote(message)}"
            js = f"""<script>window.open("{url}", "_blank")</script>"""
            st.components.v1.html(js, height=0)

elif st.session_state.tool == "photo/video email":
    st.markdown("### 📧 Send Photo or Video via Email")
    subprocess.Popen(["node", "G:\Desktop\Desktop\summer 2025\mane_based_project\js\capture_AND_send_photo_email\server.js"])


    recipient = st.text_input("✉️ Recipient Email")
    file_type = st.radio("Select file type to send", ["Image (PNG)", "Video (WebM)"])
    uploaded_file = st.file_uploader("📤 Upload your file", type=["png", "webm"])

    if uploaded_file and recipient:
        file_bytes = uploaded_file.read()
        file_base64 = base64.b64encode(file_bytes).decode()

        if file_type == "Image (PNG)":
            data_url = f"data:image/png;base64,{file_base64}"
            endpoint = "http://localhost:3000/send-photo"
        else:
            data_url = f"data:video/webm;base64,{file_base64}"
            endpoint = "http://localhost:3000/send-video"

        if st.button("📧 Send Email"):
            try:
                response = requests.post(endpoint, json={"to": recipient, file_type.split(" ")[0].lower(): data_url})
                if response.status_code == 200:
                    st.success("✅ Email sent successfully!")
                else:
                    st.error(f"❌ Failed to send email: {response.text}")
            except Exception as e:
                st.error(f"❌ Could not connect to server: {e}")
    elif not uploaded_file:
        st.info("📂 Please upload a file.")
    elif not recipient:
        st.info("📧 Enter recipient email address.")

elif st.session_state.tool == "gmail_email":
    subprocess.Popen(["node", "G:\Desktop\Desktop\summer 2025\mane_based_project\js\email\server.js"])

    st.markdown("### 📧 Gmail Email Sender (via Node.js Backend)")
    st.write("Send an email using your running `server.js` (POST to `/send-email`)")

    to = st.text_input("📮 Recipient Email")
    subject = st.text_input("📝 Subject")
    message = st.text_area("💬 Message Body")

    if st.button("📤 Send Email"):
        if not to or not subject or not message:
            st.warning("Please fill in all fields.")
        else:
            try:
                res = requests.post("http://localhost:3001/send-email", json={
                    "to": to,
                    "subject": subject,
                    "message": message
                })
                if res.status_code == 200:
                    st.success("✅ Email sent successfully!")
                else:
                    st.error(f"❌ Failed to send email: {res.text}")
            except Exception as e:
                st.error(f"❌ Could not connect to email server: {e}")

# Back button
st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("menu.py")
