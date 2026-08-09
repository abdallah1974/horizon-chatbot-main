import streamlit as st

from api import api


def chat_page():

    kb = st.session_state.selected_kb

    if kb is None:
        st.warning("Please select a Knowledge Base.")
        return

    left, right = st.columns([1, 3])

    # ==========================================
    # LEFT PANEL
    # ==========================================

    with left:

        st.subheader("💬 Chats")

        if st.button("➕ New Chat", use_container_width=True):

            st.session_state.conversation_id = None
            st.rerun()

        st.divider()

        sessions = api.list_sessions(kb["id"])

        for session in sessions:

            if st.button(
                session["title"],
                key=session["id"],
                use_container_width=True
            ):

                st.session_state.conversation_id = session["id"]
                st.rerun()

    # ==========================================
    # RIGHT PANEL
    # ==========================================

    with right:

        st.title(kb["name"])

        st.divider()

        if st.session_state.conversation_id:

            messages = api.get_messages(
                st.session_state.conversation_id
            )

        else:

            messages = []

        for message in messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        question = st.chat_input(
            "Ask your documents..."
        )

        if question:

            with st.chat_message("user"):

                st.markdown(question)

            response = api.chat({

                "knowledge_base_id": kb["id"],

                "user_id": st.session_state.user_id,

                "question": question,

                "session_id": st.session_state.conversation_id

            })

            st.session_state.conversation_id = response["session_id"]

            st.rerun()