import streamlit as st
import sqlite3
import os
if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()
# ---------------- DATABASE ---------------- #

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "health.db")

st.set_page_config(page_title="Profile", page_icon="👤")

st.title("👤 My Profile")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Get latest registered user
cursor.execute("""
SELECT name, email
FROM users
ORDER BY id DESC
LIMIT 1
""")

user = cursor.fetchone()

# Get latest health assessment
cursor.execute("""
SELECT age, gender, height, weight, bmi, category
FROM health_assessments
ORDER BY id DESC
LIMIT 1
""")

health = cursor.fetchone()

# Count total assessments
cursor.execute("""
SELECT COUNT(*)
FROM health_assessments
""")

total = cursor.fetchone()[0]

conn.close()

# ---------------- DISPLAY ---------------- #

if user:

    name, email = user

    st.subheader("Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Name", name)

    with col2:
        st.metric("Email", email)

else:
    st.warning("No user found.")

st.divider()

if health:

    age, gender, height, weight, bmi, category = health

    st.subheader("Latest Health Details")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Age", age)
        st.metric("Height", f"{height} cm")
        st.metric("Weight", f"{weight} kg")

    with col2:
        st.metric("Gender", gender)
        st.metric("BMI", f"{bmi:.2f}")
        st.metric("Category", category)

    st.divider()

    st.metric("Total Health Assessments", total)

else:
    st.info("No health assessment available.")

st.success("Profile loaded successfully.")
if st.button("🚪 Logout"):
    st.session_state.clear()
    st.success("Logged out successfully!")
    st.switch_page("main.py")