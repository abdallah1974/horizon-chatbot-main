import streamlit as st
import time

from api import api


def upload_page():

    st.title("📄 Upload Documents")

    kb = st.session_state.selected_kb

    if kb is None:
        st.warning("Please select a Knowledge Base first.")
        return

    # Always get latest documents
    documents = api.list_documents(kb["id"])

    ready_documents = [
        d for d in documents
        if d["status"] == "READY"
    ]

    processing_documents = [
        d for d in documents
        if d["status"] == "PROCESSING"
    ]

    failed_documents = [
        d for d in documents
        if d["status"] == "FAILED"
    ]

    # -------------------------
    # Header
    # -------------------------

    col1, col2 = st.columns([4, 1])

    with col1:
        st.subheader(kb["name"])
        st.caption(kb.get("description") or "No description")

    with col2:
        st.metric("Ready Files", len(ready_documents))

    # -------------------------
    # Progress
    # -------------------------

    total = len(documents)

    if total > 0:


        progress = max(
            d["embedding_progress"]
            for d in documents
        )

        st.progress(progress / 100)

        st.write(f"{progress}%")

        st.caption(
            f"{len(ready_documents)}/{total} files are ready"
        )

        if processing_documents:
            st.info("Processing documents...")

        elif len(ready_documents) == total:
            st.success("✅ All documents are ready!")

        elif failed_documents:
            st.error(f"{len(failed_documents)} document(s) failed.")

    st.divider()

    # -------------------------
    # Upload
    # -------------------------

    uploaded_files = st.file_uploader(
        "Choose files",
        type=["pdf", "docx", "txt", "md"],
        accept_multiple_files=True
    )

    if st.button("Upload"):

        if not uploaded_files:
            st.warning("Please select files.")
            return

        try:

            api.upload_documents(
                kb_id=kb["id"],
                user_id=st.session_state.user_id,
                files=uploaded_files
            )

            st.success("Upload started...")

            st.rerun()

        except Exception as e:

            st.error(str(e))

    st.divider()

    # -------------------------
    # Documents
    # -------------------------

    st.subheader("Uploaded Documents")

    if not documents:

        st.info("No documents uploaded.")

    else:

       for document in documents:

            col1, col2, col3, col4 = st.columns([5, 2, 2, 1])

            with col1:
                st.write(document["filename"])

            with col2:
                st.write(document["status"])

            with col3:
                st.write(document["created_at"])

            with col4:

                delete_clicked = st.button(
                    "🗑️",
                    key=f"delete_{document['id']}"
                )

                if delete_clicked:

                    try:

                        result = api.delete_document(
                            document["id"]
                        )

                        st.success(
                            f"{document['filename']} deleted successfully."
                        )

                        # Refresh the document list
                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Delete failed: {str(e)}"
                        )

    # -------------------------
    # Auto Refresh
    # -------------------------

    if processing_documents:
        time.sleep(2)
        st.rerun()