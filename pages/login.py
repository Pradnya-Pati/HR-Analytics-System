import streamlit as st
from utils.database import conn

cursor = conn.cursor()

st.set_page_config(
    page_title="HR Login",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 HR Analytics Login")

st.markdown("---")

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

login_btn = st.button("Login")

if login_btn:

    cursor.execute('''
    SELECT * FROM users
    WHERE username=? AND password=?
    ''', (username, password))

    user = cursor.fetchone()

    if user:

        st.success("Login Successful ✅")

        st.session_state.logged_in = True
        st.session_state.username = username

    else:
        st.error("Invalid Username or Password")