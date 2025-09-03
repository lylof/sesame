from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.base import Base
import os

# Récupérer l'URL de la base de données depuis les variables d'environnement
# Utiliser une base SQLite par défaut pour le développement
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./sesame.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()