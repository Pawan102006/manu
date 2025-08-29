import streamlit as st

# Page setup
st.set_page_config(page_title="Multi-Tech Dashboard", layout="wide")

# ----- Minimal theming via HTML/CSS -----
st.markdown(
    """
    <style>
      .dashboard-title {font-size: 2.1rem; font-weight: 800; margin-bottom: .25rem}
      .dashboard-subtitle {color: #6b7280; margin-bottom: 1.25rem}
      .card {background: linear-gradient(180deg, #ffffff 0%, #fafafa 100%);
             border: 1px solid #e5e7eb; border-radius: 14px; padding: 16px; height: 100%;
             transition: transform .15s ease, box-shadow .15s ease, border-color .2s ease}
      .card:hover {transform: translateY(-2px); box-shadow: 0 10px 24px rgba(0,0,0,.06); border-color:#d1d5db}
      .card-title {font-weight: 700; margin: 0; font-size: 1.05rem}
      .card-desc {color: #4b5563; font-size: .92rem; margin-top: .35rem; min-height: 3.2em}
      .pill {display:inline-block; padding: 4px 10px; border-radius: 999px; font-size: .78rem; background:#eef2ff; color:#4338ca}
      .go-btn button {width: 100%}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="dashboard-title">🚀 Multi‑Tech Project Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="dashboard-subtitle">Choose a category to explore your tools</div>', unsafe_allow_html=True)

# Project catalog with correct destinations
projects = [
    {
        "title": "Machine Learning",
        "emoji": "🤖",
        "description": "Train models, upload CSVs, visualize and predict.",
        "page": "pages/2ML_Dashboard.py",
        "tag": "Models"
    },
    {
        "title": "Full Stack",
        "emoji": "🌐",
        "description": "Webcam, Twilio SMS, WhatsApp, Email integrations.",
        "page": "pages/4_FullStack_Dashboard.py",
        "tag": "Node + APIs"
    },
    {
        "title": "Gen AI",
        "emoji": "🧠",
        "description": "Generate responsive webpages using Gemini/OpenAI.",
        "page": "pages/3_GenAI_Dashboard.py",
        "tag": "Codegen"
    },
    {
        "title": "Python basic Projects",
        "emoji": "🐍",
        "description": "Launcher: Notepad, Jupyter, VS Code, Chrome, folders.",
        "page": "pages/1Python_Projects.py",
        "tag": "Utilities"
    },
    {
        "title": "Python social media Projects",
        "emoji": "📣",
        "description": "Calls, SMS, Instagram, LinkedIn, WhatsApp, search.",
        "page": "pages/social_tools_dashboard.py",
        "tag": "Social"
    },
    {
        "title": "linux Projects",
        "emoji": "🖥️",
        "description": "RHEL‑style commands and remote execution.",
        "page": "pages/6_linux_Projects.py",
        "tag": "RHEL"
    },
    {
        "title": "docker Projects",
        "emoji": "🐳",
        "description": "Remote Docker manager and AI Dockerfile helper.",
        "page": "pages/5_docker_Projects.py",
        "tag": "Containers"
    },
]

# Responsive grid: 3 columns per row
columns_per_row = 3
rows = [projects[i:i+columns_per_row] for i in range(0, len(projects), columns_per_row)]

for row in rows:
    cols = st.columns(columns_per_row)
    for col, proj in zip(cols, row):
        with col:
            st.markdown(
                f"""
                <div class="card">
                  <div class="pill">{proj['tag']}</div>
                  <p class="card-title">{proj['emoji']} {proj['title']}</p>
                  <div class="card-desc">{proj['description']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            # Place the button under the card for full-width click target
            if st.container().button(f"Open {proj['title']}", key=f"open-{proj['title']}"):
                st.switch_page(proj["page"]) 
