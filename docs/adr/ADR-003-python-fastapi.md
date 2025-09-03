# ADR-003: Choix de Python avec FastAPI pour le Backend

- **Statut :** Accepté
- **Date :** 2025-09-02

## Contexte
Nous devons choisir une technologie backend qui permette de développer rapidement une API RESTful performante, avec un typage statique fort pour réduire les erreurs, tout en facilitant l'intégration avec les services d'intelligence artificielle comme Jina AI.

## Décision
Nous optons pour Python avec le framework FastAPI comme base de notre backend, en combinaison avec SQLAlchemy comme ORM.

## Conséquences

### Avantages (Conséquences Positives) :
- **Typage statique avec Pydantic** : FastAPI utilise Pydantic pour la validation des données, offrant un typage statique fort qui réduit les erreurs et améliore la documentation automatique.
- **Performance élevée** : FastAPI est l'un des frameworks Python les plus rapides, comparable à Node.js et Go pour les cas d'usage API.
- **Documentation automatique** : Génération automatique de documentation interactive (Swagger/OpenAPI) basée sur les annotations de type.
- **Écosystème Python riche** : Accès à une multitude de bibliothèques pour l'intégration avec Jina AI et d'autres services.
- **Simplicité et rapidité de développement** : Syntaxe claire et concise qui accélère le développement, idéal pour le MVP.
- **Support asynchrone** : Gestion native de l'asynchrone pour gérer efficacement les appels API externes à Jina AI.
- **Migration facilitée vers microservices** : La structure modulaire du backend permet une extraction progressive vers des microservices si nécessaire.

### Inconvénients et Compromis (Conséquences Négatives) :
- **Maturité de l'écosystème** : Bien que grandissant, FastAPI est moins mature que Django ou Flask en termes de communauté et de bibliothèques tierces.
- **Gestion de la concurrence** : Python souffre du Global Interpreter Lock (GIL), ce qui peut limiter la concurrence dans certains scénarios.
- **Consommation mémoire** : Python peut consommer plus de mémoire que des langages compilés comme Go ou Rust.
- **Apprentissage pour les développeurs non-Python** : Les équipes sans expérience Python devront investir du temps dans l'apprentissage du langage et de l'écosystème.