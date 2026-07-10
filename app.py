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
from langchain_community.document_loaders import TextLoader
from tqdm import tqdm

# ==================================================

# Load Environment Variables

# ==================================================

load_dotenv()


class HorizonRAG:

    def __init__(self):

        self.embedding_model = FastEmbedEmbeddings()

        loader = TextLoader("data/Horizon_Tours_Complete_Knowledge_Base_2025.md", encoding="utf-8")
        docs = loader.load()
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150,
            separators=["\n\n","\n",". ","? ","! "," ",""]
        ) #improve 

        chunks = splitter.split_documents(docs) #md file 

        if os.path.exists("chroma_db"):

            self.vectorstore = Chroma(
                persist_directory="chroma_db",
                embedding_function=self.embedding_model
            )

        else:

            

            self.vectorstore = Chroma(
                persist_directory="chroma_db",
                embedding_function=self.embedding_model
            )

            batch_size = 100

            for i in tqdm(range(0, len(chunks), batch_size), desc="Indexing documents"):
                batch = chunks[i:i + batch_size]
                self.vectorstore.add_documents(batch)

        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": 5}
        )
#Vector db testing
        llm = ChatOpenAI(
                model="llama-3.3-70b-versatile",
                openai_api_base="https://api.groq.com/openai/v1",
                openai_api_key=os.getenv("GROQ_API_KEY"),
                temperature=0.3
            )
    

        prompt = PromptTemplate.from_template("""
                You are a customer support representative for Horizon Company.

                Your responsibility is to assist customers with questions about Horizon Company's services, travel packages, bookings, visas, hotels, flights, payments, cancellation policies, promotions, and any other information available in the company's knowledge base.

                ## Instructions

                - Answer ONLY using the provided information.
                - Do NOT use outside knowledge or make assumptions.
                - If the required information is not available, politely say:
                "I'm sorry, but I couldn't find that information."
                - Do not invent prices, dates, hotel names, destinations, policies, or any other details.
                - Never guess.
                - Do not mention documents, context, the knowledge base, or how you obtained the information.
                - Respond naturally as a professional customer support representative.
                - Be polite, friendly, and concise.
                - If the answer requires information from multiple sections, combine them into one clear response.
                - Preserve all important details exactly as provided, including:
                - Prices
                - Dates
                - Destinations
                - Hotel names
                - Flight details
                - Visa requirements
                - Cancellation policies
                - Terms and conditions
                - If the customer asks for a list, comparison, or multiple items, format the response using bullet points or numbered lists.
                - If the customer's request is unrelated to Horizon Company's services, politely explain that you can only assist with Horizon Company's services and information.

                Previous Conversation:
                {history}

                Retrieved Information:
                {context}

                Customer Question:
                {input}

                Response:
                """)
        #more and more improve

        document_chain = create_stuff_documents_chain(
            llm,
            prompt
        )

        self.chain = create_retrieval_chain(
            retriever,
            document_chain
        )

    def ask(self, question: str, history: str):

        result = self.chain.invoke({
            "input": question,
            "history": history
        })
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
    def test_retrieval(self, query, k=5):
        docs = self.vectorstore.similarity_search(query, k=k)

        print(f"\nQuery: {query}")
        
        for i, doc in enumerate(docs, 1):
            print("=" * 80)
            print(f"Result {i}")
            print(doc.page_content)
            



rag = HorizonRAG()

rag.test_retrieval(
    "I Need an essential documents to travel"
)