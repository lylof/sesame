# Architecture du Projet Sésame

## Structure Globale du Monorepo

```
sesame/
├── apps/                          # Applications principales
│   ├── api/                       # Backend FastAPI
│   └── web/                       # Frontend Next.js
├── packages/                      # Packages partagés
│   └── shared-types/              # Types partagés entre frontend et backend
├── docs/                          # Documentation du projet
├── .gitignore                     # Fichiers ignorés par Git
├── docker-compose.yml             # Configuration Docker Compose
├── README.md                      # Documentation principale
└── LICENSE                        # Licence du projet
```

## Détail du Backend (apps/api/)

```
apps/api/
├── app/                           # Code source principal de l'application
│   ├── core/                      # Configuration centrale et utilitaires
│   │   ├── config.py              # Configuration de l'application
│   │   ├── database.py            # Configuration de la base de données
│   │   ├── security.py            # Utilitaires de sécurité
│   │   └── utils.py               # Fonctions utilitaires générales
│   ├── models/                    # Modèles de données SQLAlchemy
│   │   ├── user.py                # Modèle utilisateur
│   │   ├── watch.py               # Modèle de veille
│   │   ├── job_offer.py           # Modèle d'offre d'emploi
│   │   └── feedback.py            # Modèle de feedback utilisateur
│   ├── schemas/                   # Schémas Pydantic pour validation
│   │   ├── user.py                # Schémas utilisateur
│   │   ├── watch.py               # Schémas de veille
│   │   ├── job_offer.py           # Schémas d'offre d'emploi
│   │   └── feedback.py            # Schémas de feedback
│   ├── api/                       # Points d'entrée de l'API
│   │   ├── deps.py                # Dépendances des routes
│   │   ├── main.py                # Point d'entrée principal de l'API
│   │   └── v1/                    # Version 1 de l'API
│   │       ├── api.py             # Routeur principal v1
│   │       ├── routes/            # Routes de l'API
│   │       │   ├── users.py       # Routes utilisateur
│   │       │   ├── watches.py     # Routes de veille
│   │       │   ├── auth.py        # Routes d'authentification
│   │       │   └── feedback.py    # Routes de feedback
│   │       └── endpoints/         # Endpoints détaillés (si nécessaire)
│   ├── modules/                   # Modules métier modulaires
│   │   ├── auth/                  # Module d'authentification
│   │   │   ├── service.py         # Logique métier d'authentification
│   │   │   ├── utils.py           # Utilitaires d'authentification
│   │   │   └── exceptions.py      # Exceptions spécifiques
│   │   ├── users/                 # Module utilisateur
│   │   │   ├── service.py         # Logique métier utilisateur
│   │   │   └── exceptions.py      # Exceptions spécifiques
│   │   ├── watches/               # Module de veille
│   │   │   ├── service.py         # Logique métier de veille
│   │   │   ├── scraper.py         # Service de scraping via Jina AI
│   │   │   └── exceptions.py      # Exceptions spécifiques
│   │   ├── notifications/         # Module de notifications
│   │   │   ├── service.py         # Logique métier de notification
│   │   │   ├── email_service.py   # Service d'envoi d'emails
│   │   │   └── exceptions.py      # Exceptions spécifiques
│   │   └── feedback/              # Module de feedback
│   │       ├── service.py         # Logique métier de feedback
│   │       └── analyzer.py        # Analyseur de feedback
│   ├── tasks/                     # Tâches asynchrones
│   │   ├── scheduler.py           # Planificateur de tâches
│   │   └── job_watcher.py         # Tâche de surveillance des offres
│   └── main.py                    # Point d'entrée de l'application
├── migrations/                    # Migrations de base de données (Alembic)
│   ├── env.py                     # Configuration d'Alembic
│   ├── script.py.mako             # Template de script
│   └── versions/                  # Versions de migration
├── tests/                         # Tests unitaires et d'intégration
│   ├── conftest.py                # Configuration Pytest
│   ├── test_main.py               # Tests du point d'entrée
│   ├── api/                       # Tests des API
│   │   ├── test_users.py          # Tests des routes utilisateur
│   │   ├── test_watches.py        # Tests des routes de veille
│   │   └── test_auth.py           # Tests d'authentification
│   └── modules/                   # Tests des modules
│       ├── test_auth.py           # Tests du module d'authentification
│       ├── test_users.py          # Tests du module utilisateur
│       ├── test_watches.py        # Tests du module de veille
│       └── test_notifications.py  # Tests du module de notifications
├── Dockerfile                     # Dockerfile pour le backend
├── requirements.txt               # Dépendances Python
├── pyproject.toml                 # Configuration du projet Python
├── alembic.ini                   # Configuration Alembic
└── .env.example                  # Exemple de variables d'environnement
```

