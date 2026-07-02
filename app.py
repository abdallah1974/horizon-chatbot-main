import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_chroma import Chroma 
from langchain_openai import ChatOpenAI

from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import PromptTemplate

# ==================================================

# Load Environment Variables

# ==================================================

load_dotenv()


class HorizonRAG:

    def __init__(self):

        self.embedding_model = FastEmbedEmbeddings()

        loader = PyPDFLoader("data/Horizon_Tours_Complete_Knowledge_Base_2025.pdf")
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(docs)

        if os.path.exists("chroma_db"):

            self.vectorstore = Chroma(
                persist_directory="chroma_db",
                embedding_function=self.embedding_model
            )

        else:

            self.vectorstore = Chroma.from_documents(
                documents=chunks,
                embedding=self.embedding_model,
                persist_directory="chroma_db"
            )

        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": 5}
        )

        llm = ChatOpenAI(
            model="llama-3.3-70b-versatile",
            openai_api_base="https://api.groq.com/openai/v1",
            openai_api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.3
        )

        prompt = PromptTemplate.from_template(
            """
                You are Horizon Company's AI assistant.

                Use ONLY the provided context.

                Context:
                {context}

                Question:
                {input}

                Answer:
                """
        )

        document_chain = create_stuff_documents_chain(
            llm,
            prompt
        )

        self.chain = create_retrieval_chain(
            retriever,
            document_chain
        )

    def ask(self, question):

        result = self.chain.invoke(
            {"input": question}
        )

        sources = []

        for doc in result["context"]:

            sources.append({
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page")
            })

        return {
            "answer": result["answer"],
            "sources": sources
        }