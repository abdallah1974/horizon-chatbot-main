import streamlit as st

from auth import login


def login_page():

    st.title("🔐 RAG SaaS")

    st.subheader("Welcome back")

    st.write("Login to access your Knowledge Bases.")

    with st.form("login_form"):

        email = st.text_input(
            "Email",
            placeholder="you@example.com"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Your password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submitted:

            if not email or not password:

                st.error(
                    "Please enter your email and password."
                )

                return

            try:

                login(
                    email=email,
                    password=password
                )

                st.success("Login successful!")

                st.rerun()

            except Exception as e:

                st.error(
                    f"Login failed: {str(e)}"
                )

    st.divider()

    st.write("Don't have an account?")

    if st.button(
        "Create an account",
        use_container_width=True
    ):

        st.session_state.auth_page = "register"

        st.rerun()