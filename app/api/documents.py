from fastapi import APIRouter, HTTPException

from app.services.document_service import document_service
from app.services.kb_service import kb_service
from app.services.embedding_service import embedding_service


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.delete("/{document_id}")
def delete_document(document_id: str):

    # Get document first
    document = document_service.get(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    knowledge_base_id = document["knowledge_base_id"]

    # -----------------------------------------
    # Delete vectors from Chroma
    # -----------------------------------------

    embedding_service.delete_document(
        knowledge_base_id=knowledge_base_id,
        document_id=document_id
    )

    # -----------------------------------------
    # Delete document from Supabase
    # -----------------------------------------

    document_service.delete(document_id)

    # -----------------------------------------
    # Update KB status
    # -----------------------------------------

    kb_service.refresh_status(
        knowledge_base_id
    )

    return {
        "message": "Document deleted successfully"
    }