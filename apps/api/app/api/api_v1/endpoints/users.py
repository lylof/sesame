from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin, UserPublic
from app.models.user import User
from app.db.session import get_db
from app.modules.users.service import create_user, verify_user_password

router = APIRouter()

@router.post("/users/", response_model=UserPublic)
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    # Vérifier si l'utilisateur existe déjà
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Créer un nouvel utilisateur avec mot de passe hashé
    db_user = create_user(db, user.email, user.password)
    
    return db_user

@router.post("/login/")
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    # Vérifier les identifiants de l'utilisateur
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Vérifier le mot de passe
    if not verify_user_password(db_user, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Retourner un token (dans une implémentation réelle, il faudrait générer un vrai token JWT)
    return {"token": "fake-jwt-token"}