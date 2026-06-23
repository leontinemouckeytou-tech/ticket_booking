"""
Modèle Réservation (table 'bookings').
Relie un utilisateur à un événement, avec une quantité et un statut.
"""
from datetime import datetime

from app.extensions import db

# Statuts possibles d'une réservation (demandé dans les consignes)
STATUT_EN_ATTENTE = "en attente"
STATUT_CONFIRME = "confirmé"
STATUT_ANNULE = "annulé"
STATUTS = (STATUT_EN_ATTENTE, STATUT_CONFIRME, STATUT_ANNULE)


class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey("events.id"), nullable=False)
    quantite = db.Column(db.Integer, nullable=False, default=1)
    statut = db.Column(db.String(20), nullable=False, default=STATUT_EN_ATTENTE)
    date_reservation = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Booking user={self.user_id} event={self.event_id} statut={self.statut}>"
