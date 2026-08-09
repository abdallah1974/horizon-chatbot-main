from typing import List

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    BackgroundTasks
)

from app.services.upload_service import upload_service
from app.workers.embedding_worker import embedding_worker
from app.services.embedding_service import embedding_service
from app.services.kb_service import kb_service

router = APIRouter(
    prefix="/knowledge-bases",
    tags=["Upload"]
)

from app.services.document_service import document_service

@router.delete("/{document_id}")
def delete_document(document_id: str):

    document = document_service.get(document_id)

    embedding_service.delete_document(
        knowledge_base_id=document["knowledge_base_id"],
        document_id=document_id
    )

    document_service.delete(document_id)

    kb_service.refresh_status(
        document["knowledge_base_id"]
    )

    return {
        "message": "Document deleted successfully"
    }

@router.get("/{kb_id}/documents")
def list_documents(kb_id: str):

    return document_service.list(kb_id)

@router.post("/{kb_id}/upload")
async def upload_documents(

    kb_id: str,

    user_id: str,

    background_tasks: BackgroundTasks,

    files: List[UploadFile] = File(...)
):

    uploaded = []

    for file in files:

        document = upload_service.upload(
            user_id=user_id,
            knowledge_base_id=kb_id,
            file=file
        )

        background_tasks.add_task(
            embedding_worker.process,
            document["id"]
        )

        uploaded.append(document)

    return {
        "message": "Documents uploaded successfully.",
        "documents": uploaded
    }