from app.models.user import User
from app.core.security import get_password_hash
from sqlalchemy.orm import Session

def create_user(db: Session, email: str, password: str) -> User:
    """
    Crée un nouvel utilisateur avec un mot de passe hashé.
    
    Args:
        db (Session): Session de base de données
        email (str): Email de l'utilisateur
        password (str): Mot de passe en clair
        
    Returns:
        User: L'utilisateur créé
    """
    # Hash le mot de passe avant de le stocker
    hashed_password = get_password_hash(password)
    
    # Crée l'utilisateur avec le mot de passe hashé
    db_user = User(email=email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

def verify_user_password(db_user: User, password: str) -> bool:
    """
    Vérifie si le mot de passe fourni correspond à celui de l'utilisateur.
    
    Args:
        db_user (User): L'utilisateur à vérifier
        password (str): Mot de passe en clair à vérifier
        
    Returns:
        bool: True si le mot de passe est correct, False sinon
    """
    from app.core.security import verify_password
    return verify_password(password, db_user.hashed_password)