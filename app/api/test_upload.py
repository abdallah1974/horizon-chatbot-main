from typing import Annotated
from fastapi import APIRouter, File, UploadFile

router = APIRouter()

@router.post("/test-upload")
async def test_upload(
    files: Annotated[list[UploadFile], File(...)]
):
    return {"count": len(files)}