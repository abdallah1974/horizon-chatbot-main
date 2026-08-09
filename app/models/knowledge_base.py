from uuid import UUID
from pydantic import BaseModel

from app.core.default_prompt import DEFAULT_SYSTEM_PROMPT


class KnowledgeBaseSettings(BaseModel):

    id: UUID

    user_id: UUID

    name: str

    description: str | None = None

    status: str = "EMPTY"

    system_prompt: str = DEFAULT_SYSTEM_PROMPT

    model: str = "llama-3.3-70b-versatile"

    temperature: float = 0.3

    top_k: int = 5

    chunk_size: int = 800

    chunk_overlap: int = 150

    @classmethod
   
    def from_db(cls, data: dict):

        data = data.copy()

        if not data.get("system_prompt"):
            data["system_prompt"] = DEFAULT_SYSTEM_PROMPT

        if not data.get("model"):
            data["model"] = "llama-3.3-70b-versatile"

        if data.get("temperature") is None:
            data["temperature"] = 0.3

        if data.get("top_k") is None:
            data["top_k"] = 5

        if data.get("chunk_size") is None:
            data["chunk_size"] = 800

        if data.get("chunk_overlap") is None:
            data["chunk_overlap"] = 150

        return cls(**data)