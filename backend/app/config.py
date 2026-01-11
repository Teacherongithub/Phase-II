from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str
    
    # Security (Updating these names to match your .env precisely)
    SECRET_KEY: str  # This was missing in your .env or misnamed
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    
    # Expirations & Debug
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # App Settings
    ENV: str = "development"
    DEBUG: bool = True
    ALLOWED_ORIGINS: str = "http://localhost:3000"

    # Crucial: Tell Pydantic to read from .env and ignore casing
    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore",  # This stops the "Extra inputs" error
        case_sensitive=False
    )

settings = Settings()