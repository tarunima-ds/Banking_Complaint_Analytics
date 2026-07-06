import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# -------------------------------
# Database Connection
# -------------------------------
DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/banking_analytics"

engine = create_engine(DATABASE_URL)

st.set_page_config(
    page_title="Banking Complaint Analytics",
    layout="wide"
)

st.title("🏦 Banking Complaint Analytics Dashboard")

# -------------------------------
# Load Data
# -------------------------------
query = "SELECT * FROM complaints"

df = pd.read_sql(query, engine)

# -------------------------------
# KPI Cards
# -------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Complaints", len(df))

with col2:
    st.metric(
        "Average Resolution Days",
        round(df["resolution_days"].mean(), 2)
    )

with col3:
    st.metric(
        "Resolved Complaints",
        (df["status"] == "Resolved").sum()
    )

st.divider()

# -------------------------------
# Complaint Status
# -------------------------------
st.subheader("Complaint Status")

status = (
    df.groupby("status")
      .size()
      .reset_index(name="Complaints")
)

st.bar_chart(status.set_index("status"))

# -------------------------------
# Complaints by Category
# -------------------------------
st.subheader("Complaints by Category")

category = (
    df.groupby("category")
      .size()
      .sort_values(ascending=False)
)

st.bar_chart(category)

# -------------------------------
# Complaints by State
# -------------------------------
st.subheader("Complaints by State")

state = (
    df.groupby("state")
      .size()
      .sort_values(ascending=False)
      .head(10)
)

st.bar_chart(state)

# -------------------------------
# Top Banks
# -------------------------------
st.subheader("Top Banks")

banks = (
    df.groupby("bank")
      .size()
      .sort_values(ascending=False)
      .head(10)
)

st.bar_chart(banks)

# -------------------------------
# Monthly Complaint Trend
# -------------------------------
st.subheader("Monthly Complaint Trend")

df["complaint_date"] = pd.to_datetime(df["complaint_date"])

trend = (
    df.groupby(df["complaint_date"].dt.to_period("M"))
      .size()
)

trend.index = trend.index.astype(str)

st.line_chart(trend)

# -------------------------------
# Data Preview
# -------------------------------
st.subheader("Sample Data")

st.dataframe(df.head(20), use_container_width=True)