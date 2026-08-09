from pathlib import Path

from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.models.knowledge_base import KnowledgeBaseSettings


class ChunkingService:

    def load_document(
        self,
        file_path: str
    ) -> list[Document]:

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            loader = PyPDFLoader(file_path)

        elif extension == ".docx":
            loader = Docx2txtLoader(file_path)

        elif extension in [".txt", ".md"]:
            loader = TextLoader(
                file_path,
                encoding="utf-8"
            )

        else:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return loader.load()

    def split(
        self,
        file_path: str,
        settings: KnowledgeBaseSettings,
        document_id: str,
        filename: str
    ):

        documents = self.load_document(file_path)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                "? ",
                "! ",
                "; ",
                ", ",
                " ",
                ""
            ]
        )

        chunks = splitter.split_documents(documents)

        for index, chunk in enumerate(chunks):

            chunk.metadata["knowledge_base_id"] = str(settings.id)

            chunk.metadata["document_id"] = str(document_id)

            chunk.metadata["filename"] = str(filename)

            chunk.metadata["chunk"] =  int(index)

        return chunks


chunking_service = ChunkingService()