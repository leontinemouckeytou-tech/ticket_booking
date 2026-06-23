"""Formulaire de réservation d'un billet (quantité)."""
from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange


class BookingForm(FlaskForm):
    quantite = IntegerField(
        "Nombre de billets",
        default=1,
        validators=[DataRequired(), NumberRange(min=1, max=10,
                    message="Choisis entre 1 et 10 billets.")],
    )
    submit = SubmitField("Réserver")
