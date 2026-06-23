"""
Configuration de l'application.
Les valeurs sensibles (clé secrète, URL de base de données) sont lues depuis
le fichier .env afin de ne JAMAIS les écrire en dur dans le code (bonne pratique
de sécurité : on ne pousse pas de secrets sur Git).
"""
import os
from dotenv import load_dotenv

# Racine du projet = dossier parent de /app
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Charge les variables définies dans le fichier .env (s'il existe)
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    # Clé utilisée pour signer les sessions et les jetons CSRF.
    # En production, elle DOIT venir du .env (valeur longue et aléatoire).
    SECRET_KEY = os.getenv("SECRET_KEY", "cle-de-dev-a-changer")

    # Base de données : SQLite en local. Sur un hébergeur cloud, on fournit
    # une vraie URL (ex. PostgreSQL) via la variable d'environnement DATABASE_URL.
    DATABASE_URL = os.getenv("DATABASE_URL")
    if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
        # Heroku fournit parfois "postgres://", SQLAlchemy veut "postgresql://"
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = DATABASE_URL or (
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "app.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Protection CSRF activée pour tous les formulaires (Flask-WTF)
    WTF_CSRF_ENABLED = True
