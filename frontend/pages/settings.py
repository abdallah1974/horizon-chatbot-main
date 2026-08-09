import streamlit as st

from api import api


def settings_page():

    st.title("⚙️ Knowledge Base Settings")

    kb = st.session_state.selected_kb

    if kb is None:

        st.warning("Please select a Knowledge Base.")

        return

    # ---------------------------------------
    # Reload latest KB data
    # ---------------------------------------

    kb = api.get_kb(kb["id"])

    st.subheader(kb["name"])

    st.divider()

    # ---------------------------------------
    # Basic
    # ---------------------------------------

    name = st.text_input(
        "Knowledge Base Name",
        value=kb["name"]
    )

    description = st.text_area(
        "Description",
        value=kb.get("description") or ""
    )

    # ---------------------------------------
    # Prompt
    # ---------------------------------------

    system_prompt = st.text_area(
        "System Prompt",
        value=kb.get("system_prompt") or "",
        height=250
    )

    # ---------------------------------------
    # Model
    # ---------------------------------------

    models = [

        "llama-3.3-70b-versatile",

        "llama-3.1-8b-instant"

    ]

    model = st.selectbox(

        "Model",

        models,

        index=models.index(kb["model"])
        if kb["model"] in models
        else 0

    )

    # ---------------------------------------
    # Parameters
    # ---------------------------------------

    temperature = st.slider(

        "Temperature",

        0.0,

        1.0,

        float(kb["temperature"]),

        0.1

    )

    top_k = st.number_input(

        "Top K",

        min_value=1,

        max_value=20,

        value=kb["top_k"]

    )

    chunk_size = st.number_input(

        "Chunk Size",

        min_value=200,

        max_value=2000,

        value=kb["chunk_size"]

    )

    chunk_overlap = st.number_input(

        "Chunk Overlap",

        min_value=0,

        max_value=500,

        value=kb["chunk_overlap"]

    )

    st.divider()

    # ---------------------------------------
    # Save
    # ---------------------------------------

    if st.button(
        "💾 Save Settings",
        use_container_width=True
    ):

        api.update_kb(

            kb["id"],

            {

                "name": name,

                "description": description,

                "system_prompt": system_prompt,

                "model": model,

                "temperature": temperature,

                "top_k": top_k,

                "chunk_size": chunk_size,

                "chunk_overlap": chunk_overlap

            }

        )

        st.success("Settings updated successfully.")

        st.session_state.selected_kb = api.get_kb(
            kb["id"]
        )

        st.rerun()