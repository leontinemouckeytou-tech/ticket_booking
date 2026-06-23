"""Formulaire de gestion d'un événement (création et modification, côté admin)."""
from flask_wtf import FlaskForm
from wtforms import (StringField, TextAreaField, IntegerField, FloatField,
                     DateTimeLocalField, SubmitField)
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class EventForm(FlaskForm):
    titre = StringField("Titre", validators=[DataRequired(), Length(max=150)])
    categorie = StringField("Catégorie", validators=[DataRequired(), Length(max=60)])
    description = TextAreaField("Description", validators=[Optional(), Length(max=2000)])
    # <input type="datetime-local"> : sélecteur de date + heure
    date_evenement = DateTimeLocalField(
        "Date et heure", format="%Y-%m-%dT%H:%M", validators=[DataRequired()]
    )
    lieu = StringField("Lieu", validators=[DataRequired(), Length(max=150)])
    capacite = IntegerField("Capacité (nombre de places)",
                            validators=[DataRequired(), NumberRange(min=1)])
    # prix optionnel : laissé vide => gratuit (0 $)
    prix = FloatField("Prix ($) — 0 pour gratuit",
                      validators=[Optional(), NumberRange(min=0)], default=0)
    submit = SubmitField("Enregistrer")
