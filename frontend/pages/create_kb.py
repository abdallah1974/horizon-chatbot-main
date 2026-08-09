import streamlit as st

from api import api


def create_kb_page():

    st.title("➕ Create Knowledge Base")

    if not st.session_state.user_id:
        st.warning("Please enter your User ID from the Dashboard first.")
        return

    with st.form("create_kb"):

        name = st.text_input("Knowledge Base Name")

        description = st.text_area("Description")

        st.subheader("AI Settings")

        system_prompt = st.text_area(
            "System Prompt",
            height=180,
            value="""You are a helpful AI assistant.
Answer ONLY using the uploaded documents.
If the answer isn't found, politely say so."""
        )

        temperature = st.slider(
            "Temperature",
            0.0,
            1.0,
            0.3,
            0.1
        )

        top_k = st.number_input(
            "Top K",
            1,
            20,
            5
        )

        chunk_size = st.number_input(
            "Chunk Size",
            200,
            3000,
            800
        )

        chunk_overlap = st.number_input(
            "Chunk Overlap",
            0,
            500,
            150
        )

        submitted = st.form_submit_button("Create")

    if submitted:

        try:

            kb = api.create_kb({

                "user_id": st.session_state.user_id,

                "name": name,

                "description": description,

                "system_prompt": system_prompt,

                "model": "llama-3.3-70b-versatile",

                "temperature": temperature,

                "top_k": top_k,

                "chunk_size": chunk_size,

                "chunk_overlap": chunk_overlap

            })

            st.success("Knowledge Base created successfully!")

            st.json(kb)

        except Exception as e:

            st.error(str(e))