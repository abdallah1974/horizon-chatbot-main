import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import PromptTemplate

from app.services.vectorstore_service import vectorstore_service
from app.services.kb_service import kb_service
from app.models.knowledge_base import KnowledgeBaseSettings

load_dotenv()


class RAGService:

    def ask(
        self,
        knowledge_base_id: str,
        question: str,
        history: str
    ):

        # ----------------------------------
        # Load KB Settings
        # ----------------------------------

        kb = kb_service.get(knowledge_base_id)

        settings = KnowledgeBaseSettings.from_db(kb)

        # ----------------------------------
        # Load Vector Store
        # ----------------------------------

        vectorstore = vectorstore_service.get_vectorstore(
            knowledge_base_id
        )

        retriever = vectorstore.as_retriever(
            search_kwargs={
                "k": settings.top_k
            }
        )

        # ----------------------------------
        # LLM
        # ----------------------------------

        llm = ChatOpenAI(
            model=settings.model,
            openai_api_base="https://api.groq.com/openai/v1",
            openai_api_key=os.getenv("GROQ_API_KEY"),
            temperature=float(settings.temperature),
            streaming=True
        )

        # ----------------------------------
        # Prompt
        # ----------------------------------

        prompt = PromptTemplate.from_template(
            f"""
{settings.system_prompt}

Instructions:

- Answer ONLY using the retrieved information.
- Do NOT invent information.
- If the answer is unavailable, politely say that you couldn't find it in the uploaded documents.
- Never mention the knowledge base, retrieved context, or internal documents.

Previous Conversation:
{{history}}

Retrieved Information:
{{context}}

User Question:
{{input}}

Answer:
"""
        )

        # ----------------------------------
        # RAG Chain
        # ----------------------------------

        document_chain = create_stuff_documents_chain(
            llm,
            prompt
        )

        chain = create_retrieval_chain(
            retriever,
            document_chain
        )

        result = chain.invoke(
            {
                "input": question,
                "history": history
            }
        )

        # ----------------------------------
        # Sources
        # ----------------------------------

        sources = []

        for doc in result["context"]:

            sources.append(
                {
                    "document_id": doc.metadata.get("document_id"),
                    "filename": doc.metadata.get("filename"),
                    "page": doc.metadata.get("page"),
                    "chunk": doc.metadata.get("chunk"),
                }
            )

        return {
            "answer": result["answer"],
            "sources": sources
        }


rag_service = RAGService()