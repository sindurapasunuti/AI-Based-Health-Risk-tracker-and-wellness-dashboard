import streamlit as st
import sqlite3

st.title("📝 User Registration")

name = st.text_input("Full Name")
email = st.text_input("Email")
password = st.text_input("Password", type="password")
confirm_password = st.text_input("Confirm Password", type="password")

if st.button("Register"):

    if name == "" or email == "" or password == "" or confirm_password == "":
        st.error("Please fill all fields.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:
        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(name,email,password) VALUES(?,?,?)",
                (name, email, password)
            )

            conn.commit()
            st.success("Registration Successful! 🎉")

        except sqlite3.IntegrityError:
            st.error("Email already exists.")

        conn.close()