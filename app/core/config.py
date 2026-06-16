from pydantic_settings import BaseSettings  
import os

class Settings(BaseSettings):
    APP_NAME: str = "CYBAST"
    # Provide defaults so it runs immediately
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-for-development-do-not-use-in-production")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./security.db")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # AI & Vector DB Settings
    VECTOR_DB_PATH: str = os.getenv("VECTOR_DB_PATH", "./chroma_db")
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "llama3")

    class Config:
        env_file = ".env"

settings = Settings()
