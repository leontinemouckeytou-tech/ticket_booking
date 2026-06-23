"""
Formulaire de paiement SIMULÉ (Sprint 6).
⚠️ Aucune vraie transaction : ce formulaire ne fait que valider un format
basique et déclencher la confirmation de la réservation. Ne jamais saisir de
vraies coordonnées bancaires.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Regexp


class PaymentForm(FlaskForm):
    titulaire = StringField("Nom du titulaire", validators=[DataRequired(), Length(min=2, max=120)])
    numero = StringField(
        "Numéro de carte",
        validators=[DataRequired(),
                    Regexp(r"^\d{16}$", message="16 chiffres attendus (paiement simulé).")],
    )
    expiration = StringField(
        "Expiration (MM/AA)",
        validators=[DataRequired(),
                    Regexp(r"^(0[1-9]|1[0-2])\/\d{2}$", message="Format MM/AA.")],
    )
    cvv = StringField(
        "CVV",
        validators=[DataRequired(), Regexp(r"^\d{3}$", message="3 chiffres.")],
    )
    submit = SubmitField("Payer maintenant")
