from app.database.client import supabase


class ChatService:

    # -------------------------------------------------
    # Sessions
    # -------------------------------------------------

    def create_session(
        self,
        knowledge_base_id: str,
        user_id: str,
        title: str | None = None
    ):

        response = (
            supabase
            .table("chat_sessions")
            .insert({
                "knowledge_base_id": knowledge_base_id,
                "user_id": user_id,
                "title": title or "New Chat"
            })
            .execute()
        )

        return response.data[0]

    def get_session(
        self,
        session_id: str
    ):

        response = (
            supabase
            .table("chat_sessions")
            .select("*")
            .eq("id", session_id)
            .single()
            .execute()
        )

        return response.data

    def list_sessions(
        self,
        knowledge_base_id: str
    ):

        response = (
            supabase
            .table("chat_sessions")
            .select("*")
            .eq("knowledge_base_id", knowledge_base_id)
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    def delete_session(
        self,
        session_id: str
    ):

        (
            supabase
            .table("chat_sessions")
            .delete()
            .eq("id", session_id)
            .execute()
        )

    # -------------------------------------------------
    # Messages
    # -------------------------------------------------

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
        sources: list | None = None
    ):

        response = (
            supabase
            .table("messages")
            .insert({
                "session_id": session_id,
                "role": role,
                "content": content,
                "sources": sources
            })
            .execute()
        )

        # Touch the session so it can be ordered by latest activity
        (
            supabase
            .table("chat_sessions")
            .update({})
            .eq("id", session_id)
            .execute()
        )

        return response.data[0]

    def get_messages(
        self,
        session_id: str,
        limit: int | None = None
    ):

        query = (
            supabase
            .table("messages")
            .select("*")
            .eq("session_id", session_id)
            .order("created_at")
        )

        if limit is not None:
            query = query.limit(limit)

        response = query.execute()

        return response.data

    # -------------------------------------------------
    # Build History
    # -------------------------------------------------

    def build_history(
        self,
        session_id: str,
        limit: int = 10
    ):

        messages = self.get_messages(
            session_id=session_id,
            limit=limit
        )

        history = "\n".join(
            f"{message['role'].capitalize()}: {message['content']}"
            for message in messages
        )

        return history


chat_service = ChatService()