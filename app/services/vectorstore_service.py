from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings


class VectorStoreService:

    def __init__(self):

        self.embedding_model = FastEmbedEmbeddings()

        self.base_directory = Path("storage/vectorstores")

        self.base_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def get_vectorstore(
        self,
        knowledge_base_id: str
    ) -> Chroma:

        directory = self.base_directory / knowledge_base_id

        directory.mkdir(
            parents=True,
            exist_ok=True
        )

        return Chroma(
            persist_directory=str(directory),
            embedding_function=self.embedding_model
        )

    def delete_vectorstore(
        self,
        knowledge_base_id: str
    ):

        import shutil

        directory = self.base_directory / knowledge_base_id

        if directory.exists():
            shutil.rmtree(directory)


vectorstore_service = VectorStoreService()