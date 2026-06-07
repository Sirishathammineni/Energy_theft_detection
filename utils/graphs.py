import plotly.express as px
import pandas as pd

# =========================
# ENERGY USAGE CHART
# =========================

def create_usage_chart(data):

    usage_data = data.iloc[:, 1:20].mean()

    trend_df = pd.DataFrame({

        "Day": usage_data.index,
        "Usage": usage_data.values

    })

    fig = px.line(

        trend_df,
        x="Day",
        y="Usage",
        markers=True,
        title="Average Smart Meter Consumption"

    )

    fig.update_layout(

        template="plotly_white",
        height=450

    )

    return fig


# =========================
# THEFT PIE CHART
# =========================

def create_theft_pie_chart(

    normal_cases,
    theft_cases

):

    chart_data = pd.DataFrame({

        "Category": [
            "Normal",
            "Theft"
        ],

        "Count": [
            normal_cases,
            theft_cases
        ]

    })

    fig = px.pie(

        chart_data,
        names="Category",
        values="Count",
        hole=0.5

    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig