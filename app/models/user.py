"""
Modèle Utilisateur (table 'users').
Hérite de UserMixin pour fournir à Flask-Login les méthodes attendues
(is_authenticated, get_id, etc.).
"""
from datetime import datetime
from flask_login import UserMixin

from app.extensions import db, bcrypt


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    # On stocke UNIQUEMENT le hachage du mot de passe, jamais le mot de passe en clair
    mot_de_passe = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")  # "user" ou "admin"
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    # Un utilisateur possède plusieurs réservations.
    # cascade : si on supprime l'utilisateur, ses réservations sont supprimées aussi.
    reservations = db.relationship(
        "Booking", backref="user", lazy=True, cascade="all, delete-orphan"
    )

    def set_password(self, mot_de_passe_clair):
        """Hache le mot de passe avec bcrypt avant de le stocker."""
        self.mot_de_passe = bcrypt.generate_password_hash(mot_de_passe_clair).decode("utf-8")

    def check_password(self, mot_de_passe_clair):
        """Vérifie qu'un mot de passe correspond au hachage stocké."""
        return bcrypt.check_password_hash(self.mot_de_passe, mot_de_passe_clair)

    @property
    def is_admin(self):
        return self.role == "admin"

    def __repr__(self):
        return f"<User {self.email}>"
