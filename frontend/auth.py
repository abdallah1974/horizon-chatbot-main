import streamlit as st

from supabase_client import supabase


def login(email: str, password: str):

    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    session = response.session
    user = response.user

    if not session or not user:
        raise Exception("Login failed.")

    st.session_state.authenticated = True
    st.session_state.access_token = session.access_token
    st.session_state.refresh_token = session.refresh_token
    st.session_state.user = user
    st.session_state.user_id = user.id


def register(email: str, password: str):

    response = supabase.auth.sign_up({
        "email": email,
        "password": password
    })

    return response


def logout():

    try:
        supabase.auth.sign_out()
    except Exception:
        pass

    st.session_state.authenticated = False
    st.session_state.access_token = None
    st.session_state.refresh_token = None
    st.session_state.user = None
    st.session_state.user_id = None
    st.session_state.selected_kb = None

    st.rerun()