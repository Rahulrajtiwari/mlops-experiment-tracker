"""Configuration management"""
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MLFLOW_TRACKING_URI: str = "http://mlflow:5000"
    DATABASE_URL: str = "postgresql://mlflow:mlflow@postgres:5432/mlflow"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    DEBUG: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()


