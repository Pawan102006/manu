
import streamlit as st
import os
import subprocess
from openai import OpenAI


def run_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.stdout:
            st.code(result.stdout)
        if result.stderr:
            st.error(result.stderr)
    except Exception as e:
        st.error(f"❌ Error: {e}")


def ai_helper(user_prompt):
        client = OpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

        msg = [
            {"role": "system", "content": r"""You are a Linux and Docker expert. 

When the user provides a requirement, your task is to respond with:
- Only one bash command using `echo`
- The echo content must use double quotes and backslashes (`\`) at the end of each line to create a multi-line Dockerfile
- The command must end with `> Dockerfile` to save it into a file
- Do not include any markdown formatting, comments, or explanations
- Do not create directories or additional files — only the Dockerfile

Output must be 100% copy-pasteable directly in a RHEL bash terminal.
                    """},
            {"role": "user", "content": user_prompt}
        ]
        try:
            response = client.chat.completions.create(model="gemini-2.5-flash", messages=msg)
            return(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Error: {e}")

st.set_page_config(page_title="Python Projects", layout="wide")
st.title("docker Projects Dashboard")


username = st.text_input("Enter SSH Username:")
ip_address = st.text_input("Enter IP Address:")


# Docker Tool
def docker_manager(username, ip_address):
    st.subheader("🐳 Docker Manager via SSH")
    choice = st.selectbox("Choose Docker action", [
        "Pull Docker Image",
        "Run Docker Container",
        "Stop Docker Container",
        "View Docker Images",
        "Run Custom Docker Command",
        "get ai help for creating docker file"
    ])

    if choice == "Pull Docker Image":
        image = st.text_input("Enter Image Name to Pull")
        if st.button("Pull"):
            run_command(f"ssh {username}@{ip_address} docker pull {image}")
            st.success(f"Pulled {image}")

    elif choice == "Run Docker Container":
        image = st.text_input("Enter Image Name to Run")
        if st.button("Run"):
            run_command(f"ssh {username}@{ip_address} docker run -d {image}")
            st.success(f"Running {image}")

    elif choice == "Stop Docker Container":
        container = st.text_input("Enter Container Name/ID to Stop")
        if st.button("Stop"):
            run_command(f"ssh {username}@{ip_address} docker stop {container}")
            st.success(f"Stopped {container}")

    elif choice == "View Docker Images":
        if st.button("Show Images"):
            run_command(f"ssh {username}@{ip_address} docker images")

    elif choice == "Run Custom Docker Command":
        command = st.text_input("Enter your Docker command")
        if st.button("Execute"):
            run_command(f"ssh {username}@{ip_address} {command}")
            st.success("Command executed!")
    elif choice == "get ai help for creating docker file":
        st.write("Generating dockerfile  using a prompt and Gemini 2.5 Flash.")
    
        
        # Prompt Input
        user_prompt = st.text_input("💬 describe ur requirment so that ai can generate docker file  for u   ")
        st.spinner("Generating...")

        dockerfile = ai_helper(user_prompt)
        st.code(dockerfile)
        if st.button("create docker file"):
            run_command(f"ssh {username}@{ip_address} {dockerfile}")
            st.success("Dockerfile created!")



# Linux Tool

# === Tool Routing ===

if username and ip_address:
        docker_manager(username, ip_address)
       
else:
        st.warning("Please provide SSH credentials")




                    

        

       

    


# Back
st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("menu.py")
