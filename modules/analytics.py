import streamlit as st
import pandas as pd
import plotly.express as px

def show_analytics_page(

    pie_chart,
    consumption_data

):

    st.markdown(
        "## 📈 Smart Grid Analytics"
    )

    st.write(
        "AI-powered electricity usage analytics"
    )

    # =========================
    # TOP CHARTS
    # =========================

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            "### ⚡ Theft Distribution"
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    with col2:

        st.markdown(
            "### 📊 Consumption Analysis"
        )

        st.area_chart(
            consumption_data
        )

    # =========================
    # MONTHLY TREND
    # =========================

    st.markdown(
        "## 📉 Monthly Theft Trend"
    )

    trend_data = pd.DataFrame({

        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun"
        ],

        "Cases": [
            120,
            180,
            150,
            220,
            270,
            320
        ]

    })

    fig = px.bar(

        trend_data,

        x="Month",
        y="Cases",
        color="Cases",
        title="Monthly Fraud Detection"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # =========================
    # INSIGHTS
    # =========================

    st.markdown(
        "## 🔍 AI Insights"
    )

    st.success(
        "AI engine analyzed electricity usage patterns successfully."
    )

    st.info(
        "Theft detection efficiency improved with machine learning."
    )

    st.warning(
        "Continuous monitoring recommended for high-risk consumers."
    )