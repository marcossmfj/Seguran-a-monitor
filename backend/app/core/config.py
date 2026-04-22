import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "SurfaceGuard AI"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-for-dev")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Defaults para rodar local sem Docker
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./surfaceguard.db")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # AI Keys (Placeholder)
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    
    # Ownership Gate (Verification Token Secret)
    VERIFICATION_TOKEN_SECRET: str = os.getenv("VERIFICATION_TOKEN_SECRET", "surfaceguard-dev-secret")
    
    class Config:
        case_sensitive = True

settings = Settings()
