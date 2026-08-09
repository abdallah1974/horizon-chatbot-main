from pydantic import BaseModel


from pydantic import BaseModel


from pydantic import BaseModel

from app.core.default_prompt import DEFAULT_SYSTEM_PROMPT


from pydantic import BaseModel


class CreateKnowledgeBaseRequest(BaseModel):

    user_id: str

    name: str

    description: str | None = None

    system_prompt: str | None = None

    model: str | None = None

    temperature: float | None = None

    top_k: int | None = None

    chunk_size: int | None = None

    chunk_overlap: int | None = None

class UpdateKnowledgeBaseRequest(BaseModel):

    name: str

    description: str | None = None

    system_prompt: str | None = None

    model: str | None = None

    temperature: float | None = None

    top_k: int | None = None

    chunk_size: int | None = None

    chunk_overlap: int | None = None

class ChatRequest(BaseModel):

    knowledge_base_id: str

    user_id: str

    question: str

    session_id: str | None = None
