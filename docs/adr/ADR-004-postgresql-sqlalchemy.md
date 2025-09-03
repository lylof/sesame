# ADR-004: Choix de PostgreSQL avec SQLAlchemy pour la Base de Données

- **Statut :** Accepté
- **Date :** 2025-09-02

## Contexte
Nous devons sélectionner une solution de persistance des données qui soit fiable, évolutive et adaptée aux besoins actuels et futurs de notre plateforme de veille d'emploi, tout en assurant une bonne intégration avec notre backend Python.

## Décision
Nous choisissons PostgreSQL comme système de gestion de base de données relationnelle, en conjonction avec SQLAlchemy comme ORM (Object-Relational Mapping) dans notre backend Python.

## Conséquences

### Avantages (Conséquences Positives) :
- **Robustesse et fiabilité** : PostgreSQL est un SGBD relationnel mature, fiable et éprouvé dans les environnements de production.
- **Évolutivité** : Supporte bien la montée en charge verticale et horizontale, adapté à notre vision d'un "ERP de Carrière".
- **Fonctionnalités avancées** : Indexation sophistiquée, types de données complexes, support JSON natif, transactions ACID complètes.
- **Intégration native avec Python** : SQLAlchemy offre une abstraction puissante et intuitive pour interagir avec PostgreSQL depuis Python.
- **Migration facilitée** : L'ORM permet de changer de SGBD avec un effort minimal si nécessaire dans le futur.
- **Support des contraintes d'intégrité** : Gestion native des clés étrangères, des contraintes de validation et des déclencheurs.
- **Open source** : Pas de coûts de licence, avec une communauté active et un support commercial disponible.

### Inconvénients et Compromis (Conséquences Négatives) :
- **Complexité de gestion** : PostgreSQL peut être plus complexe à administrer et optimiser que des solutions plus simples comme SQLite.
- **Consommation de ressources** : Plus gourmand en ressources que des bases de données légères, surtout pour des volumes de données modestes en phase MVP.
- **Apprentissage de l'ORM** : SQLAlchemy a une courbe d'apprentissage, surtout pour les développeurs peu familiers avec les ORMs.
- **Verrouillage technologique partiel** : Bien que l'ORM facilite la migration, certains aspects spécifiques à PostgreSQL pourraient nécessiter du travail pour changer de SGBD.