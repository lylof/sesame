import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.base import Base
from app.modules.users.service import create_user, verify_user_password
from app.models.user import User

# Configuration de la base de données de test
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def db():
    # Créer les tables
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Supprimer les tables après le test
        Base.metadata.drop_all(bind=engine)

def test_create_user_hashes_password(db):
    """
    Teste que le mot de passe est correctement hashé lors de la création d'un utilisateur.
    """
    email = "test@example.com"
    plain_password = "password123"
    
    # Créer un utilisateur
    user = create_user(db, email, plain_password)
    
    # Vérifier que l'utilisateur a été créé
    assert user.email == email
    
    # Vérifier que le mot de passe stocké n'est pas le mot de passe en clair
    assert user.hashed_password != plain_password
    
    # Vérifier que le mot de passe peut être vérifié
    assert verify_user_password(user, plain_password)

def test_verify_user_password_with_wrong_password(db):
    """
    Teste que la vérification échoue avec un mauvais mot de passe.
    """
    email = "test2@example.com"
    plain_password = "password123"
    wrong_password = "wrongpassword"
    
    # Créer un utilisateur
    user = create_user(db, email, plain_password)
    
    # Vérifier que le mot de passe erroné ne correspond pas
    assert not verify_user_password(user, wrong_password)