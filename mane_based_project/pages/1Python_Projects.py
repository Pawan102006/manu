import streamlit as st
import os
import subprocess





st.set_page_config(page_title="Python Projects", layout="wide")
st.title("🐍 Python Projects Dashboard")

def local_tool_launcher():
    st.subheader("🛠️ Local Tool Launcher")
    
    cols = st.columns(3)

    if cols[0].button("Open or Create file in Notepad"):
        st.session_state.tool = "notepad"
    if cols[1].button("Open Jupyter Notebook"):
        st.session_state.tool = "Jupyter"
    if cols[2].button("Open/Create file in VS Code"):
        st.session_state.tool = "vs code"

    cols = st.columns(3)
    if cols[0].button("Create Folder"):
        st.session_state.tool = "Create Folder"
    if cols[1].button("Open Paint"):
        st.session_state.tool = "paint"
    if cols[2].button("Open Website in Chrome"):
        st.session_state.tool = "chrome"


    if "tool" not in st.session_state:
        st.session_state.tool = None



    if st.session_state.tool == "notepad":
        filename = st.text_input("Enter file name")
        if st.button("Open in Notepad"):
            os.system(f"notepad {filename}")
            st.success(f"{filename} opened in Notepad")

    elif st.session_state.tool == "Jupyter":
        
        os.system("jupyter notebook")
        st.success("Jupyter launched")

    elif st.session_state.tool == "vs code":
        file = st.text_input("Enter file name")
        if st.button("Open in VS Code"):
            os.system(f"code . {file}")
            st.success(f"{file} opened in VS Code")

    elif st.session_state.tool == "Create Folder":
        folder = st.text_input("Folder name")
        destination = st.text_input("Destination path")
        if st.button("Create Folder"):
            os.system(f"mkdir {destination}/{folder}")
            st.success(f"Folder {folder} created at {destination}")

    elif st.session_state.tool == "paint":
        
        os.system("mspaint")
        st.success("Paint opened")

    elif st.session_state.tool == "chrome":
        site = st.text_input("Enter website (without www or https)")
        if st.button("Open Website"):
            os.system(f"start chrome www.{site}")
            st.success(f"{site} opened in Chrome")



local_tool_launcher()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("menu.py")  # This works in Streamlit 1.22+ multipage
