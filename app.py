import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

from predict import predict_risk
from recommendation import get_recommendations
from data_loader import get_dashboard_data
from save_data import save_prediction
st.set_page_config(
    page_title="EPC Risk Dashboard",
    layout="wide"
)

st.title("🏗 EPC Project Risk Prediction Dashboard")

project_name = st.text_input(
    "Project Name"
)

col1,col2 = st.columns(2)

with col1:

    planned = st.slider(
        "Planned Progress %",
        0,
        100,
        80
    )

    actual = st.slider(
        "Actual Progress %",
        0,
        100,
        70
    )

    open_rfi = st.number_input(
        "Open RFI",
        min_value=0,
        value=5
    )

    manpower = st.slider(
        "Manpower Availability %",
        0,
        100,
        85
    )

with col2:

    vendor_delay = st.selectbox(
        "Vendor Delay",
        [0,1]
    )

    material_delay = st.selectbox(
        "Material Delay",
        [0,1]
    )

    variance = st.slider(
        "Cost Variance %",
        0,
        50,
        8
    )

if st.button("Predict Risk"):

    risk, confidence = predict_risk(
        planned,
        actual,
        open_rfi,
        vendor_delay,
        material_delay,
        manpower,
        variance
    )
    save_prediction(
        project_name,
        planned,
        actual,
        open_rfi,
        vendor_delay,
        material_delay,
        manpower,
        variance,
        risk
    )
    st.success(...)
    st.subheader("Prediction Result")

    if risk == "High":

        st.error(
            f"🚨 HIGH RISK ({confidence*100:.2f}%)"
        )

    elif risk == "Medium":

        st.warning(
            f"⚠ MEDIUM RISK ({confidence*100:.2f}%)"
        )

    else:

        st.success(
            f"✅ LOW RISK ({confidence*100:.2f}%)"
        )

    recs = get_recommendations(
        risk
    )

    st.subheader(
        "Recommended Actions"
    )

    for r in recs:

        st.write(
            f"• {r}"
        )

st.divider()

try:

    df = get_dashboard_data()

    if not df.empty:

        st.subheader(
            "Portfolio Risk Distribution"
        )

        fig1 = px.pie(
            df,
            names="RiskLevel",
            title="Risk Distribution"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

        st.subheader(
            "Cost Variance by Project"
        )

        fig2 = px.bar(
            df,
            x="ProjectName",
            y="CostVariance",
            color="RiskLevel"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        st.subheader(
            "Planned vs Actual Progress"
        )

        fig3 = px.scatter(
            df,
            x="PlannedProgress",
            y="ActualProgress",
            color="RiskLevel",
            size="OpenRFI",
            hover_data=["ProjectName"]
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

except Exception as ex:

    st.warning(
        f"Dashboard Data Error : {ex}"
    )