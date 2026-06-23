Note de transparence à l'intention du professeur

Dans un souci d'honnêteté académique, nous tenons à préciser la répartition du travail.
Environ 65 % du projet a été réalisé avec l'aide d'une intelligence artificielle
(génération de code, structure, documentation), et le reste a été produit par la
collaboration des étudiants : compréhension du code, intégration, tests, corrections
et choix de conception. Notre objectif était de livrer un projet fonctionnel et cohérent,
tout en assumant et en comprenant chaque partie du code remis.

# Billetterie Système de réservation de billets

Application web (Flask) permettant à des usagers de **créer un compte**, de **parcourir des événements** et de **réserver des billets**, avec une **interface d'administration** pour gérer les événements. Projet de session — développement web + gestion de projet agile.

## Démarrage rapide

bash
# 1) Cloner / ouvrir le dossier, puis créer un environnement virtuel
python -m venv .venv
venv\Scripts\activate     # Windows
#venv/bin/activate        # linux 

# 2) Installer les dépendances
pip install -r requirements.txt

# 3) Configurer les variables d'environnement
cp .env.example .env             # Windows : copy .env.example .env
#   puis générer une clé secrète :
python -c "import secrets; print(secrets.token_hex(32))"
#   et coller le résultat dans SECRET_KEY=... du fichier .env

# 4) Créer des données d'exemple (compte admin + événements)
python seed.py

# 5) Lancer l'application
python run.py

Ouvre ensuite **http://127.0.0.1:5000**

**Compte administrateur de test** (créé par `seed.py`) :
`admin@billetterie.com` / `Admin1234`

## Architecture du projet

ticket_booking/
├── app/
│   ├── __init__.py        # Factory create_app() : assemble l'application
│   ├── config.py          # Configuration (clé secrète, base de données)
│   ├── extensions.py      # Instances db, bcrypt, login_manager, csrf
│   ├── models/            # Couche données (SQLAlchemy)
│   │   ├── user.py        #  - table users
│   │   ├── event.py       #  - table events
│   │   └── booking.py     #  - table bookings
│   ├── routes/            # Couche contrôleur (blueprints)
│   │   ├── main_routes.py #  - accueil, liste, détail
│   │   └── auth_routes.py #  - inscription, connexion, profil
│   ├── forms/             # Formulaires WTForms (validation + CSRF)
│   ├── utils/             # user_loader, décorateur admin, sécurité
│   ├── templates/         # Vues HTML (Jinja2)
│   └── static/css/        # Feuille de style
├── instance/              # Base SQLite (ignorée par Git)
├── .env / .env.example    # Variables d'environnement
├── requirements.txt       # Dépendances
├── run.py                 # Point d'entrée (dev)
├── seed.py                # Données d'exemple
└── README.md

**Modèle de données** (relations) :
- un `User` possède plusieurs `Booking` ;
- un `Event` possède plusieurs `Booking` ;
- chaque `Booking` relie un utilisateur à un événement (quantité + statut).

## Fonctionnalités par sprint

| Sprint | Fonctionnalité | État |
|--------|----------------|------|
| 1 | Authentification (inscription, connexion, déconnexion, profil) 
| 2 | Affichage des événements : liste, recherche, filtre, détail 
| 3 | Réservation d'un billet + statuts (en attente / confirmé / annulé) 
| 5 | Annulation d'une réservation par l'utilisateur 
| 4 | Tableau de bord administrateur (CRUD événements + vue réservations) 
| 6 | Simulation de paiement (carte → confirmation) 
| 7 | Durcissement sécurité (en-têtes Talisman) + préparation déploiement 

## Sécurité (déjà en place)

- **Mots de passe** : hachés avec **bcrypt** (jamais stockés en clair).
- **Sessions** : gérées par Flask-Login ; les pages privées exigent une connexion.
- **CSRF** : protection globale **Flask-WTF / CSRFProtect** (tout POST sans jeton valide → erreur 400).
- **XSS** : échappement automatique des variables par **Jinja2**.
- **Validation** : tous les formulaires sont validés côté serveur (WTForms).
- **Contrôle d'accès** : un utilisateur ne peut annuler **que ses propres** réservations (sinon erreur 403) ; les routes sensibles exigent une connexion (`@login_required`).
- **Secrets** : la clé secrète et l'URL de base de données viennent du fichier `.env` (jamais versionné).

## Technologies

Python · Flask · Flask-SQLAlchemy · Flask-Login · Flask-Bcrypt · Flask-WTF · SQLite · HTML/CSS (Jinja2) · Git
> **Note SQL** : SQLAlchemy (ORM) génère les requêtes SQL (SELECT/INSERT/UPDATE/DELETE).
> Pour la présentation, on peut activer l'écho SQL avec `SQLALCHEMY_ECHO = True` afin de
> montrer les requêtes réellement exécutées.

> **Dates en français** : l'affichage des jours/mois suit la *locale* du système. Pour un
> rendu francophone, définir la locale (`fr_CA.UTF-8`) ou formater les dates manuellement.

## Déploiement

Le projet est prêt pour un hébergeur cloud (Render, Railway, Heroku…) :
- `Procfile` → `web: gunicorn run:app`
- `gunicorn` est dans `requirements.txt`
- `config.py` accepte une base PostgreSQL via la variable `DATABASE_URL`
- en production, définir `FORCE_HTTPS=True` (dans la config) pour activer la
  redirection HTTPS et le cookie de session sécurisé (Talisman)

**Étapes types (Render, gratuit) :**
1. Pousser le dépôt sur GitHub.
2. Créer un *Web Service* relié au dépôt.
3. Build command : `pip install -r requirements.txt` · Start command : `gunicorn run:app`
4. Ajouter les variables d'environnement `SECRET_KEY` et `DATABASE_URL`.
5. (Optionnel) lancer `python seed.py` une fois pour des données d'exemple.

## Méthode agile

Le développement est découpé en **sprints** (voir tableau ci-dessus). Chaque sprint suit :
**planification → développement & tests → revue → rétrospective**. Le suivi des tâches se fait
sur un tableau collaboratif (Trello / Jira / Notion) et chaque sprint correspond à un ou
plusieurs *commits* Git, ce qui rend l'historique du projet lisible pour l'évaluation.
