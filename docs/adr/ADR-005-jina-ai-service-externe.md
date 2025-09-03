# ADR-005: Choix de Jina AI comme Service Externe Principal pour l'Intelligence Web

- **Statut :** Accepté
- **Date :** 2025-09-02

## Contexte
Nous devons choisir un service externe pour gérer l'intelligence web nécessaire à notre plateforme de veille d'emploi, incluant le scraping, l'extraction de contenu, le traitement sémantique et le filtrage des offres d'emploi pertinentes.

## Décision
Nous adoptons Jina AI comme service externe principal pour l'intelligence web, en utilisant ses API Reader, Search, Embeddings, Reranker et Classifier pour nos fonctionnalités de veille d'emploi.

## Conséquences

### Avantages (Conséquences Positives) :
- **Intelligence sémantique intégrée** : Jina AI fournit des capacités avancées de traitement sémantique sans avoir besoin d'intégrer des LLM coûteux ou complexes.
- **Évitation des problèmes de scraping** : Jina AI gère nativement les problématiques d'anti-scraping, de rotation d'IP et de parsing de contenu JavaScript.
- **Quota gratuit généreux** : 10 millions de crédits gratuits permettent de couvrir largement les besoins du MVP et une phase initiale de croissance.
- **API bien documentées** : Interfaces claires et documentées qui facilitent l'intégration et la maintenance.
- **Évolutivité** : Capacité à monter en charge sans avoir à gérer notre propre infrastructure de scraping et de traitement sémantique.
- **Focus sur la valeur métier** : Permet à notre équipe de se concentrer sur la logique métier plutôt que sur l'infrastructure technique de scraping.
- **Compatibilité avec notre stack** : Bien intégré avec Python et facile à utiliser dans notre backend FastAPI.

### Inconvénients et Compromis (Conséquences Négatives) :
- **Dépendance à un service tiers** : Création d'un point de défaillance externe qui peut affecter notre service si Jina AI rencontre des problèmes.
- **Coûts potentiels à long terme** : Au-delà du quota gratuit, les coûts peuvent augmenter rapidement avec la croissance du nombre d'utilisateurs.
- **Limitations des API** : Contrairement à une solution personnalisée, nous sommes limités par les fonctionnalités exposées par Jina AI.
- **Latence potentielle** : Les appels réseau externes peuvent introduire de la latence dans nos opérations de veille.
- **Verrouillage fournisseur** : Une forte dépendance à Jina AI peut rendre difficile le changement de fournisseur dans le futur.