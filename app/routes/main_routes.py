"""
Routes publiques : page d'accueil avec la liste des événements + page de détail.
La réservation et la gestion admin viendront dans les sprints suivants.
"""
from flask import Blueprint, render_template, request, abort

from app.extensions import db
from app.models.event import Event
from app.forms.booking_forms import BookingForm

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    # Recherche par mot-clé (titre) et filtre par catégorie — consignes "recherche"
    recherche = request.args.get("q", "").strip()
    categorie = request.args.get("categorie", "").strip()

    requete = Event.query
    if recherche:
        # ilike = recherche insensible à la casse (génère un LIKE en SQL)
        requete = requete.filter(Event.titre.ilike(f"%{recherche}%"))
    if categorie:
        requete = requete.filter(Event.categorie == categorie)

    evenements = requete.order_by(Event.date_evenement.asc()).all()

    # Liste des catégories existantes pour alimenter le filtre
    categories = sorted({e.categorie for e in Event.query.all()})

    return render_template("index.html", evenements=evenements,
                           categories=categories, recherche=recherche,
                           categorie_active=categorie)


@main_bp.route("/events/<int:event_id>")
def event_detail(event_id):
    evenement = db.session.get(Event, event_id)
    if evenement is None:
        abort(404)
    # Formulaire de réservation affiché dans la page détail (Sprint 3)
    return render_template("event_detail.html", evenement=evenement,
                           booking_form=BookingForm())
