from fastapi import APIRouter

from app.models.requests import ChatRequest

from app.services.chat_service import chat_service
from app.services.rag_service import rag_service

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

@router.get("/sessions/{knowledge_base_id}")
def get_sessions(knowledge_base_id: str):

    return chat_service.list_sessions(
        knowledge_base_id
    )

@router.get("/messages/{session_id}")
def get_messages(session_id: str):

    return chat_service.get_messages(
        session_id
    )

@router.post("")
def chat(request: ChatRequest):

    # ----------------------------------------
    # Existing session or create new one
    # ----------------------------------------

    if request.session_id:

        session = chat_service.get_session(
            request.session_id
        )

    else:

        session = chat_service.create_session(
            knowledge_base_id=request.knowledge_base_id,
            user_id=request.user_id,
            title=request.question[:50]
        )

    # ----------------------------------------
    # Build history
    # ----------------------------------------

    history = chat_service.build_history(
        session["id"]
    )

    # ----------------------------------------
    # Save user message
    # ----------------------------------------

    chat_service.add_message(
        session_id=session["id"],
        role="user",
        content=request.question
    )

    # ----------------------------------------
    # Ask RAG
    # ----------------------------------------

    response = rag_service.ask(
        knowledge_base_id=request.knowledge_base_id,
        question=request.question,
        history=history
    )

    # ----------------------------------------
    # Save assistant response
    # ----------------------------------------

    chat_service.add_message(
        session_id=session["id"],
        role="assistant",
        content=response["answer"],
        sources=response["sources"]
    )

    return {
        "session_id": session["id"],
        "answer": response["answer"],
        "sources": response["sources"]
    }