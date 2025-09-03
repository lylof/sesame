# ADR-002: Choix de Next.js (App Router) pour le Frontend

- **Statut :** Accepté
- **Date :** 2025-09-02

## Contexte
Nous devons sélectionner un framework frontend qui permette de construire rapidement une application web performante et moderne, tout en assurant une bonne expérience développeur et une évolutivité vers nos objectifs futurs d'"ERP de Carrière".

## Décision
Nous choisissons Next.js avec l'App Router comme framework principal pour notre frontend, en combinaison avec TypeScript et Tailwind CSS.

## Conséquences

### Avantages (Conséquences Positives) :
- **Rendu hybride (SSR/SSG/CSR)** : Next.js offre des options de rendu optimales pour différents types de pages, améliorant le SEO et la performance.
- **Expérience développeur excellente** : Hot reloading, routage basé sur le système de fichiers, et conventions claires accélèrent le développement.
- **Intégration native de TypeScript** : Support de bout en bout du typage statique, réduisant les erreurs et améliorant la maintenabilité.
- **Écosystème riche** : Accès à une vaste communauté et à de nombreuses bibliothèques compatibles.
- **Préparation pour le futur** : L'App Router représente l'avenir de Next.js, avec une meilleure gestion de l'état et des données.
- **Optimisations intégrées** : Next.js inclut nativement des optimisations de performance (image, police, script).
- **Déploiement simplifié** : Intégration native avec Vercel et support Docker facilitent le déploiement.

### Inconvénients et Compromis (Conséquences Négatives) :
- **Courbe d'apprentissage** : L'App Router introduit de nouveaux concepts qui nécessitent un temps d'adaptation.
- **Taille du bundle** : Next.js peut ajouter du poids à l'application par rapport à une solution plus légère.
- **Opinionné** : Le framework impose certaines conventions qui peuvent limiter la flexibilité dans des cas spécifiques.
- **Dépendance à l'écosystème Vercel** : Bien que déployable ailleurs, certaines fonctionnalités sont optimisées pour Vercel.