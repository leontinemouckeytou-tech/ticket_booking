"""
Script de données d'exemple.
Crée un compte administrateur et quelques événements pour tester l'application.

Utilisation :
    python seed.py

Compte admin créé : admin@billetterie.com / Admin1234
"""
from datetime import datetime, timedelta

from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.event import Event

app = create_app()

EVENEMENTS = [
    ("Soirée Jazz au Belvédère", "Concerts", "Quintette de jazz dans une salle intimiste, set acoustique.", 6, 80, 35.0),
    ("Conférence Cybersécurité 2026", "Conférences", "Tendances, démonstrations et table ronde avec des experts du domaine.", 20, 200, 0.0),
    ("Match d'impro de la Ligue", "Spectacles", "Deux équipes, un arbitre, zéro filet. Rires garantis.", 10, 120, 18.0),
    ("Atelier Pâtisserie française", "Ateliers", "Apprends à monter une tarte au citron meringuée comme un pro.", 4, 16, 60.0),
    ("Festival Électro Nuit Blanche", "Concerts", "Line-up DJ jusqu'au petit matin sur deux scènes.", 30, 500, 45.0),
]


def lancer_seed():
    with app.app_context():
        db.create_all()

        # Compte administrateur (si absent)
        if not User.query.filter_by(email="admin@billetterie.com").first():
            admin = User(nom="Admin", email="admin@billetterie.com", role="admin")
            admin.set_password("Admin1234")
            db.session.add(admin)
            print("→ Compte admin créé : admin@billetterie.com / Admin1234")

        # Événements (seulement si la table est vide, pour éviter les doublons)
        if Event.query.count() == 0:
            for i, (titre, cat, desc, jours, cap, prix) in enumerate(EVENEMENTS):
                db.session.add(Event(
                    titre=titre, categorie=cat, description=desc, lieu="Montréal, QC",
                    date_evenement=datetime.utcnow() + timedelta(days=jours),
                    capacite=cap, prix=prix,
                ))
            print(f"→ {len(EVENEMENTS)} événements ajoutés.")

        db.session.commit()
        print("Données d'exemple prêtes.")


if __name__ == "__main__":
    lancer_seed()
