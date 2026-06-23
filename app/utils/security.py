"""
Utilitaires de sécurité (Sprint 7).
Flask-Talisman ajoute des en-têtes HTTP de protection :
- Content-Security-Policy (CSP) : limite les sources autorisées (anti-XSS) ;
- X-Frame-Options : empêche l'inclusion du site dans une iframe (anti-clickjacking) ;
- X-Content-Type-Options : nosniff.

Rappels (déjà en place ailleurs) :
- CSRF : Flask-WTF / CSRFProtect (jeton sur chaque formulaire).
- XSS  : Jinja2 échappe le HTML par défaut.
- Mots de passe : hachés avec bcrypt.
"""
from flask_talisman import Talisman


def init_security(app):
    # On autorise nos ressources + les polices Google utilisées dans les templates.
    csp = {
        "default-src": "'self'",
        "style-src": ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
        "font-src": ["'self'", "https://fonts.gstatic.com"],
        "img-src": ["'self'", "data:"],
    }
    # En LOCAL (HTTP), on laisse force_https et le cookie sécurisé à False, sinon
    # le navigateur n'enverrait pas le cookie de session. En PRODUCTION (HTTPS),
    # mettre app.config["FORCE_HTTPS"] = True pour activer ces protections.
    en_https = app.config.get("FORCE_HTTPS", False)
    Talisman(
        app,
        content_security_policy=csp,
        force_https=en_https,
        session_cookie_secure=en_https,
    )
