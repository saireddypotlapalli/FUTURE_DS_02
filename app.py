import streamlit as st

from utils.data_loader import load_data
from analysis.churn_analysis import calculate_kpis
from analysis.cohort_analysis import cohort_retention
from analysis.clv_analysis import clv_analysis
from analysis.segmentation import customer_segments
from ml.churn_model import train_model
from components.charts import *

st.set_page_config(
    page_title="SaaS Customer Analytics",
    layout="wide"
)

st.title("🚀 SaaS Customer Churn & Retention Dashboard")

# Load data
df = load_data()

# Sidebar filter
contract_filter = st.sidebar.selectbox(
    "Contract Type",
    ["All"] + list(df["Contract"].unique())
)

if contract_filter != "All":
    df = df[df["Contract"] == contract_filter]

# KPI metrics
total_customers, churn_rate, avg_tenure, avg_revenue, total_revenue = calculate_kpis(df)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Customers", total_customers)
col2.metric("Churn Rate", str(churn_rate)+"%")
col3.metric("Avg Tenure", avg_tenure)
col4.metric("Avg Monthly Revenue", avg_revenue)
col5.metric("Total Revenue", total_revenue)

st.markdown("---")

# Churn distribution
st.subheader("Customer Churn Overview")

st.plotly_chart(churn_pie(df), use_container_width=True)

st.markdown("---")

# Cohort retention
st.subheader("📊 Cohort Retention Analysis")

cohort = cohort_retention(df)

st.plotly_chart(retention_heatmap(cohort))

st.markdown("---")

# CLV analysis
st.subheader("💰 Customer Lifetime Value")

avg_clv, clv_contract, clv_internet = clv_analysis(df)

st.metric("Average CLV", round(avg_clv,2))

col6, col7 = st.columns(2)

col6.plotly_chart(clv_bar(clv_contract), use_container_width=True)

col7.plotly_chart(internet_clv_chart(clv_internet), use_container_width=True)

st.markdown("---")

# Customer segmentation
st.subheader("👥 Customer Segmentation")

segments = customer_segments(df)

st.plotly_chart(segment_chart(segments), use_container_width=True)

st.markdown("---")

# ML model
st.subheader("🤖 Churn Prediction Model")

model, accuracy, importance = train_model(df)

st.success("Model trained successfully")

st.metric("Model Accuracy", str(round(accuracy*100,2))+"%")

st.markdown("### Feature Importance")

st.bar_chart(importance.set_index("Feature"))

st.markdown("---")

# Insights
st.subheader("📌 Key Insights")

st.write("• Month-to-month contracts show highest churn risk")

st.write("• Customers with shorter tenure churn faster")

st.write("• Higher monthly charges correlate with churn")

st.write("• Fiber internet customers generate higher lifetime value")

st.subheader("🚀 Recommendations")

st.write("• Offer incentives for yearly plans")

st.write("• Improve onboarding experience")

st.write("• Provide loyalty rewards for long-term customers")