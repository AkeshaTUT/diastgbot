from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    # Bot settings
    BOT_TOKEN: str
    
    # Database settings
    DATABASE_URL: str = "sqlite+aiosqlite:///database.db"
    
    # Redis settings
    REDIS_URL: str = "redis://localhost"
    
    # Allow extra fields
    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="allow"  # Разрешаем дополнительные поля
    )

settings = Settings()