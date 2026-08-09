import streamlit as st


def kb_card(kb):

    with st.container(border=True):

        st.subheader(kb["name"])

        st.write(kb.get("description") or "No description")

        col1, col2 = st.columns(2)

        col1.metric("Status", kb["status"])

        documents = kb.get("documents_count", 0)
        col2.metric("Documents", documents)

        if st.button("Open", key=kb["id"]):

            st.session_state.selected_kb = kb

            st.success(f"Selected: {kb['name']}")

            st.rerun()  