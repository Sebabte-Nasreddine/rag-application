from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "ragapp"
    APP_VERSION: str = "0.1.0"
    OPENAI_API_KEY: Optional[str] = None
    FILE_ALLOWED_TYPES: list = ["text/plain","application/pdf"]
    FILE_MAX_SIZE: int = 10_485_760  # 10 MB
    FILE_DEFAULT_CHUNK_SIZE: int = 500

    MONGODB_URL: str ="mongodb://localhost:27007"
    MONGODB_DATABASE: str ="mini-rag"


    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def get_settings() -> Settings:
    return Settings()
