from uuid import uuid4

from langchain_core.documents import Document

from app.services.vectorstore_service import vectorstore_service


class EmbeddingService:

    def embed_documents(
        self,
        knowledge_base_id: str,
        chunks: list[Document]
    ) -> int:
        """
        Embed document chunks into the vector database.
        """

        if not chunks:
            return 0

        vectorstore = vectorstore_service.get_vectorstore(
            knowledge_base_id
        )

        # ---------------------------------------
        # Remove old vectors of the same document
        # ---------------------------------------

        document_id = chunks[0].metadata["document_id"]

        self.delete_document(
            knowledge_base_id=knowledge_base_id,
            document_id=document_id
        )

        # ---------------------------------------
        # Generate unique IDs
        # ---------------------------------------

        ids = []

        for chunk in chunks:

            ids.append(str(uuid4()))

        # ---------------------------------------
        # Insert vectors
        # ---------------------------------------

        vectorstore.add_documents(
            documents=chunks,
            ids=ids
        )


        return len(chunks)

    def embed_chunk(
        self,
        knowledge_base_id: str,
        chunk: Document
    ):

        vectorstore = vectorstore_service.get_vectorstore(
            knowledge_base_id
        )

        vectorstore.add_documents([chunk])

    def delete_document(
        self,
        knowledge_base_id: str,
        document_id: str
    ):
        """
        Delete all vectors belonging to a document.
        """

        vectorstore = vectorstore_service.get_vectorstore(
            knowledge_base_id
        )

        collection = vectorstore._collection

        result = collection.get(
            where={
                "document_id": document_id
            }
        )

        ids = result.get("ids", [])

        if ids:
            collection.delete(ids=ids)

    def similarity_search(
        self,
        knowledge_base_id: str,
        query: str,
        k: int = 5
    ):

        vectorstore = vectorstore_service.get_vectorstore(
            knowledge_base_id
        )

        return vectorstore.similarity_search(
            query=query,
            k=k
        )


embedding_service = EmbeddingService()