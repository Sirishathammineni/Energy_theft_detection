import streamlit as st
import joblib
from PIL import Image

from utils.preprocess import load_and_preprocess_data

from utils.graphs import (
    create_usage_chart,
    create_theft_pie_chart
)

from modules.dashboard import show_dashboard
from modules.prediction import show_prediction_page
from modules.analytics import show_analytics_page
from modules.alerts import show_alerts_page
from modules.login import show_login

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="AI Energy Theft Detection",
    page_icon="⚡",
    layout="wide"
)

# =========================
# SESSION STATE
# =========================

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False

# =========================
# LOGIN CHECK
# =========================

if not st.session_state.logged_in:

    show_login()
    st.stop()

# =========================
# LOAD LOGO
# =========================

logo = Image.open(
    "assets/logo.png"
)

# =========================
# LOAD MAIN MODEL
# =========================

model = joblib.load(
    "models/model.pkl"
)

# =========================
# LOAD ANOMALY MODEL
# =========================

anomaly_model = joblib.load(
    "models/anomaly_model.pkl"
)

# =========================
# LOAD DATA
# =========================

original_data, data = load_and_preprocess_data()

# =========================
# DYNAMIC VALUES
# =========================

total_consumers = len(data)

theft_cases = len(
    data[data["FLAG"] == 1]
)

normal_cases = len(
    data[data["FLAG"] == 0]
)

accuracy = 91.75

# =========================
# CHARTS
# =========================

usage_chart = create_usage_chart(
    data
)

pie_chart = create_theft_pie_chart(
    normal_cases,
    theft_cases
)

consumption_data = data.iloc[:, 1:30].mean()

# =========================
# SUSPICIOUS USERS
# =========================

suspicious_data = original_data[
    original_data["FLAG"] == 1
].head(5)

# =========================
# CUSTOM CSS
# =========================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #F5F7FB;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #4F46E5,
            #7C3AED
        );
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }

    .main-title {
        font-size: 45px;
        font-weight: 700;
        color: #111827;
    }

    .sub-text {
        font-size: 18px;
        color: #6B7280;
        margin-bottom: 25px;
    }

    div[data-testid="metric-container"] {
        background: white;
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
        border: 1px solid #E5E7EB;
    }

    div[data-testid="stAlert"] {
        border-radius: 14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# SIDEBAR
# =========================

st.sidebar.image(
    logo,
    width=140
)

st.sidebar.title(
    "⚡ Smart Grid AI"
)

# =========================
# LOGOUT BUTTON
# =========================

if st.sidebar.button(
    "🚪 Logout"
):

    st.session_state.logged_in = False
    st.rerun()

page = st.sidebar.selectbox(

    "Navigation",

    [
        "Dashboard",
        "Prediction",
        "Analytics",
        "Alerts"
    ]
)

# =========================
# MAIN HEADER
# =========================

st.image(
    logo,
    width=100
)

st.markdown(
    """
    <p class="main-title">
    ⚡ AI Energy Theft Detection System
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p class="sub-text">
    Smart Grid Monitoring Dashboard
    </p>
    """,
    unsafe_allow_html=True
)

# =========================
# PAGE ROUTING
# =========================

if page == "Dashboard":

    show_dashboard(
        total_consumers,
        theft_cases,
        accuracy,
        usage_chart
    )

elif page == "Prediction":

    show_prediction_page(
        model,
        anomaly_model
    )

elif page == "Analytics":

    show_analytics_page(
        pie_chart,
        consumption_data
    )

elif page == "Alerts":

    show_alerts_page(
        suspicious_data
    )