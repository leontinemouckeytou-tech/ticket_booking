"""
Routes d'administration (Sprint 4) — toutes protégées par @admin_required.
- dashboard    : statistiques + liste des événements (avec actions).
- event_new    : créer un événement.
- event_edit   : modifier un événement.
- event_delete : supprimer un événement (et ses réservations, via la cascade).
- bookings     : visualiser toutes les réservations.
"""
from flask import Blueprint, render_template, redirect, url_for, flash, abort

from app.extensions import db
from app.models.event import Event
from app.models.booking import Booking, STATUT_ANNULE
from app.models.user import User
from app.forms.event_forms import EventForm
from app.utils.auth import admin_required

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def _appliquer_formulaire(evenement, form):
    """Copie les valeurs du formulaire dans l'objet Event (création ou édition)."""
    evenement.titre = form.titre.data.strip()
    evenement.categorie = form.categorie.data.strip()
    evenement.description = (form.description.data or "").strip()
    evenement.date_evenement = form.date_evenement.data
    evenement.lieu = form.lieu.data.strip()
    evenement.capacite = form.capacite.data
    evenement.prix = form.prix.data or 0.0  # champ vide => gratuit


@admin_bp.route("/")
@admin_required
def dashboard():
    evenements = Event.query.order_by(Event.date_evenement.asc()).all()
    stats = {
        "evenements": Event.query.count(),
        "reservations": Booking.query.filter(Booking.statut != STATUT_ANNULE).count(),
        "utilisateurs": User.query.count(),
    }
    return render_template("admin/dashboard.html", evenements=evenements, stats=stats)


@admin_bp.route("/events/new", methods=["GET", "POST"])
@admin_required
def event_new():
    form = EventForm()
    if form.validate_on_submit():
        evenement = Event()
        _appliquer_formulaire(evenement, form)
        db.session.add(evenement)
        db.session.commit()
        flash(f"Événement « {evenement.titre} » créé.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/event_form.html", form=form,
                           titre_page="Nouvel événement")


@admin_bp.route("/events/<int:event_id>/edit", methods=["GET", "POST"])
@admin_required
def event_edit(event_id):
    evenement = db.session.get(Event, event_id)
    if evenement is None:
        abort(404)
    # obj=evenement pré-remplit le formulaire avec les valeurs actuelles (GET)
    form = EventForm(obj=evenement)
    if form.validate_on_submit():
        _appliquer_formulaire(evenement, form)
        db.session.commit()
        flash(f"Événement « {evenement.titre} » mis à jour.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/event_form.html", form=form,
                           titre_page="Modifier l'événement", evenement=evenement)


@admin_bp.route("/events/<int:event_id>/delete", methods=["POST"])
@admin_required
def event_delete(event_id):
    evenement = db.session.get(Event, event_id)
    if evenement is None:
        abort(404)
    titre = evenement.titre
    db.session.delete(evenement)  # supprime aussi ses réservations (cascade)
    db.session.commit()
    flash(f"Événement « {titre} » supprimé.", "info")
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/bookings")
@admin_required
def bookings():
    reservations = Booking.query.order_by(Booking.date_reservation.desc()).all()
    return render_template("admin/bookings.html", reservations=reservations)
