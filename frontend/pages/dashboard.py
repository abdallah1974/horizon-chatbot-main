import streamlit as st

from api import api

from components.cards import kb_card


def dashboard_page():

    st.title("📚 Knowledge Bases")

    st.write("Manage your AI assistants.")

    st.divider()

    # -------------------------
    # User ID
    # -------------------------

    user_id = st.text_input(
        "User ID",
        value=st.session_state.user_id
    )

    if user_id:

        st.session_state.user_id = user_id

    if not st.session_state.user_id:

        st.info("Enter your User ID.")

        return

    # -------------------------
    # Refresh
    # -------------------------

    if st.button("🔄 Refresh"):

        st.rerun()

    # -------------------------
    # Load KBs
    # -------------------------

    try:

        knowledge_bases = api.list_kbs(
            st.session_state.user_id
        )

    except Exception as e:

        st.error(str(e))

        return

    if len(knowledge_bases) == 0:

        st.warning("No Knowledge Bases found.")

        return

    # -------------------------
    # Cards
    # -------------------------

    cols = st.columns(2)

    for index, kb in enumerate(knowledge_bases):

        documents = api.list_documents(kb["id"])

        ready_documents = [
            d for d in documents
            if d["status"] == "READY"
        ]

        kb["documents_count"] = len(ready_documents)

        with cols[index % 2]:

            kb_card(kb) 

    # -------------------------
    # Current Selection
    # -------------------------

    if st.session_state.selected_kb:

        st.divider()

        st.success(

            f"Selected Knowledge Base: **{st.session_state.selected_kb['name']}**"

        )