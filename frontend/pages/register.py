import streamlit as st

from auth import register


def register_page():

    st.title("📝 Create Account")

    st.subheader("Create your RAG SaaS account")

    with st.form("register_form"):

        email = st.text_input(
            "Email",
            placeholder="you@example.com"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="At least 6 characters"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

        if submitted:

            if not email or not password:

                st.error(
                    "Please fill in all required fields."
                )

                return

            if password != confirm_password:

                st.error(
                    "Passwords do not match."
                )

                return

            if len(password) < 6:

                st.error(
                    "Password must contain at least 6 characters."
                )

                return

            try:

                response = register(
                    email=email,
                    password=password
                )

                # If Supabase email confirmation is enabled,
                # there may be no active session yet.

                if response.session:

                    st.success(
                        "Account created successfully!"
                    )

                    st.session_state.auth_page = "login"

                    st.rerun()

                else:

                    st.success(
                        "Account created! "
                        "Please check your email to confirm your account, "
                        "then login."
                    )

            except Exception as e:

                st.error(
                    f"Registration failed: {str(e)}"
                )

    st.divider()

    if st.button(
        "Already have an account? Login",
        use_container_width=True
    ):

        st.session_state.auth_page = "login"

        st.rerun()