"""Interface web : pages HTML (templates/)."""
from flask import Blueprint, render_template

web = Blueprint("web", __name__)


@web.get("/")
def index():
    """Page d'accueil : analyse de code, upload, dépôt Git."""
    return render_template("index.html")

