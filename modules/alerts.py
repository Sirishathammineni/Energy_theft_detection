import streamlit as st

def show_alerts_page(

    suspicious_data

):

    st.markdown(
        "## 🚨 Smart Grid Alerts"
    )

    st.write(
        "Live suspicious consumer monitoring"
    )

    # =========================
    # ALERT CARDS
    # =========================

    for index, row in suspicious_data.iterrows():

        consumer_id = row["CONS_NO"]

        st.error(
            f"""
            ⚠ Suspicious Consumer Detected

            Consumer ID: {consumer_id}

            Status: High Theft Probability
            """
        )

    # =========================
    # SUMMARY
    # =========================

    st.markdown(
        "## 📋 Alert Summary"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🚨 Active Alerts",
        len(suspicious_data)
    )

    col2.metric(
        "⚡ High Risk",
        len(suspicious_data)
    )

    col3.metric(
        "✅ Resolved",
        "0"
    )

    # =========================
    # SYSTEM STATUS
    # =========================

    st.info(
        "🔍 AI monitoring system continuously scans smart meter activity."
    )

    st.success(
        "✅ Alert system operational."
    )

    st.warning(
        "Immediate inspection recommended for suspicious consumers."
    )