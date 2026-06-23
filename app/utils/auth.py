"""
Utilitaires d'authentification.
- user_loader : indique à Flask-Login comment retrouver un utilisateur depuis son id.
- admin_required : décorateur pour réserver certaines routes aux administrateurs.
"""
from functools import wraps

from flask import abort
from flask_login import current_user

from app.extensions import login_manager
from app.models.user import User


@login_manager.user_loader
def load_user(user_id):
    # Flask-Login stocke l'id en session ; on recharge l'objet User à chaque requête.
    return User.query.get(int(user_id))


def admin_required(view):
    """Bloque l'accès (erreur 403) si l'utilisateur n'est pas administrateur."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return view(*args, **kwargs)
    return wrapper
