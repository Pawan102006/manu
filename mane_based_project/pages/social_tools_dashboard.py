import os
import time
import pyautogui
import pyperclip
import requests
import smtplib
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from instagrapi import Client as InstaClient
from twilio.rest import Client as TwilioClient
from googlesearch import search

import streamlit as st

# === CONFIG ===
account_sid = ""
auth_token = ""
twilio_number = ""
twilio_client = TwilioClient(account_sid, auth_token)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# === STREAMLIT DASHBOARD ===
st.set_page_config(page_title="Social Tools Dashboard", layout="wide")
st.title("🌐 Social Tools Dashboard")

tool = st.sidebar.selectbox("Choose Action", [
    "📧 Send Email",
    "📱 Send SMS",
    "📞 Make Call",
    "📸 Post to Instagram",
    "💬 Send WhatsApp Message",
    "💼 Post to LinkedIn",
    "🔍 Google Search"
])

# === EMAIL ===
if tool == "📧 Send Email":
    st.subheader("📧 Send Email")

    receiver_email_id = st.text_input("Receiver Email")
    msg = st.text_area("Message Body")

    if st.button("Send Email"):
        try:
            sender_email_id = os.getenv("EMAIL_ID")
            password = "password"

            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login(sender_email_id, password)
            s.sendmail(sender_email_id, receiver_email_id, msg)
            s.quit()

            st.success("✅ Email sent successfully!")
        except Exception as e:
            st.error(f"❌ {str(e)}")

# === SMS ===
elif tool == "📱 Send SMS":
    st.subheader("📱 Send SMS via Twilio")

    to_number = st.text_input("Recipient Phone Number")
    message_body = st.text_area("Message")

    if st.button("Send SMS"):
        try:
            message = twilio_client.messages.create(
                body=message_body,
                from_=twilio_number,
                to=to_number
            )
            st.success(f"✅ SMS sent! SID: {message.sid}")
        except Exception as e:
            st.error(f"❌ {str(e)}")

# === CALL ===
elif tool == "📞 Make Call":
    st.subheader("📞 Make Voice Call via Twilio")

    to_number = st.text_input("Recipient Phone Number")

    if st.button("Make Call"):
        try:
            call = twilio_client.calls.create(
                to=to_number,
                from_=twilio_number,
                url=''
            )
            st.success(f"✅ Call initiated! SID: {call.sid}")
        except Exception as e:
            st.error(f"❌ {str(e)}")

# === INSTAGRAM ===
elif tool == "📸 Post to Instagram":
    st.subheader("📸 Upload Photo to Instagram")

    uploaded_file = st.file_uploader("Upload Photo", type=["jpg", "png"])
    caption = st.text_area("Caption")

    if st.button("Post to Instagram"):
        if not uploaded_file:
            st.warning("⚠️ Please upload a photo.")
        else:
            try:
                filename = uploaded_file.name
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.read())

                username = os.getenv("INSTA_username")
                password = os.getenv("INSTA_password")

                if not username or not password:
                    st.error("Missing Instagram credentials in ENV")
                else:
                    client = InstaClient()
                    client.login(username, password)
                    client.photo_upload(file_path, caption)
                    st.success("✅ Photo uploaded to Instagram!")
            except Exception as e:
                st.error(f"❌ {str(e)}")

# === WHATSAPP ===
elif tool == "💬 Send WhatsApp Message":
    st.subheader("💬 Send WhatsApp Message")

    number = st.text_input("Phone Number (with +91 etc.)")
    message = st.text_area("Message")

    if st.button("Send WhatsApp"):
        if not number or not message:
            st.warning("⚠️ Number and message required")
        elif not number.startswith("+"):
            st.warning("⚠️ Include country code (+91 etc.)")
        else:
            try:
                import pywhatkit as pwk
                pwk.sendwhatmsg_instantly(number, message, wait_time=10, tab_close=True)
                st.success("✅ Message sent via WhatsApp Web!")
            except Exception as e:
                st.error(f"❌ {str(e)}")

# === LINKEDIN ===
elif tool == "💼 Post to LinkedIn":
    st.subheader("💼 Post to LinkedIn")

    caption = st.text_area("Post Text")
    uploaded_files = st.file_uploader("Upload Images", accept_multiple_files=True)

    if st.button("Post to LinkedIn"):
        try:
            saved_paths = []
            for file in uploaded_files:
                filename = file.name
                path = os.path.join(UPLOAD_FOLDER, filename)
                with open(path, "wb") as f:
                    f.write(file.read())
                saved_paths.append(path)

            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service)
            driver.maximize_window()

            driver.get("https://www.linkedin.com/login")
            time.sleep(5)
            driver.find_element(By.ID, "username").send_keys(os.getenv("LINKEDIN_USER"))
            driver.find_element(By.ID, "password").send_keys(os.getenv("LINKEDIN_PASS"))
            driver.find_element(By.XPATH, '//*[@aria-label="Sign in"]').click()
            time.sleep(5)

            driver.find_element(By.XPATH, "//*[text()='Start a post']").click()
            time.sleep(5)

            pyperclip.copy(caption)
            input_box = driver.find_element(By.XPATH, '//*[@aria-placeholder="What do you want to talk about?"]')
            input_box.click()
            input_box.send_keys(Keys.CONTROL, 'v')
            time.sleep(3)

            for img_path in saved_paths:
                add_button = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Add media']"))
                )
                add_button.click()
                time.sleep(2)
                pyautogui.write(img_path)
                pyautogui.press("enter")
                time.sleep(5)

            driver.find_element(By.XPATH, '//*[@class="share-box-footer__primary-btn artdeco-button artdeco-button--2 artdeco-button--primary ember-view"]').click()
            time.sleep(3)
            driver.find_element(By.XPATH, '//*[@class="share-box_actions"]').click()
            time.sleep(10)
            driver.quit()

            st.success("✅ Post successfully uploaded to LinkedIn!")
        except Exception as e:
            st.error(f"❌ {str(e)}")

# === GOOGLE SEARCH ===
elif tool == "🔍 Google Search":
    st.subheader("🔍 Google Search")

    query = st.text_input("Search Query")
    num_results = st.slider("Number of results", min_value=1, max_value=20, value=5)

    if st.button("Search"):
        results = []
        try:
            for i, result in enumerate(search(query, num_results=int(num_results)), start=1):
                results.append(f"{i}. {result}")
            st.write(results)
        except Exception as e:
            st.error(f"❌ {str(e)}")
