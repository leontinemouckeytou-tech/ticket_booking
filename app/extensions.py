"""
Instances des extensions Flask, créées ici SANS application.
On les relie ensuite à l'app dans la factory (create_app) avec .init_app().
Ce découpage évite les imports circulaires et facilite les tests.
"""
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_wtf import CSRFProtect

# ORM : permet de manipuler la base de données en objets Python
db = SQLAlchemy()

# Hachage sécurisé des mots de passe (bcrypt)
bcrypt = Bcrypt()

# Protection CSRF globale : tout POST sans jeton valide est rejeté (erreur 400)
csrf = CSRFProtect()

# Gestion des sessions utilisateur (connexion/déconnexion)
login_manager = LoginManager()
login_manager.login_view = "auth.login"  # page de redirection si non connecté
login_manager.login_message = "Connecte-toi pour accéder à cette page."
login_manager.login_message_category = "warning"
