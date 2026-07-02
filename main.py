from fastapi import FastAPI
from pydantic import BaseModel

from app import HorizonRAG

app = FastAPI(
    title="Horizon RAG API"
)

rag = HorizonRAG()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Horizon RAG API Running"}


@app.post("/ask")
def ask_question(request: QuestionRequest):

    response = rag.ask(
        request.question
    )

    return response