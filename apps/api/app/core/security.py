from passlib.context import CryptContext

# Création d'un contexte de hachage avec bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    """
    Hash un mot de passe en utilisant bcrypt.
    
    Args:
        password (str): Le mot de passe en clair
        
    Returns:
        str: Le mot de passe hashé
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Vérifie si un mot de passe en clair correspond à un hash.
    
    Args:
        plain_password (str): Le mot de passe en clair
        hashed_password (str): Le mot de passe hashé
        
    Returns:
        bool: True si les mots de passe correspondent, False sinon
    """
    return pwd_context.verify(plain_password, hashed_password)