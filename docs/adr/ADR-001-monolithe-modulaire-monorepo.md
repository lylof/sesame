# ADR-001: Architecture Monolithe Modulaire dans un Monorepo

- **Statut :** Accepté
- **Date :** 2025-09-02

## Contexte
Nous devons choisir une structure de projet qui soit rapide à développer pour le MVP tout en permettant une croissance future vers une suite d'applications intégrées. Notre objectif à long terme est de construire un "ERP de Carrière" modulaire qui puisse évoluer avec les besoins de nos utilisateurs.

## Décision
Nous adoptons une architecture de type Monolithe Modulaire, hébergée dans un monorepo unique avec une séparation claire entre les applications frontend et backend.

## Conséquences

### Avantages (Conséquences Positives) :
- **Simplicité de développement pour le MVP** : Une seule base de code facilite la coordination entre les équipes frontend et backend.
- **Partage facilité de types et d'interfaces** : Le monorepo permet un partage natif des définitions de types entre frontend et backend.
- **Déploiement simplifié** : Un seul dépôt à gérer, une seule pipeline CI/CD à configurer.
- **Structure modulaire préparant l'avenir** : L'organisation en modules métier autonomes prépare le terrain pour une future extraction en microservices sans refonte majeure.
- **Réduction de la complexité opérationnelle** : Moins de services à surveiller et maintenir pendant la phase initiale.

### Inconvénients et Compromis (Conséquences Négatives) :
- **Couplage initial plus fort** : Contrairement à une architecture microservices pure, le couplage est plus important au début.
- **Taille du build potentiellement plus grande** : Le monorepo peut grossir avec le temps si la discipline de modularité n'est pas maintenue.
- **Dépendances partagées** : Les dépendances sont communes à l'ensemble du projet, ce qui peut créer des conflits de versions.
- **Courbe d'apprentissage initiale** : Les nouveaux développeurs doivent comprendre la structure modulaire du monolithe.