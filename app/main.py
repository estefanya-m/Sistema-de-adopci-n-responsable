from flask import Blueprint, render_template
from flask_login import login_required
from .models import Mascota

bp = Blueprint("main", __name__)


@bp.route("/")
@login_required
def inicio():
    destacadas = Mascota.query.filter_by(estado="Disponible").order_by(Mascota.id.desc()).limit(4).all()
    return render_template("main/inicio.html", destacadas=destacadas)
