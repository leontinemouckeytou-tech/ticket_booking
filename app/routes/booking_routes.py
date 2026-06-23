"""
Routes de réservation (Sprint 3).
- reserver : crée une réservation pour l'utilisateur connecté, avec contrôles
  (événement passé, événement complet, places restantes suffisantes).
- annuler  : passe une réservation au statut "annulé" (seul son propriétaire le peut).
"""
from flask import Blueprint, render_template, redirect, url_for, flash, abort

from flask_login import login_required, current_user

from app.extensions import db
from app.models.event import Event
from app.models.booking import Booking, STATUT_CONFIRME, STATUT_ANNULE, STATUT_EN_ATTENTE
from app.forms.booking_forms import BookingForm
from app.forms.payment_forms import PaymentForm

booking_bp = Blueprint("booking", __name__)


@booking_bp.route("/events/<int:event_id>/reserver", methods=["POST"])
@login_required
def reserver(event_id):
    evenement = db.session.get(Event, event_id)
    if evenement is None:
        abort(404)

    form = BookingForm()
    if not form.validate_on_submit():
        flash("Quantité invalide.", "danger")
        return redirect(url_for("main.event_detail", event_id=event_id))

    # Contrôles métier
    if evenement.est_passe:
        flash("Cet événement est déjà passé.", "warning")
        return redirect(url_for("main.event_detail", event_id=event_id))

    quantite = form.quantite.data
    if quantite > evenement.places_restantes:
        flash(f"Il ne reste que {evenement.places_restantes} place(s) disponible(s).", "danger")
        return redirect(url_for("main.event_detail", event_id=event_id))

    # Événement payant : on crée la réservation "en attente" puis on redirige
    # vers la page de paiement. Événement gratuit : confirmation immédiate.
    payant = (evenement.prix or 0) > 0
    reservation = Booking(
        user_id=current_user.id,
        event_id=evenement.id,
        quantite=quantite,
        statut=STATUT_EN_ATTENTE if payant else STATUT_CONFIRME,
    )
    db.session.add(reservation)
    db.session.commit()

    if payant:
        flash("Réservation créée. Finalise le paiement pour la confirmer.", "info")
        return redirect(url_for("booking.paiement", booking_id=reservation.id))

    flash("Réservation confirmée ! Retrouve-la dans ton profil.", "success")
    return redirect(url_for("auth.profile"))


@booking_bp.route("/reservations/<int:booking_id>/paiement", methods=["GET", "POST"])
@login_required
def paiement(booking_id):
    reservation = db.session.get(Booking, booking_id)
    if reservation is None:
        abort(404)
    if reservation.user_id != current_user.id:   # on ne paie que SA réservation
        abort(403)
    if reservation.statut != STATUT_EN_ATTENTE:
        flash("Cette réservation ne nécessite pas de paiement.", "info")
        return redirect(url_for("auth.profile"))

    total = reservation.quantite * (reservation.event.prix or 0)
    form = PaymentForm()
    if form.validate_on_submit():
        # Paiement SIMULÉ : aucune transaction réelle. On confirme la réservation.
        reservation.statut = STATUT_CONFIRME
        db.session.commit()
        flash("Paiement accepté (simulation). Réservation confirmée !", "success")
        return redirect(url_for("auth.profile"))

    return render_template("paiement.html", form=form,
                           reservation=reservation, total=total)


@booking_bp.route("/reservations/<int:booking_id>/annuler", methods=["POST"])
@login_required
def annuler(booking_id):
    reservation = db.session.get(Booking, booking_id)
    if reservation is None:
        abort(404)

    # Sécurité : on ne peut annuler QUE sa propre réservation
    if reservation.user_id != current_user.id:
        abort(403)

    if reservation.statut == STATUT_ANNULE:
        flash("Cette réservation est déjà annulée.", "info")
    else:
        reservation.statut = STATUT_ANNULE
        db.session.commit()
        flash("Réservation annulée. Les places sont de nouveau disponibles.", "info")

    return redirect(url_for("auth.profile"))
