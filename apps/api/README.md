# Backend API Sésame

## Description
API backend pour l'application Sésame, un agent de veille d'emploi automatisé.

## Technologies
- Python 3.9+
- FastAPI
- SQLAlchemy
- PostgreSQL

## Installation

1. Créer un environnement virtuel :
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Créer un fichier `.env` à la racine du projet avec les variables d'environnement nécessaires :
```env
DATABASE_URL=postgresql://user:password@localhost:5432/sesame_db
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
JINA_API_KEY=your_jina_api_key_here
```

## Démarrage

1. Initialiser la base de données :
   ```bash
   alembic upgrade head
   ```

2. Lancer le serveur :
   ```bash
   uvicorn app.main:app --reload
   ```

## Structure du projet
```
app/
├── main.py              # Point d'entrée de l'application
├── db/                  # Configuration de la base de données
├── models/              # Modèles SQLAlchemy
├── schemas/             # Schémas Pydantic
├── api/                 # Routes de l'API
├── core/                # Configuration et sécurité
└── modules/             # Modules métier
    ├── users/           # Module utilisateur
    └── watches/         # Module de veille
```

## Tests

Pour exécuter les tests :
```bash
pytest tests/
```