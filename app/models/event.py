"""
Modèle Événement (table 'events').
Contient aussi des propriétés calculées (places restantes, complet ou non)
qui évitent de dupliquer cette logique dans les routes.
"""
from datetime import datetime

from app.extensions import db


class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False, default="")
    date_evenement = db.Column(db.DateTime, nullable=False)
    lieu = db.Column(db.String(150), nullable=False, default="")
    categorie = db.Column(db.String(60), nullable=False, default="Général")
    capacite = db.Column(db.Integer, nullable=False, default=0)
    prix = db.Column(db.Float, nullable=False, default=0.0)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    reservations = db.relationship(
        "Booking", backref="event", lazy=True, cascade="all, delete-orphan"
    )

    @property
    def places_reservees(self):
        """Total des billets réservés (on ignore les réservations annulées)."""
        return sum(b.quantite for b in self.reservations if b.statut != "annulé")

    @property
    def places_restantes(self):
        return max(self.capacite - self.places_reservees, 0)

    @property
    def est_complet(self):
        return self.places_restantes <= 0

    @property
    def est_passe(self):
        return self.date_evenement < datetime.utcnow()

    def __repr__(self):
        return f"<Event {self.titre}>"
