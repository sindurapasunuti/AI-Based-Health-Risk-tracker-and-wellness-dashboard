import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os
if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()
# ---------------- DATABASE ---------------- #

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "health.db")

st.set_page_config(page_title="Health History", page_icon="📈")

st.title("📈 Health History")

# ---------------- FETCH DATA ---------------- #

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("""
SELECT
id,
age,
gender,
height,
weight,
bmi,
category,
sleep,
water,
exercise,
stress,
medical
FROM health_assessments
ORDER BY id
""", conn)

conn.close()

# ---------------- NO DATA ---------------- #

if df.empty:
    st.warning("No health history found.")
    st.stop()

# ---------------- LATEST SUMMARY ---------------- #

latest = df.iloc[-1]

st.subheader("🩺 Latest Health Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("BMI", f"{latest['bmi']:.2f}")

with col2:
    st.metric("Category", latest["category"])

with col3:
    st.metric("Weight", f"{latest['weight']} kg")

st.divider()

# ---------------- TABLE ---------------- #

st.subheader("📋 Assessment Records")

st.dataframe(
    df.drop(columns=["medical"]),
    use_container_width=True
)

st.divider()

# ---------------- BMI GRAPH ---------------- #

st.subheader("📈 BMI Trend")

fig1 = px.line(
    df,
    x="id",
    y="bmi",
    markers=True,
    title="BMI Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- WEIGHT GRAPH ---------------- #

st.subheader("⚖️ Weight Trend")

fig2 = px.line(
    df,
    x="id",
    y="weight",
    markers=True,
    title="Weight Over Time"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- BMI CATEGORY ---------------- #

st.subheader("🥗 BMI Category Distribution")

category_count = (
    df["category"]
    .value_counts()
    .reset_index()
)

category_count.columns = ["Category", "Count"]

fig3 = px.pie(
    category_count,
    values="Count",
    names="Category",
    title="BMI Categories"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- HEALTH HABITS ---------------- #

st.subheader("💧 Latest Health Habits")

st.write(f"😴 **Sleep:** {latest['sleep']}")
st.write(f"💧 **Water Intake:** {latest['water']}")
st.write(f"🏃 **Exercise:** {latest['exercise']}")
st.write(f"🧘 **Stress Level:** {latest['stress']}")

if latest["medical"]:
    st.info(f"🩺 Medical Condition: {latest['medical']}")

st.success("Health history loaded successfully!")