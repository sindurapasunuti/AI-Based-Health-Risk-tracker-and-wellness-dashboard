import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os

# ---------------- LOGIN CHECK ---------------- #

if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

# ---------------- DATABASE ---------------- #

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "health.db")

st.set_page_config(page_title="Dashboard", page_icon="📊")

st.title("📊 AI Health & Wellness Dashboard")

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query(
    """
    SELECT *
    FROM health_assessments
    ORDER BY id
    """,
    conn
)

conn.close()

if df.empty:
    st.warning("No health assessment found.")
    st.stop()

latest = df.iloc[-1]

# ---------------- HEALTH SCORE ---------------- #

score = 100

if latest["category"] == "Underweight":
    score -= 15
elif latest["category"] == "Overweight":
    score -= 15
elif latest["category"] == "Obese":
    score -= 30

if latest["sleep"] == "Less than 5 hours":
    score -= 20
elif latest["sleep"] == "5-6 hours":
    score -= 10

if latest["water"] == "Less than 1 litre":
    score -= 15
elif latest["water"] == "1-2 litres":
    score -= 5

if latest["exercise"] == "Never":
    score -= 20
elif latest["exercise"] == "1-2 days/week":
    score -= 10

if latest["stress"] in ["Often", "Almost Always"]:
    score -= 15

score = max(score, 0)

# ---------------- CARDS ---------------- #

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("❤️ BMI", f"{latest['bmi']:.2f}")

with col2:
    st.metric("🏷️ Category", latest["category"])

with col3:
    st.metric("💚 Health Score", f"{score}/100")

st.divider()

# ---------------- CHARTS ---------------- #

st.subheader("📈 BMI Trend")

fig = px.line(
    df,
    x="id",
    y="bmi",
    markers=True,
    title="BMI Progress"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("⚖️ Weight Trend")

fig2 = px.line(
    df,
    x="id",
    y="weight",
    markers=True,
    title="Weight Progress"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("🥧 BMI Category Distribution")

category_df = (
    df["category"]
    .value_counts()
    .reset_index()
)

category_df.columns = ["Category", "Count"]

fig3 = px.pie(
    category_df,
    names="Category",
    values="Count",
    title="BMI Categories"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- LATEST DETAILS ---------------- #

st.subheader("🩺 Latest Health Details")

st.write(f"**Age:** {latest['age']}")
st.write(f"**Gender:** {latest['gender']}")
st.write(f"**Height:** {latest['height']} cm")
st.write(f"**Weight:** {latest['weight']} kg")
st.write(f"**Sleep:** {latest['sleep']}")
st.write(f"**Water Intake:** {latest['water']}")
st.write(f"**Exercise:** {latest['exercise']}")
st.write(f"**Stress:** {latest['stress']}")

if latest["medical"]:
    st.info(f"Medical Condition: {latest['medical']}")

st.divider()

# ---------------- HEALTH TIPS ---------------- #

st.subheader("💡 Today's Wellness Tips")

tips = []

if latest["category"] in ["Overweight", "Obese"]:
    tips.append("🥗 Reduce sugary and processed foods.")

if latest["sleep"] == "Less than 5 hours":
    tips.append("😴 Aim for 7–8 hours of sleep.")

if latest["exercise"] == "Never":
    tips.append("🚶 Walk for at least 30 minutes daily.")

if latest["water"] == "Less than 1 litre":
    tips.append("💧 Drink at least 2 litres of water.")

if latest["stress"] in ["Often", "Almost Always"]:
    tips.append("🧘 Practice meditation or deep breathing.")

if not tips:
    tips.append("🎉 Great job! Keep maintaining your healthy lifestyle.")

for tip in tips:
    st.write("•", tip)

st.success("Dashboard loaded successfully!")