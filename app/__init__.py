"""
Factory de l'application (patron "application factory" recommandé par Flask).
create_app() assemble l'app : configuration, extensions, modèles, routes.
"""
import os
from flask import Flask, render_template

from app.config import Config
from app.extensions import db, bcrypt, login_manager, csrf


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # S'assure que le dossier "instance/" existe (pour le fichier SQLite)
    os.makedirs(os.path.join(app.root_path, "..", "instance"), exist_ok=True)

    # --- Branchement des extensions sur l'application ---
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # En-têtes de sécurité HTTP (CSP, anti-clickjacking…) — Sprint 7
    from app.utils.security import init_security
    init_security(app)

    with app.app_context():
        # On importe les modèles pour qu'ils soient connus de SQLAlchemy,
        # et les utilitaires d'auth (user_loader) pour Flask-Login.
        from app import models          # noqa: F401  (enregistre les tables)
        from app.utils import auth      # noqa: F401  (enregistre le user_loader)

        # Crée les tables si elles n'existent pas encore
        db.create_all()

    # --- Enregistrement des "blueprints" (groupes de routes) ---
    from app.routes.main_routes import main_bp
    from app.routes.auth_routes import auth_bp
    from app.routes.booking_routes import booking_bp
    from app.routes.admin_routes import admin_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(admin_bp)

    # Rend l'année courante disponible dans tous les templates (pied de page)
    from datetime import datetime

    @app.context_processor
    def injecter_variables():
        return {"now_year": datetime.utcnow().year}

    # --- Pages d'erreur personnalisées ---
    @app.errorhandler(403)
    def acces_interdit(_):
        return render_template("errors.html", code=403,
                               message="Accès interdit."), 403

    @app.errorhandler(404)
    def page_introuvable(_):
        return render_template("errors.html", code=404,
                               message="Page introuvable."), 404

    return app
