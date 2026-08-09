from fastapi import APIRouter

from app.models.requests import (
    CreateKnowledgeBaseRequest,
    UpdateKnowledgeBaseRequest
)

from app.services.kb_service import kb_service

router = APIRouter(prefix="/knowledge-bases", tags=["Knowledge Bases"])



@router.post("")
def create_kb(request: CreateKnowledgeBaseRequest):

    return kb_service.create(request)

@router.get("/{user_id}")
def list_kbs(user_id: str):

    return kb_service.list(user_id)

@router.get("/details/{kb_id}")
def get_kb(kb_id: str):

    return kb_service.get(kb_id)

@router.put("/{kb_id}")
def update_kb(
    kb_id: str,
    request: UpdateKnowledgeBaseRequest
):

    return kb_service.update(
        kb_id,
        request
    )

@router.delete("/{kb_id}")
def delete_kb(kb_id: str):

    kb_service.delete(kb_id)

    return {
        "message": "Knowledge Base deleted successfully"
    }



