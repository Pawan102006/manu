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


st.set_page_config(page_title="linux command Projects", layout="wide")
st.title("linux commands Projects Dashboard")

def ai_helper():
    client = OpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
    user_prompt = st.text_input("💬 Describe your webpage (e.g., 'A landing page for a fitness app')")
    # Prompt Input
    
    if user_prompt and st.button("🚀 Generate command"):
        with st.spinner("Generating..."):
            msg = [
                {"role": "system", "content": r"""You are a Linux expert specialized in Red Hat Enterprise Linux 9 (RHEL 9).

You must always:
- Assume the user is using RHEL 9 with Bash shell
- Provide only terminal-compatible solutions (no markdown or explanations unless requested)
- Use correct package managers and commands for RHEL (e.g., `dnf`, `firewalld`, `systemctl`)
- Prefer `dnf` over `yum`
- Respect SELinux, systemd, and RHEL-style service management
- Avoid using commands or tools not available in RHEL 9 unless the user explicitly asks

If writing file content, use `echo` with backslashes or `cat > filename` format based on user preference

Do not assume GUI is installed unless the user mentions it

Be concise, accurate, and professional — like a senior RHEL system administrator writing automation scripts
                """},
                {"role": "user", "content": user_prompt}
            ]
            try:
                response = client.chat.completions.create(model="gemini-2.5-pro", messages=msg)
                command = response.choices[0].message.content.strip()
                return command
# Save generated code as downloadable file
               
            except Exception as e:
                st.error(f"Error: {e}")




# Linux Tool
def linux_manager(username, ip_address):
    st.subheader("🖥️ Linux SSH Manager")
    choice = st.radio("Choose Linux action", [
        "Run date",
        "Install using yum",
        "Create directory",
        "Create file",
        "Create user",
        "Change password",
        "Run custom command",
        "get heip from ai"
    ])

    if choice == "Run date":
        if st.button("Run"):
            run_command(f"ssh {username}@{ip_address} date")
            st.success("Command executed    ")

    elif choice == "Install using yum":
        pkg = st.text_input("Enter package name")
        if st.button("Install"):
            run_command(f"ssh {username}@{ip_address} yum install -y {pkg}")
            st.success(f"{pkg} installation started")

    elif choice == "Create directory":
        dirname = st.text_input("Enter directory name")
        if st.button("Create"):
            run_command(f"ssh {username}@{ip_address} mkdir {dirname}")
            st.success(f"Directory {dirname} created")

    elif choice == "Create file":
        filename = st.text_input("Enter file name")
        if st.button("Create"):
            run_command(f"ssh {username}@{ip_address} touch {filename}")
            st.success(f"File {filename} created")

    elif choice == "Create user":
        new_user = st.text_input("Enter new username")
        if st.button("Add User"):
            run_command(f"ssh {username}@{ip_address} adduser {new_user}")
            st.success(f"User {new_user} added")

    elif choice == "Change password":
        user_pass = st.text_input("Enter username to change password")
        if st.button("Change Password"):
            run_command(f"ssh {username}@{ip_address} passwd {user_pass}")
            st.success(f"Password change command sent for {user_pass}")

    elif choice == "Run custom command":
        command = st.text_input("Enter your Linux command")
        if st.button("Execute"):
            run_command(f"ssh {username}@{ip_address} {command}")
            st.success("Custom command executed")

    elif choice == "get heip from ai":
        help = ai_helper()
        if help:  # Only display if help is not empty
            st.write(help)
            
            
            if st.button("run command"):
                st.code(help)
                run_command(f"ssh {username}@{ip_address} {help}")
                st.success("executed done  ")

# === Tool Routing ===







# Back

username = st.text_input("Enter SSH Username:")
ip_address = st.text_input("Enter IP Address:")

if username and ip_address:
    
    
    linux_manager(username, ip_address)
else:
    st.warning("Please provide SSH credentials")
st.divider()


if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("menu.py")  # This works in Streamlit 1.22+ multipage

