import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Sésame"
    PROJECT_VERSION: str = "1.0.0"
    PROJECT_DESCRIPTION: str = "Agent de veille d'emploi automatisé"
    
    # Configuration de la base de données
    DATABASE_URL: str = os.getenv("DATABASE_URL")
    
    # Configuration de sécurité
    SECRET_KEY: str = os.getenv("SECRET_KEY")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
    
    # Configuration Jina AI
    JINA_API_KEY: str = os.getenv("JINA_API_KEY")
    
    class Config:
        env_file = ".env"

settings = Settings()