## Détail du Frontend (apps/web/)

```
apps/web/
├── public/                        # Fichiers statiques
│   ├── favicon.ico                # Icône du site
│   ├── robots.txt                 # Instructions pour les robots
│   └── assets/                    # Images et autres ressources
├── src/                           # Code source de l'application
│   ├── app/                       # App Router de Next.js
│   │   ├── layout.tsx             # Layout principal
│   │   ├── page.tsx               # Page d'accueil
│   │   ├── providers/             # Providers de l'application
│   │   │   └── index.tsx          # Regroupement des providers
│   │   ├── (auth)/                # Groupe de routes d'authentification
│   │   │   ├── login/             # Page de connexion
│   │   │   │   ├── page.tsx       # Page de connexion
│   │   │   │   └── actions.ts     # Actions serveur
│   │   │   ├── register/          # Page d'inscription
│   │   │   │   ├── page.tsx       # Page d'inscription
│   │   │   │   └── actions.ts     # Actions serveur
│   │   │   └── layout.tsx         # Layout d'authentification
│   │   ├── (app)/                 # Groupe de routes de l'application principale
│   │   │   ├── dashboard/         # Tableau de bord
│   │   │   │   ├── page.tsx       # Page du tableau de bord
│   │   │   │   ├── loading.tsx    # État de chargement
│   │   │   │   └── components/    # Composants spécifiques
│   │   │   ├── watches/           # Gestion des veilles
│   │   │   │   ├── page.tsx       # Liste des veilles
│   │   │   │   ├── [id]/          # Détail d'une veille
│   │   │   │   │   ├── page.tsx   # Page de détail
│   │   │   │   │   └── loading.tsx # État de chargement
│   │   │   │   ├── new/           # Création d'une veille
│   │   │   │   │   └── page.tsx   # Page de création
│   │   │   │   └── components/    # Composants spécifiques
│   │   │   ├── profile/           # Profil utilisateur
│   │   │   │   └── page.tsx       # Page de profil
│   │   │   ├── layout.tsx         # Layout de l'application
│   │   │   └── error.tsx          # Page d'erreur globale
│   │   └── api/                   # Routes API du frontend (Next.js API Routes)
│   │       └── auth/              # Routes d'authentification
│   ├── components/                # Composants réutilisables
│   │   ├── ui/                    # Composants d'interface génériques
│   │   │   ├── button.tsx         # Bouton réutilisable
│   │   │   ├── card.tsx           # Carte réutilisable
│   │   │   ├── input.tsx          # Champ de saisie
│   │   │   ├── badge.tsx          # Badge
│   │   │   └── feedback/          # Composants de feedback (👍/👎)
│   │   ├── layout/                # Composants de layout
│   │   │   ├── header.tsx         # En-tête de l'application
│   │   │   ├── footer.tsx         # Pied de page
│   │   │   └── sidebar.tsx        # Barre latérale
│   │   └── features/              # Composants spécifiques aux fonctionnalités
│   │       ├── auth/              # Composants d'authentification
│   │       ├── watches/           # Composants de veille
│   │       └── dashboard/         # Composants du tableau de bord
│   ├── hooks/                     # Hooks personnalisés
│   │   ├── useAuth.ts             # Hook d'authentification
│   │   ├── useWatches.ts          # Hook de gestion des veilles
│   │   └── useJobOffers.ts        # Hook de gestion des offres
│   ├── lib/                       # Librairies et utilitaires
│   │   ├── api/                   # Services API
│   │   │   ├── client.ts          # Client API
│   │   │   ├── users.ts           # Service utilisateur
│   │   │   ├── watches.ts         # Service de veille
│   │   │   └── auth.ts            # Service d'authentification
│   │   ├── utils/                 # Fonctions utilitaires
│   │   │   ├── date.ts            # Utilitaires de date
│   │   │   ├── string.ts          # Utilitaires de chaîne
│   │   │   └── validation.ts      # Utilitaires de validation
│   │   └── constants/             # Constantes de l'application
│   ├── types/                     # Définitions de types TypeScript
│   │   ├── user.ts                # Types utilisateur
│   │   ├── watch.ts               # Types de veille
│   │   └── job-offer.ts           # Types d'offre d'emploi
│   ├── styles/                    # Styles globaux
│   │   └── globals.css            # Styles globaux
│   └── middleware.ts              # Middleware Next.js
├── tests/                         # Tests frontend
│   ├── __tests__/                 # Tests unitaires
│   │   ├── components/            # Tests des composants
│   │   ├── hooks/                 # Tests des hooks
│   │   └── lib/                   # Tests des librairies
│   └── __mocks__/                 # Mocks pour les tests
├── Dockerfile                     # Dockerfile pour le frontend
├── next.config.js                 # Configuration Next.js
├── tailwind.config.js             # Configuration Tailwind CSS
├── tsconfig.json                  # Configuration TypeScript
└── .env.example                  # Exemple de variables d'environnement
```

