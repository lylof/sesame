# Sésame - Agent de Veille d'Emploi Automatisé

## Description
Sésame est un agent de veille d'emploi automatisé qui permet aux professionnels ambitieux de gagner un avantage concurrentiel en étant parmi les premiers à postuler aux offres pertinentes sans effort.

## Structure du projet (Monorepo)
```
├── apps/
│   ├── api/             # Backend FastAPI
│   └── web/             # Frontend Next.js
├── packages/
│   └── shared-types/    # Types partagés entre frontend et backend
├── docs/
│   └── adr/             # Architecture Decision Records
├── sesame-prd.md        # Document de spécification produit
└── sesame-architecture.md # Document d'architecture technique
```

## Technologies principales
- **Frontend** : React avec Next.js, TypeScript, Tailwind CSS
- **Backend** : Python avec FastAPI, SQLAlchemy, PostgreSQL
- **Intelligence Web** : Jina AI (Reader, Search, Embeddings, Reranker, Classifier)

## Démarrage rapide

### Backend (API)
```bash
cd apps/api
# Suivre les instructions dans apps/api/README.md
```

### Frontend (Web)
```bash
cd apps/web
# Suivre les instructions dans apps/web/README.md
```

## Documentation
- [PRD](./sesame-prd.md) - Document de spécification produit
- [Architecture](./sesame-architecture.md) - Document d'architecture technique
- [ADRs](./docs/adr/) - Décisions d'architecture documentées