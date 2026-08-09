from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # ==========================
    # Supabase
    # ==========================
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_ROLE_KEY: str

    # ==========================
    # Groq
    # ==========================
    GROQ_API_KEY: str
    MODEL_NAME: str = "llama-3.3-70b-versatile"

    # ==========================
    # Storage
    # ==========================
    VECTOR_DB_PATH: str = "storage/vectorstores"
    UPLOAD_PATH: str = "storage/uploads"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )


settings = Settings()