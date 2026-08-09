# from fastapi import FastAPI
# from pydantic import BaseModel
# from uuid import uuid4
# from core.config import settings

# from app1 import HorizonRAG

# app = FastAPI(
#     title="Horizon RAG API"
# )

# rag = HorizonRAG()

# # ======================================================
# # Temporary In-Memory Chat History
# # Replace with Database in Production
# # ======================================================

# chat_sessions = {}
# """
# Structure:

# chat_sessions = {
#     session_id: {
#         "user_id": "...",
#         "messages": [
#             {"role": "user", "content": "..."},
#             {"role": "assistant", "content": "..."}
#         ]
#     }
# }
# """


# class QuestionRequest(BaseModel):
#     user_id: str
#     question: str
#     session_id: str | None = None


# @app.get("/")
# def home():
#     return {"message": "Horizon RAG API Running"}


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     # Create a new session if none is provided
#     session_id = request.session_id or str(uuid4())

#     if session_id not in chat_sessions:
#         chat_sessions[session_id] = {
#             "user_id": request.user_id,
#             "messages": []
#         }

#     session = chat_sessions[session_id]

#     # Store user message
#     session["messages"].append({
#         "role": "user",
#         "content": request.question
#     })

#     # Keep only the last 10 messages
#     recent_messages = session["messages"][-10:]

#     # Convert history into text
#     history = "\n".join(
#         f"{msg['role'].capitalize()}: {msg['content']}"
#         for msg in recent_messages
#     )

#     # Call RAG
#     response = rag.ask(
#         question=request.question,
#         history=history
#     )

#     # Store assistant response
#     session["messages"].append({
#         "role": "assistant",
#         "content": response["answer"]
#     })

#     return {
#         "user_id": request.user_id,
#         "session_id": session_id,
#         "answer": response["answer"],
#         "sources": response["sources"]
#     }


# @app.get("/sessions/{session_id}")
# def get_session_history(session_id: str):
#     """Return the conversation history for a session."""

#     if session_id not in chat_sessions:
#         return {"error": "Session not found"}

#     return chat_sessions[session_id]


# @app.delete("/sessions/{session_id}")
# def delete_session(session_id: str):
#     """Delete a conversation session."""

#     if session_id in chat_sessions:
#         del chat_sessions[session_id]
#         return {"message": "Session deleted"}

#     return {"error": "Session not found"}


from fastapi import FastAPI

from app.api.knowledge_base import router as kb_router

from app.api.upload import router as upload_router

from app.api.chat import router as chat_router

from app.api.documents import router as documents_router

app = FastAPI(title="Production RAG")


app.include_router(kb_router)
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(documents_router)