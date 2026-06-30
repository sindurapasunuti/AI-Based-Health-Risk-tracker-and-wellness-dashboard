import streamlit as st
from database.db import create_database

# Create database and tables
create_database()

st.set_page_config(
    page_title="AI Health & Wellness Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 AI Health & Wellness Assistant")

st.markdown("""
Welcome to the **AI Health & Wellness Assistant**.

This application helps users:
- 📊 Calculate BMI
- ❤️ Assess overall health
- 🤖 Get AI-powered wellness recommendations
- 📝 Track health history
- 🌿 Improve daily lifestyle habits
""")

st.info("👈 Use the sidebar to navigate through the application.")

st.subheader("💡 Daily Health Tip")
st.success("Drink at least 8 glasses of water daily and aim for 7–8 hours of sleep.")