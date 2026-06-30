import streamlit as st
import sqlite3
import os
if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()
# ---------------- DATABASE ---------------- #

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "health.db")

st.set_page_config(page_title="AI Recommendations", page_icon="🤖")

st.title("🤖 AI Health Recommendations")
st.write("Personalized wellness suggestions based on your latest health assessment.")

# ---------------- FETCH LATEST RECORD ---------------- #

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
SELECT age, gender, height, weight, bmi, category,
       sleep, water, exercise, stress, medical
FROM health_assessments
ORDER BY id DESC
LIMIT 1
""")

record = cursor.fetchone()

conn.close()

# ---------------- NO RECORD ---------------- #

if record is None:
    st.warning("⚠️ No health assessment found.")
    st.info("Please complete the Health Assessment first.")
    st.stop()

# ---------------- UNPACK DATA ---------------- #

age, gender, height, weight, bmi, category, sleep, water, exercise, stress, medical = record

# ---------------- SUMMARY ---------------- #

st.subheader("📋 Health Summary")

col1, col2 = st.columns(2)

with col1:
    st.metric("Age", age)
    st.metric("BMI", f"{bmi:.2f}")

with col2:
    st.metric("Gender", gender)
    st.metric("BMI Category", category)

st.divider()

# ---------------- AI RECOMMENDATIONS ---------------- #

st.subheader("🧠 Personalized Recommendations")

# BMI
if category == "Underweight":
    st.warning(
        "🍎 You are underweight. Increase your intake of protein, dairy products, nuts and healthy calories."
    )

elif category == "Normal Weight":
    st.success(
        "✅ Great job! Your BMI is in the healthy range. Continue your balanced lifestyle."
    )

elif category == "Overweight":
    st.warning(
        "🏃 Your BMI is above the healthy range. Reduce sugary foods, walk daily and exercise regularly."
    )

else:
    st.error(
        "⚠️ Your BMI indicates obesity. Please consult a healthcare professional for a personalized plan."
    )

# Sleep

if sleep == "Less than 5 hours":
    st.warning(
        "😴 Sleep is very important. Aim for 7–8 hours every night."
    )

elif sleep == "5-6 hours":
    st.info(
        "💤 Try increasing your sleep by 1–2 hours."
    )

else:
    st.success(
        "😴 Your sleep duration is healthy."
    )

# Water

if water == "Less than 1 litre":
    st.warning(
        "💧 Drink at least 2–3 litres of water every day."
    )

elif water == "1-2 litres":
    st.info(
        "💧 Try drinking a little more water daily."
    )

else:
    st.success(
        "💧 Excellent hydration!"
    )

# Exercise

if exercise == "Never":
    st.warning(
        "🏃 Start with a 20–30 minute walk every day."
    )

elif exercise == "1-2 days/week":
    st.info(
        "💪 Try exercising at least 3–5 days per week."
    )

elif exercise == "3-5 days/week":
    st.success(
        "💪 Great! Keep maintaining your exercise routine."
    )

else:
    st.success(
        "🏆 Excellent! Daily exercise is very beneficial."
    )

# Stress

if stress == "Often" or stress == "Almost Always":
    st.warning(
        "🧘 High stress detected. Practice meditation, yoga, breathing exercises or spend time relaxing."
    )

else:
    st.success(
        "😊 Your stress level looks manageable."
    )

# Medical

if medical.strip() != "":
    st.info(f"🩺 Existing Medical Condition: {medical}")

st.divider()

# ---------------- DAILY WELLNESS PLAN ---------------- #

st.subheader("🌿 Daily Wellness Plan")

st.markdown("""
✅ Eat more fruits and vegetables.

✅ Drink 2–3 litres of water every day.

✅ Sleep for 7–8 hours.

✅ Exercise for at least 30 minutes.

✅ Avoid junk food and sugary drinks.

✅ Reduce stress through meditation or yoga.

✅ Get regular health checkups.

✅ Maintain a healthy body weight.
""")

st.divider()

st.success("🎉 Your personalized wellness recommendations have been generated successfully!")

st.caption("⚠️ This application provides general wellness guidance and is not a substitute for professional medical advice.")