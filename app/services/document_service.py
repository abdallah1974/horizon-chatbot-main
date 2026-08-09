from app.database.client import supabase


class DocumentService:

    def create(
        self,
        knowledge_base_id: str,
        filename: str,
        storage_path: str,
        file_size: int,
    ):

        response = (
            supabase
            .table("documents")
            .insert({
                "knowledge_base_id": knowledge_base_id,
                "filename": filename,
                "storage_path": storage_path,
                "file_size": file_size,
                "status": "PROCESSING",
                "embedding_progress": 0
            })
            .execute()
        )

        return response.data[0]

    def list(self, knowledge_base_id: str):

        response = (
            supabase
            .table("documents")
            .select("*")
            .eq("knowledge_base_id", knowledge_base_id)
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    def get(self, document_id: str):

        response = (
            supabase
            .table("documents")
            .select("*")
            .eq("id", document_id)
            .single()
            .execute()
        )

        return response.data

    def update_status(self, document_id: str, status: str):

        response = (
            supabase
            .table("documents")
            .update({
                "status": status
            })
            .eq("id", document_id)
            .execute()
        )

        return response.data[0]

    def delete(
        self,
        document_id: str
    ):

        document = self.get(document_id)

        (
            supabase
            .storage
            .from_("documents")
            .remove([document["storage_path"]])
        )

        (
            supabase
            .table("documents")
            .delete()
            .eq("id", document_id)
            .execute()
        )

        return document

    def update_status(
        self,
        document_id: str,
        status: str
    ):

        response = (
            supabase
            .table("documents")
            .update({
                "status": status
            })
            .eq("id", document_id)
            .execute()
        )

        return response.data[0]
    
    def get(
        self,
        document_id: str
    ):

        response = (
            supabase
            .table("documents")
            .select("*")
            .eq("id", document_id)
            .single()
            .execute()
        )

        return response.data
    def update_progress(
        self,
        document_id: str,
        progress: int
    ):

        (
            supabase
            .table("documents")
            .update({
                "embedding_progress": progress
            })
            .eq("id", document_id)
            .execute()
        )

document_service = DocumentService()