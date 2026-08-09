from uuid import uuid4
from pathlib import Path

from fastapi import UploadFile, HTTPException

from app.database.client import supabase
from app.services.document_service import document_service


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".txt",
    ".md",
    ".docx"
}

MAX_FILE_SIZE = 50 * 1024 * 1024


class UploadService:

    def validate_file(self, file: UploadFile):

        extension = Path(file.filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"{extension} files are not supported."
            )

    def generate_storage_path(
        self,
        user_id: str,
        knowledge_base_id: str,
        filename: str
    ):

        extension = Path(filename).suffix.lower()

        unique_name = f"{uuid4()}{extension}"

        return f"{user_id}/{knowledge_base_id}/{unique_name}"

    def upload_to_storage(
        self,
        storage_path: str,
        file: UploadFile
    ):

        file.file.seek(0)

        supabase.storage.from_("documents").upload(
            path=storage_path,
            file=file.file.read(),
            file_options={
                "content-type": file.content_type
            }
        )

    def upload(
        self,
        user_id: str,
        knowledge_base_id: str,
        file: UploadFile
    ):

        self.validate_file(file)

        storage_path = self.generate_storage_path(
            user_id=user_id,
            knowledge_base_id=knowledge_base_id,
            filename=file.filename
        )

        file.file.seek(0)
        content = file.file.read()
        file_size = len(content)
        file.file.seek(0)

        self.upload_to_storage(
            storage_path=storage_path,
            file=file
        )

        document = document_service.create(
            knowledge_base_id=knowledge_base_id,
            filename=file.filename,
            storage_path=storage_path,
            file_size=file_size
        )

        return document


upload_service = UploadService()