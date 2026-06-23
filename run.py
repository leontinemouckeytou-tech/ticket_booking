"""
Point d'entrée de l'application.
Lance le serveur de développement Flask avec : python run.py
En production (Heroku/AWS), on utilise plutôt gunicorn : gunicorn run:app
"""
from app import create_app

# create_app() est la "factory" qui assemble l'application (voir app/__init__.py)
app = create_app()

if __name__ == "__main__":
    # debug=True : rechargement auto + messages d'erreur détaillés (DÉV uniquement)
    app.run(debug=True)
