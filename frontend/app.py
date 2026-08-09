import streamlit as st

from components.sidebar import render_sidebar

from pages.dashboard import dashboard_page
from pages.create_kb import create_kb_page
from pages.upload import upload_page
from pages.chat import chat_page
from pages.settings import settings_page
from pages.login import login_page
from pages.register import register_page


st.set_page_config(
    page_title="RAG SaaS",
    layout="wide"
)


# =====================================================
# Session State
# =====================================================

if "authenticated" not in st.session_state:

    st.session_state.authenticated = False


if "access_token" not in st.session_state:

    st.session_state.access_token = None


if "refresh_token" not in st.session_state:

    st.session_state.refresh_token = None


if "user" not in st.session_state:

    st.session_state.user = None


if "user_id" not in st.session_state:

    st.session_state.user_id = None


if "selected_kb" not in st.session_state:

    st.session_state.selected_kb = None


if "auth_page" not in st.session_state:

    st.session_state.auth_page = "login"


# =====================================================
# Authentication
# =====================================================

if not st.session_state.authenticated:

    if st.session_state.auth_page == "register":

        register_page()

    else:

        login_page()

    st.stop()


# =====================================================
# Authenticated Application
# =====================================================

page = render_sidebar()


if page == "Dashboard":

    dashboard_page()


elif page == "Create Knowledge Base":

    create_kb_page()


elif page == "Upload":

    upload_page()


elif page == "Chat":

    chat_page()


elif page == "Settings":

    settings_page()