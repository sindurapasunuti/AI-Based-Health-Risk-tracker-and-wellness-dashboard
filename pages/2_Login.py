import streamlit as st
import sqlite3

st.title("🔑 User Login")

email = st.text_input("📧 Email")
password = st.text_input("🔒 Password", type="password")

if st.button("Login"):

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        st.session_state.logged_in = True
        st.session_state.user_name = user[1]
        st.session_state.user_email = user[2]

        st.success(f"Welcome {user[1]}! 🎉")

    else:
        st.error("Invalid email or password.")