## Packages Partagés (packages/shared-types/)

```
packages/shared-types/
├── src/                           # Code source des types partagés
│   ├── user.ts                    # Types utilisateur partagés
│   ├── watch.ts                   # Types de veille partagés
│   ├── job-offer.ts               # Types d'offre d'emploi partagés
│   └── feedback.ts                # Types de feedback partagés
├── package.json                   # Configuration du package
├── tsconfig.json                  # Configuration TypeScript
└── README.md                      # Documentation du package
```

## Fichiers de Configuration à la Racine

```
/
├── .gitignore                     # Fichiers ignorés par Git
├── docker-compose.yml             # Configuration Docker Compose
├── README.md                      # Documentation principale
└── LICENSE                        # Licence du projet
```

## Configuration Docker Compose

```yaml
version: '3.8'

services:
  database:
    image: postgres:15
    container_name: sesame-db
    restart: always
    environment:
      POSTGRES_DB: sesame
      POSTGRES_USER: sesame_user
      POSTGRES_PASSWORD: sesame_password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - sesame-network

  backend:
    build:
      context: ./apps/api
      dockerfile: Dockerfile
    container_name: sesame-api
    restart: always
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://sesame_user:sesame_password@database:5432/sesame
      - JINA_API_KEY=${JINA_API_KEY}
    depends_on:
      - database
    networks:
      - sesame-network

  frontend:
    build:
      context: ./apps/web
      dockerfile: Dockerfile
    container_name: sesame-web
    restart: always
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000
    depends_on:
      - backend
    networks:
      - sesame-network

volumes:
  postgres_data:

networks:
  sesame-network:
    driver: bridge
```

## Explications des Principes Directeurs

### Monolithe Modulaire
La structure du backend reflète l'architecture modulaire avec des modules autonomes (`auth/`, `users/`, `watches/`, `notifications/`, `feedback/`) qui contiennent leur propre logique métier, services et exceptions.

### Séparation Stricte Frontend/Backend
Les deux applications sont complètement séparées dans des dossiers distincts (`apps/api/` et `apps/web/`) et communiquent uniquement via une API RESTful bien définie.

### Partage de Types
Le dossier `packages/shared-types/` permet de partager les définitions de types entre le frontend et le backend, assurant une cohérence de bout en bout.

### Prêt pour le Test
Chaque application contient un dossier de tests (`tests/` ou `__tests__/`) organisé de manière cohérente avec les modules de l'application.

### Gestion des Secrets
Les variables d'environnement sont gérées via des fichiers `.env.example` qui servent de modèles, et les vrais fichiers `.env` sont ignorés par Git.