# PRD : Sésame - Agent de Veille d'Emploi Automatisé

## 1. Nom du Produit / de la Fonctionnalité
**Sésame** - Agent de veille d'emploi automatisé

Le nom "Sésame" évoque l'idée d'ouverture de portes vers de nouvelles opportunités professionnelles, symbolisant "Sésame, ouvre-toi". Des alternatives considérées sont "Oscar" et "Veyo".

## 2. TL;DR (Résumé en une phrase)
Pour le **professionnel ambitieux en recherche active d'emploi**, construire un **agent de veille multi-source personnalisé et dédupliqué** afin qu'il puisse **gagner un avantage concurrentiel en étant parmi les premiers à postuler aux offres pertinentes sans effort**.

## 3. Utilisateurs & Valeur

### Utilisateur principal / Persona :
**"Le Professionnel Ambitieux"**
- Âge : 25-40 ans
- Niveau d'étude : BAC+3 à BAC+5 et plus
- Expérience professionnelle : 2 à 15 ans
- Secteurs : Tech (Développement, Data, Product Management, Design), Digital (Marketing, Communication), Conseil
- Situations : Recherche active et veille passive d'un emploi salarié (MVP ciblé)

### Jobs-To-Be-Done (JTBD):
1. Quand **je réalise que ma recherche d'emploi manuelle est inefficace et chronophage**, je veux **gagner un avantage concurrentiel** afin de **gagner du temps précieux et réduire la charge mentale**.
2. Quand **je crains de manquer l'opportunité parfaite**, je veux **une veille automatisée fiable** afin de **ne plus rater les meilleures offres**.

### Points de Douleur à Résoudre (max 3):
1. **Processus manuel et répétitif** : Devoir consulter 5 à 10 sites d'emploi chaque jour.
2. **Peur de manquer l'opportunité parfaite (FOMO)** : Les meilleures offres ne restent pas en ligne longtemps.
3. **Surcharge d'informations** : Les alertes e-mail existantes sont souvent "bruyantes" et envoient des offres non pertinentes ou déjà vues.

## 4. Métriques de Succès

### Objectif Principal :
Transformer la recherche d'emploi d'une corvée réactive en une veille d'opportunités proactive et sans effort pour les professionnels ambitieux.

### Critères de Succès :
- **Taux de conversion (essai vers payant)** : 8% après 3 premiers mois
- **Taux de pertinence des offres** : > 80% (mesuré par le feedback utilisateur)
- **Satisfaction Utilisateur (NPS)** : > 50
- **Utilisateurs Actifs Quotidiens (DAU)** : 500 dans les 6 mois suivant le lancement
- **Gain de temps** : Validation que le produit économise au moins 5 heures de recherche active par semaine

## 5. Périmètre (Scope)

### Must-Have (MVP):
1. **Création/Gestion de Veilles** : Interface simple pour ajouter, modifier ou supprimer une veille (Site + Mots-clés + Lieu)
2. **Tableau de Bord Centralisé** : Écran unique montrant les nouvelles offres trouvées pour chaque veille
3. **Notification par Email** : Envoi quotidien d'un email récapitulatif si de nouvelles offres sont trouvées
4. **Authentification Utilisateur** : Système simple de création de compte et de connexion (email/mot de passe)
5. **EF-06 : Feedback Utilisateur sur les Offres** : Chaque offre affichée comporte un mécanisme simple (ex: boutons 👍/👎) permettant à l'utilisateur d'indiquer si l'offre est pertinente ou non.

### Nice-to-Have (À considérer plus tard):
1. **Suivi de Candidature Simple** : Marquer une offre comme "Intéressé" ou "Candidaté"
2. **Veilles Multi-Sites** : Agréger les résultats de plusieurs sites au sein d'une seule veille
3. **Application Web Progressive (PWA)** : Expérience mobile optimale

### Explicitement Exclu (Pour l'instant):
1. **Fonctionnalités de génération de contenu par IA** : Pas d'analyse de CV, de génération de lettres de motivation
2. **Fonctionnalités pour les entreprises ou freelances** : Focus 100% sur le chercheur d'emploi individuel
3. **Application Mobile Native** : PWA privilégiée

## 6. Pile Technologique (Tech Stack)

### Frontend:
- **Framework** : React avec Next.js
- **Cible** : Application web responsive ("mobile-first")
- **UX** : Design minimaliste avec Tailwind CSS, accessibilité WCAG AA

### Backend:
- **Approche** : Backend monolithique modulaire
- **Langage/Framework** : Python avec FastAPI
- **Hébergement** : AWS, Google Cloud, ou Vercel/Heroku

### Base de données:
- **Type** : SQL (relationnelle)
- **Solution** : PostgreSQL hébergé (AWS RDS ou Supabase)
- **Développement local** : SQLite

## 7. Dépendances & Risques

### Dépendances externes:
- **Jina AI API** : Critique pour la recherche et l'extraction
- **Service d'emails transactionnels** : SendGrid, Mailgun ou Resend

### Risques potentiels:
- **Techniques** : 
  - Contre-mesures anti-scraping (mitigé par Jina AI)
  - Coût des APIs - **Mitigation : Mettre en place une limite de 5 veilles actives par utilisateur dans le MVP.**
- **Marché** : Concurrence des géants (Indeed, LinkedIn)
- **Réglementaires** : RGPD - nécessité de consulter un expert juridique
- **Qualité des Données** : Les résultats de l'API Search peuvent être de qualité variable selon les sites. **Mitigation : Le système de feedback utilisateur (EF-06) nous permettra de surveiller et d'améliorer la pertinence des sources.**