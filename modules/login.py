import streamlit as st

# =========================
# LOGIN PAGE
# =========================

def show_login():

    st.markdown(
        "# 🔐 Smart Grid Login"
    )

    st.write(
        "Secure AI Monitoring Access"
    )

    username = st.text_input(
        "👤 Username"
    )

    password = st.text_input(
        "🔑 Password",
        type="password"
    )

    login_button = st.button(
        "Login"
    )

    if login_button:

        if (

            username == "admin"
            and
            password == "admin123"

        ):

            st.session_state.logged_in = True

            st.success(
                "✅ Login Successful"
            )

            st.rerun()

        else:

            st.error(
                "❌ Invalid Username or Password"
            )