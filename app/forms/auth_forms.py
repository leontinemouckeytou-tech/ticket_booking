"""
Formulaires d'authentification (Flask-WTF + WTForms).
Avantages obtenus "gratuitement" :
- validation des champs côté serveur (longueur, format email, correspondance...),
- protection CSRF automatique (un jeton caché est ajouté à chaque formulaire).
"""
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError

from app.models.user import User


class RegisterForm(FlaskForm):
    nom = StringField("Nom complet", validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField("Courriel", validators=[DataRequired(), Email(check_deliverability=False, message="Adresse courriel invalide."), Length(max=120)])
    password = PasswordField(
        "Mot de passe",
        validators=[DataRequired(), Length(min=8, message="Au moins 8 caractères.")],
    )
    confirm = PasswordField(
        "Confirmer le mot de passe",
        validators=[DataRequired(), EqualTo("password", message="Les mots de passe diffèrent.")],
    )
    submit = SubmitField("Créer mon compte")

    def validate_email(self, champ):
        """Empêche deux comptes avec le même courriel."""
        if User.query.filter_by(email=champ.data.lower().strip()).first():
            raise ValidationError("Un compte existe déjà avec ce courriel.")


class LoginForm(FlaskForm):
    email = StringField("Courriel", validators=[DataRequired(), Email(check_deliverability=False, message="Adresse courriel invalide.")])
    password = PasswordField("Mot de passe", validators=[DataRequired()])
    remember = BooleanField("Se souvenir de moi")
    submit = SubmitField("Se connecter")
