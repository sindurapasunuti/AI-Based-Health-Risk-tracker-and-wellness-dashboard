import streamlit as st
import sqlite3
if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()
st.title("❤️ Health Assessment")

st.write("Please fill in your health details.")

# Personal Information
age = st.number_input("Age", min_value=1, max_value=120)

gender = st.selectbox(
    "Gender",
    ["Male", "Female", "Other"]
)

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0
)

weight = st.number_input(
    "Weight (kg)",
    min_value=10.0,
    max_value=300.0
)

# Lifestyle Information
sleep = st.selectbox(
    "How many hours do you usually sleep?",
    [
        "Less than 5 hours",
        "5-6 hours",
        "7-8 hours",
        "More than 8 hours"
    ]
)

water = st.selectbox(
    "Daily Water Intake",
    [
        "Less than 1 litre",
        "1-2 litres",
        "More than 2 litres"
    ]
)

exercise = st.selectbox(
    "Exercise Frequency",
    [
        "Never",
        "1-2 days/week",
        "3-5 days/week",
        "Daily"
    ]
)

stress = st.selectbox(
    "How often do you feel stressed?",
    [
        "Rarely",
        "Sometimes",
        "Often",
        "Almost Always"
    ]
)

medical = st.text_area("Existing Medical Conditions (Optional)")

# Analyze Button
if st.button("Analyze Health"):

    # BMI Calculation
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    # BMI Category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal Weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    # Save to Database
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO health_assessments
        (age, gender, height, weight, bmi, category, sleep, water, exercise, stress, medical)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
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
    ))

    conn.commit()
    conn.close()

    # Display Report
    st.subheader("📊 Health Report")

    st.write(f"### BMI: {bmi:.2f}")
    st.write(f"### BMI Category: {category}")

    st.subheader("🤖 AI Health Recommendations")

    # BMI Advice
    if category == "Underweight":
        st.warning("🍎 Your BMI is low. Eat a nutritious, balanced diet and consult a healthcare professional if needed.")
    elif category == "Normal Weight":
        st.success("✅ Your BMI is within the healthy range. Keep maintaining your lifestyle.")
    elif category == "Overweight":
        st.warning("🏃 Consider regular exercise and reducing high-sugar and high-fat foods.")
    else:
        st.error("⚠️ Your BMI is high. Consider consulting a healthcare professional for personalized advice.")

    # Sleep Advice
    if sleep == "Less than 5 hours":
        st.warning("😴 Try to sleep at least 7–8 hours each night.")
    elif sleep == "5-6 hours":
        st.info("😴 Getting a little more sleep may improve your health.")
    else:
        st.success("😴 Your sleep duration looks good.")

    # Water Advice
    if water == "Less than 1 litre":
        st.warning("💧 Increase your daily water intake.")
    elif water == "1-2 litres":
        st.info("💧 Try to drink a little more water if possible.")
    else:
        st.success("💧 Great! You're staying well hydrated.")

    # Exercise Advice
    if exercise == "Never":
        st.warning("🏃 Start with a 20–30 minute walk every day.")
    elif exercise == "1-2 days/week":
        st.info("🏃 Try exercising at least 3–5 days a week.")
    else:
        st.success("🏃 Great job maintaining regular physical activity!")

    # Stress Advice
    if stress in ["Often", "Almost Always"]:
        st.warning("🧘 Consider meditation, yoga, deep breathing, or taking regular breaks to manage stress.")
    else:
        st.success("😊 Your stress level appears manageable.")

    # Medical Conditions
    if medical.strip():
        st.info(f"🩺 Existing Medical Condition(s): {medical}")

    st.success("🎉 Health Assessment Completed Successfully!")