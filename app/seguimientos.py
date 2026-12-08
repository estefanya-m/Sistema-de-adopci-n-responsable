from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from .extensions import db
from .models import Adopcion, Seguimiento, Usuario, Mascota
from .utils import admin_required

bp = Blueprint("seguimientos", __name__)


@bp.route("/")
@admin_required
def lista():
    adopciones = (
        Adopcion.query.filter(Adopcion.estado.in_(["Aprobada", "Completada"]))
        .order_by(Adopcion.id.desc())
        .all()
    )
    return render_template("seguimientos/lista.html", adopciones=adopciones)


@bp.route("/<int:adopcion_id>")
@admin_required
def ficha(adopcion_id):
    adopcion = db.get_or_404(Adopcion, adopcion_id)
    return render_template("seguimientos/ficha.html", adopcion=adopcion)


@bp.route("/<int:id>/guardar", methods=["POST"])
@admin_required
def guardar(id):
    control = db.get_or_404(Seguimiento, id)
    control.observaciones = request.form.get("observaciones", "").strip()
    control.aprobado = "aprobado" in request.form
    control.fecha_revision = date.today() if control.aprobado else None
    db.session.commit()
    flash(f"Control del mes {control.mes_numero} guardado.", "success")
    return redirect(url_for("seguimientos.ficha", adopcion_id=control.adopcion_id))


@bp.route("/<int:adopcion_id>/finalizar", methods=["POST"])
@admin_required
def finalizar(adopcion_id):
    adopcion = db.get_or_404(Adopcion, adopcion_id)
    if adopcion.controles_aprobados == 3:
        adopcion.estado = "Completada"
        adopcion.mascota.estado = "Adoptado"
        db.session.commit()
        flash("Adopción finalizada. La mascota figura como Adoptada.", "success")
    else:
        flash("Faltan controles por aprobar.", "warning")
    return redirect(url_for("seguimientos.ficha", adopcion_id=adopcion_id))


# ---------- API REST: búsqueda instantánea ----------
@bp.route("/api/buscar")
@admin_required
def api_buscar():
    texto = request.args.get("q", "").strip()
    consulta = (
        Adopcion.query.join(Usuario).join(Mascota)
        .filter(Adopcion.estado.in_(["Aprobada", "Completada"]))
    )
    if texto:
        consulta = consulta.filter(
            db.or_(Usuario.ci.ilike(f"%{texto}%"), Mascota.codigo.ilike(f"%{texto}%"))
        )
    resultado = [
        {
            "id": a.id,
            "adoptante": a.usuario.nombre_completo,
            "ci": a.usuario.ci,
            "mascota": a.mascota.nombre,
            "codigo": a.mascota.codigo,
            "estado": a.estado,
            "controles": f"{a.controles_aprobados}/3",
            "url": url_for("seguimientos.ficha", adopcion_id=a.id),
        }
        for a in consulta.all()
    ]
    return jsonify(resultado)
