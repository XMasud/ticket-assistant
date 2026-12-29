from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://rag:rag@localhost:5432/rag"
    ollama_url: str = "http://localhost:11434"
    chat_model: str = "gemma4:e4b"
    embed_model: str = "embeddinggemma"
    embed_dim: int = 768
    table_name: str = "policy_chunks"
    docs_dir: str = "data/techcorps-docs"
    chunk_size: int = 800
    chunk_overlap: int = 120
    top_k: int = 4
    api_key: str = "change-me"


settings = Settings()