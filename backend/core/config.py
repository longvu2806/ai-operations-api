from pydantic_settings import BaseSettings # pyright: ignore[reportMissingImports]
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI-Powered Operations API"
    VERSION: str = "1.0.0"
    
    # Database Configuration
    DATABASE_URL: str
    
    # AI / LLM Configuration (Dành cho Feature A NLP-to-SQL)
    OPENAI_API_KEY: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

# Khởi tạo object settings để import ở mọi nơi
settings = Settings()