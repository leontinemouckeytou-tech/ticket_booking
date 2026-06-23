"""Regroupe les modèles pour qu'un simple `import app.models` les enregistre tous."""
from app.models.user import User
from app.models.event import Event
from app.models.booking import Booking

__all__ = ["User", "Event", "Booking"]
