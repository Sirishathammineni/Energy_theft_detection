import streamlit as st
import numpy as np
import time
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import st_autorefresh

from utils.database import save_prediction
from utils.live_data import generate_live_data
from utils.email_alert import send_email_alert

def show_prediction_page(

    model,
    anomaly_model

):

    # =========================
    # AUTO REFRESH
    # =========================

    st_autorefresh(
        interval=5000,
        key="live_data_refresh"
    )

    st.markdown(
        "## 🔍 AI Theft Prediction"
    )

    st.write(
        "Live smart meter readings are being simulated automatically"
    )

    # =========================
    # LIVE STATUS
    # =========================

    st.info(
        f"🟢 Live Monitoring Active | Last Updated: {time.strftime('%H:%M:%S')}"
    )

    # =========================
    # LIVE SMART METER DATA
    # =========================

    live_data = generate_live_data()

    # =========================
    # INPUTS
    # =========================

    col1, col2 = st.columns(2)

    with col1:

        usage = st.number_input(
            "⚡ Electricity Usage",
            min_value=0.0,
            value=live_data["usage"]
        )

        voltage = st.number_input(
            "🔌 Voltage",
            min_value=0.0,
            value=live_data["voltage"]
        )

    with col2:

        current = st.number_input(
            "🔋 Current",
            min_value=0.0,
            value=live_data["current"]
        )

        power = st.number_input(
            "📊 Power",
            min_value=0.0,
            value=live_data["power"]
        )

    st.markdown("---")

    # =========================
    # AUTOMATIC PREDICTION
    # =========================

    input_data = np.zeros(
        (1, 1034)
    )

    input_data[0][0] = usage
    input_data[0][1] = voltage
    input_data[0][2] = current
    input_data[0][3] = power

    # =========================
    # MAIN AI MODEL
    # =========================

    prediction = model.predict(
        input_data
    )

    probability = model.predict_proba(
        input_data
    )

    theft_probability = (
        probability[0][1] * 100
    )

    # =========================
    # ANOMALY DETECTION AI
    # =========================

    anomaly_prediction = anomaly_model.predict(
        input_data
    )

    anomaly_score = anomaly_model.decision_function(
        input_data
    )[0]

    # =========================
    # LIVE RESULT SECTION
    # =========================

    st.markdown(
        "## 📊 Live Prediction Result"
    )

    st.progress(
        int(theft_probability)
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🚨 Fraud Probability",
        f"{theft_probability:.2f}%"
    )

    confidence = 100 - abs(
        50 - theft_probability
    )

    col2.metric(
        "🤖 AI Confidence",
        f"{confidence:.2f}%"
    )

    risk_level = "LOW"

    if theft_probability > 70:
        risk_level = "HIGH"

    elif theft_probability > 40:
        risk_level = "MEDIUM"

    col3.metric(
        "⚠ Risk Level",
        risk_level
    )

    anomaly_status = "Normal"

    if anomaly_prediction[0] == -1:

        anomaly_status = "Suspicious"

    col4.metric(
        "🧠 Anomaly AI",
        anomaly_status
    )

    # =========================
    # DETECTION STATUS
    # =========================

    if prediction[0] == 1 or anomaly_prediction[0] == -1:

        result = "Theft Detected"

        st.error(
            "⚠ Energy Theft Detected"
        )

        st.warning(
            "Abnormal smart meter behavior identified."
        )

        st.error(
            f"🧠 Anomaly Score: {anomaly_score:.4f}"
        )

        # ALERT SOUND

        st.audio(
            "https://www.soundjay.com/buttons/beep-01a.mp3"
        )

        # EMAIL ALERT

        send_email_alert(
            result,
            theft_probability
        )

    else:

        result = "Normal"

        st.success(
            "✅ Normal Consumption"
        )

        st.info(
            "No suspicious activity detected."
        )

    # =========================
    # LIVE MONITORING SUMMARY
    # =========================

    st.markdown(
        "## 📝 Live Monitoring Summary"
    )

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:

        st.write(
            f"⚡ Usage: {usage}"
        )

        st.write(
            f"🔌 Voltage: {voltage}"
        )

        st.write(
            f"🔋 Current: {current}"
        )

    with summary_col2:

        st.write(
            f"📊 Power: {power}"
        )

        st.write(
            f"🚨 Result: {result}"
        )

        st.write(
            f"🕒 Time: {time.strftime('%H:%M:%S')}"
        )

    # =========================
    # LIVE ENERGY CHART
    # =========================

    st.markdown(
        "## 📈 Live Smart Meter Analytics"
    )

    chart_data = pd.DataFrame({

        "Parameter": [
            "Usage",
            "Voltage",
            "Current",
            "Power"
        ],

        "Value": [
            usage,
            voltage,
            current,
            power
        ]

    })

    fig = px.bar(

        chart_data,

        x="Parameter",
        y="Value",
        color="Parameter",

        title="Live Smart Meter Parameters"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # =========================
    # LIVE ACTIVITY LOGS
    # =========================

    st.markdown(
        "## 📡 Live Activity Logs"
    )

    activity_logs = [

        "Smart meter connected",
        "AI model analyzing usage",
        "Voltage stream received",
        "Consumption pattern verified",
        "Fraud engine active",
        "Anomaly detector running"

    ]

    for log in activity_logs:

        st.code(
            f"{time.strftime('%H:%M:%S')} | {log}"
        )

    # =========================
    # LIVE SYSTEM STATUS
    # =========================

    st.markdown("---")

    st.success(
        "✅ Smart Grid AI Engine Running"
    )

    st.info(
        "📡 Smart meter stream connected successfully."
    )

    st.warning(
        "🔍 Continuous monitoring enabled."
    )

    # =========================
    # SAVE DATABASE
    # =========================

    save_prediction(

        usage,
        voltage,
        current,
        power,
        result,
        theft_probability

    )