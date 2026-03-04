import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from analysis.churn_analysis import calculate_kpis
from analysis.cohort_analysis import cohort_retention
from analysis.clv_analysis import clv_analysis
from analysis.segmentation import customer_segments
from ml.churn_model import train_model
from components.charts import *

st.set_page_config(page_title="Customer Churn Analytics", layout="wide")

# ================= DARK MODE STYLE =================
st.markdown("""
<style>

html, body, [class*="css"] {
    background-color:#0b0f1a;
    color:white;
}

.metric-card{
background:linear-gradient(135deg,#1f2937,#111827);
padding:20px;
border-radius:12px;
text-align:center;
}

.metric-title{
color:#9ca3af;
}

.metric-value{
font-size:28px;
font-weight:bold;
color:#22c55e;
}

</style>
""", unsafe_allow_html=True)

st.title("🚀 SaaS Customer Churn Intelligence Dashboard")

# ================= LOAD DATA =================
df = load_data()

# ================= TOP FILTER BAR =================
st.markdown("### Dashboard Filters")

f1, f2, f3 = st.columns(3)

with f1:
    contract_filter = st.multiselect(
        "Contract Type",
        df["Contract"].unique(),
        default=df["Contract"].unique()
    )

with f2:
    internet_filter = st.multiselect(
        "Internet Service",
        df["InternetService"].unique(),
        default=df["InternetService"].unique()
    )

with f3:
    payment_filter = st.multiselect(
        "Payment Method",
        df["PaymentMethod"].unique(),
        default=df["PaymentMethod"].unique()
    )

# ================= APPLY FILTERS =================
df = df[
(df["Contract"].isin(contract_filter)) &
(df["InternetService"].isin(internet_filter)) &
(df["PaymentMethod"].isin(payment_filter))
]

# ================= KPI METRICS =================
total_customers, churn_rate, avg_tenure, avg_revenue, total_revenue = calculate_kpis(df)

k1,k2,k3,k4,k5 = st.columns(5)

k1.metric("Customers", total_customers)
k2.metric("Churn Rate", str(churn_rate)+"%")
k3.metric("Avg Tenure", avg_tenure)
k4.metric("Avg Revenue", avg_revenue)
k5.metric("Total Revenue", total_revenue)

st.divider()

# ================= CHURN OVERVIEW =================
st.subheader("Customer Churn Overview")

fig_churn = churn_pie(df)
fig_churn.update_layout(template="plotly_dark")

st.plotly_chart(fig_churn, use_container_width=True)

st.divider()

# ================= COHORT RETENTION =================
st.subheader("📊 Cohort Retention")

cohort = cohort_retention(df)

fig_cohort = retention_heatmap(cohort)
fig_cohort.update_layout(template="plotly_dark")

st.plotly_chart(fig_cohort, use_container_width=True)

st.divider()

# ================= CLV ANALYSIS =================
st.subheader("💰 Customer Lifetime Value")

avg_clv, clv_contract, clv_internet = clv_analysis(df)

st.metric("Average CLV", round(avg_clv,2))

col1,col2 = st.columns(2)

fig_clv_contract = clv_bar(clv_contract)
fig_clv_contract.update_layout(template="plotly_dark")

fig_clv_internet = internet_clv_chart(clv_internet)
fig_clv_internet.update_layout(template="plotly_dark")

col1.plotly_chart(fig_clv_contract, use_container_width=True)
col2.plotly_chart(fig_clv_internet, use_container_width=True)

st.divider()

# ================= SEGMENTATION =================
st.subheader("👥 Customer Segmentation")

segments = customer_segments(df)

fig_seg = segment_chart(segments)
fig_seg.update_layout(template="plotly_dark")

st.plotly_chart(fig_seg, use_container_width=True)

st.divider()

# ================= ML MODEL =================
st.subheader("🤖 Churn Prediction Model")

model, accuracy, importance = train_model(df)

st.success("Model trained successfully")

st.metric("Model Accuracy", str(round(accuracy*100,2))+"%")

st.markdown("### Feature Importance")

st.bar_chart(importance.set_index("Feature"))

st.divider()

# ================= INSIGHTS =================
st.subheader("📌 Key Insights")

st.markdown("""
• Month-to-month contracts have the highest churn risk  

• Customers with shorter tenure are more likely to leave  

• Higher monthly charges increase churn probability  

• Fiber internet users generate higher lifetime value
""")

st.subheader("🚀 Recommendations")

st.markdown("""
• Encourage long-term contracts with discounts  

• Improve onboarding experience  

• Offer loyalty rewards for long-term customers  

• Monitor high-risk customers using churn prediction
""")