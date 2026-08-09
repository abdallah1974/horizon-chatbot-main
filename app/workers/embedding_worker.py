from pathlib import Path
import os

from app.database.client import supabase

from app.services.document_service import document_service
from app.services.kb_service import kb_service
from app.services.chunking import chunking_service
from app.services.embedding_service import embedding_service

from app.models.knowledge_base import KnowledgeBaseSettings

import traceback


TEMP_DIRECTORY = Path("storage/temp")

TEMP_DIRECTORY.mkdir(
    parents=True,
    exist_ok=True
)


class EmbeddingWorker:

    def process(
        self,
        document_id: str
    ):

        temp_path = None

        try:

            # -------------------------
            # Get document
            # -------------------------

            document = document_service.get(
                document_id
            )

            filename = document["filename"]

            storage_path = document["storage_path"]

            knowledge_base_id = document["knowledge_base_id"]

            # -------------------------
            # Load Knowledge Base Settings
            # -------------------------

            kb = kb_service.get(
                knowledge_base_id
            )

            settings = KnowledgeBaseSettings.from_db(kb)

            # -------------------------
            # Download from Supabase
            # -------------------------

            file_bytes = (
                supabase
                .storage
                .from_("documents")
                .download(storage_path)
            )

            temp_path = TEMP_DIRECTORY / filename

            with open(temp_path, "wb") as f:
                f.write(file_bytes)

            # -------------------------
            # Chunk document
            # -------------------------

            chunks = chunking_service.split(
                file_path=str(temp_path),
                settings=settings,
                document_id=document_id,
                filename=filename
            )

            # -------------------------
            # Create embeddings
            # -------------------------

            total_chunks = len(chunks)

            for index, chunk in enumerate(chunks):

                embedding_service.embed_chunk(
                    knowledge_base_id,
                    chunk
                )

                progress = int(
                    ((index + 1) / total_chunks) * 100
                )

                document_service.update_progress(
                    document_id,
                    progress
                )
            # -------------------------
            # Update document status
            # -------------------------

            document_service.update_status(
                document_id=document_id,
                status="READY"
            )
            kb_service.refresh_status(
                knowledge_base_id
            )

                
        except Exception:

            traceback.print_exc()

            document_service.update_status(
                document_id,
                "FAILED"
            )
        finally:

            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


embedding_worker = EmbeddingWorker()