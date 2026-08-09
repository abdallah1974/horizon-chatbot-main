import streamlit as st

from auth import logout

def render_sidebar():

    # -----------------------------------------
    # Hide Streamlit automatic page navigation
    # -----------------------------------------

    st.markdown(
        """
        <style>

        /* Hide Streamlit's automatic pages menu */
        [data-testid="stSidebarNav"] {
            display: none;
        }

        /* Remove unnecessary top spacing */
        section[data-testid="stSidebar"] > div {
            padding-top: 1rem;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------------
    # Logo / Brand
    # -----------------------------------------

    st.sidebar.markdown(
        """
        <div style="
            display:flex;
            align-items:center;
            gap:10px;
            margin-bottom:25px;
        ">
            <span style="font-size:32px;">📚</span>
            <span style="
                font-size:25px;
                font-weight:700;
            ">
                RAG SaaS
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.divider()

    # -----------------------------------------
    # Navigation
    # -----------------------------------------

    st.sidebar.markdown(
        "### Navigation"
    )

    page = st.sidebar.radio(
        "",
        [
            "Dashboard",
            "Create Knowledge Base",
            "Upload",
            "Chat",
            "Settings"
        ],
        key="navigation"
    )

    return page

st.sidebar.divider()

user = st.session_state.get("user")

if user:

    st.sidebar.caption(
        f"Logged in as: {user.email}"
    )

    if st.sidebar.button(
        "🚪 Logout",
        use_container_width=True
    ):

        logout()