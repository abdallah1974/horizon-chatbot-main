from pydantic import BaseModel
from datetime import datetime


class KnowledgeBaseResponse(BaseModel):
    id: str
    user_id: str
    name: str
    description: str | None
    status: str
    created_at: datetime