"""
Routes d'authentification : inscription, connexion, déconnexion, profil.
Regroupées dans un "blueprint" nommé 'auth' (préfixe d'URL : /auth).
"""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user

from app.extensions import db
from app.models.user import User
from app.forms.auth_forms import RegisterForm, LoginForm

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    # Un utilisateur déjà connecté n'a pas besoin de s'inscrire
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = RegisterForm()
    if form.validate_on_submit():  # True seulement si POST + validations OK
        utilisateur = User(nom=form.nom.data.strip(),
                           email=form.email.data.lower().strip())
        utilisateur.set_password(form.password.data)  # hachage bcrypt
        db.session.add(utilisateur)
        db.session.commit()
        flash("Compte créé. Tu peux maintenant te connecter.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if form.validate_on_submit():
        utilisateur = User.query.filter_by(email=form.email.data.lower().strip()).first()
        # Vérifie l'existence ET le mot de passe (message volontairement générique)
        if utilisateur and utilisateur.check_password(form.password.data):
            login_user(utilisateur, remember=form.remember.data)
            flash(f"Bienvenue, {utilisateur.nom} !", "success")
            # Redirige vers la page demandée avant la connexion, si présente
            page_suivante = request.args.get("next")
            return redirect(page_suivante or url_for("main.index"))
        flash("Courriel ou mot de passe invalide.", "danger")

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Tu es déconnecté.", "info")
    return redirect(url_for("main.index"))


@auth_bp.route("/profile")
@login_required
def profile():
    # Réservations de l'utilisateur, des plus récentes aux plus anciennes
    reservations = sorted(current_user.reservations,
                          key=lambda b: b.date_reservation, reverse=True)
    return render_template("auth/profile.html", reservations=reservations)
