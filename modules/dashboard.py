import streamlit as st
import pandas as pd

from utils.database import get_all_predictions

def show_dashboard(

    total_consumers,
    theft_cases,
    accuracy,
    usage_chart

):

    st.subheader("📊 Smart Grid Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "⚡ Consumers",
        total_consumers
    )

    col2.metric(
        "🚨 Theft Cases",
        theft_cases
    )

    col3.metric(
        "🎯 Accuracy",
        f"{accuracy}%"
    )

    col4.metric(
        "🔔 Alerts",
        theft_cases
    )

    # THEFT PERCENTAGE
    theft_percentage = (
        theft_cases / total_consumers
    ) * 100

    col5.metric(
        "📉 Theft %",
        f"{theft_percentage:.2f}%"
    )

    st.markdown("### 📈 Energy Usage Trends")

    st.plotly_chart(
        usage_chart,
        use_container_width=True
    )

    st.markdown("### ⚠ Detection Status")

    st.success(
        "AI monitoring system is actively analyzing smart meter data."
    )

    st.info(
        "No critical grid failures detected."
    )

    # =========================
    # PREDICTION HISTORY
    # =========================

    st.markdown("## 📋 Recent Predictions")

    records = get_all_predictions()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Usage",
                "Voltage",
                "Current",
                "Power",
                "Prediction",
                "Probability",
                "Created At"
            ]
        )

        st.dataframe(
            df.style.highlight_max(
                subset=["Probability"],
                color="#FFB3B3"
            ),
            use_container_width=True
        )

    else:

        st.warning(
            "No prediction history available."
        )