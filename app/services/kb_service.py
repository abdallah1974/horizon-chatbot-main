from app.database.client import supabase

from app.core.default_prompt import DEFAULT_SYSTEM_PROMPT

from app.models.requests import (
    CreateKnowledgeBaseRequest,
    UpdateKnowledgeBaseRequest,
)


class KBService:

    # -------------------------------------------------
    # Create
    # -------------------------------------------------

    def create(
        self,
        request: CreateKnowledgeBaseRequest
    ):

        data = request.model_dump(exclude_none=True)

        data.setdefault("status", "EMPTY")
        data.setdefault("system_prompt", DEFAULT_SYSTEM_PROMPT)
        data.setdefault("model", "llama-3.3-70b-versatile")
        data.setdefault("temperature", 0.3)
        data.setdefault("top_k", 5)
        data.setdefault("chunk_size", 800)
        data.setdefault("chunk_overlap", 150)

        response = (
            supabase
            .table("knowledge_bases")
            .insert(data)
            .execute()
        )

        return response.data[0]

    # -------------------------------------------------
    # List
    # -------------------------------------------------

    def list(self, user_id: str):

        response = (
            supabase
            .table("knowledge_bases")
            .select("*")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    def refresh_status(self, kb_id: str):

        response = (
            supabase
            .table("documents")
            .select("status")
            .eq("knowledge_base_id", kb_id)
            .execute()
        )

        documents = response.data

        if not documents:

            status = "EMPTY"

        else:

            ready = sum(
                d["status"] == "READY"
                for d in documents
            )

            processing = sum(
                d["status"] == "PROCESSING"
                for d in documents
            )

            if processing > 0:
                status = "PROCESSING"

            elif ready > 0:
                status = "READY"

            else:
                status = "EMPTY"

        (
            supabase
            .table("knowledge_bases")
            .update({
                "status": status
            })
            .eq("id", kb_id)
            .execute()
        )
    # -------------------------------------------------
    # Get
    # -------------------------------------------------

    def get(self, kb_id: str):

        response = (
            supabase
            .table("knowledge_bases")
            .select("*")
            .eq("id", kb_id)
            .single()
            .execute()
        )

        return response.data

    # -------------------------------------------------
    # Update
    # -------------------------------------------------

    def update(
        self,
        kb_id: str,
        request: UpdateKnowledgeBaseRequest
    ):

        data = request.model_dump(exclude_none=True)

        response = (
            supabase
            .table("knowledge_bases")
            .update(data)
            .eq("id", kb_id)
            .execute()
        )

        return response.data[0]

    def update_status(
        self,
        kb_id: str,
        status: str
    ):

        (
            supabase
            .table("knowledge_bases")
            .update({
                "status": status
            })
            .eq("id", kb_id)
            .execute()
        )   

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete(self, kb_id: str):

        (
            supabase
            .table("knowledge_bases")
            .delete()
            .eq("id", kb_id)
            .execute()
        )


kb_service = KBService()