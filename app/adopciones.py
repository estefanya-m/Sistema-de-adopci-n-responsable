from datetime import date, timedelta
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from .extensions import db
from .models import Adopcion, Mascota, Seguimiento
from .utils import admin_required

bp = Blueprint("adopciones", __name__)


# ---------- Adoptante ----------
@bp.route("/solicitar/<int:mascota_id>", methods=["GET", "POST"])
@login_required
def solicitar(mascota_id):
    mascota = db.get_or_404(Mascota, mascota_id)
    if mascota.estado != "Disponible":
        flash("Esta mascota ya no está disponible.", "warning")
        return redirect(url_for("mascotas.catalogo"))

    if request.method == "POST":
        compromiso_cuidado = "compromiso_cuidado" in request.form
        compromiso_esteril = "compromiso_esterilizacion" in request.form
        if not compromiso_cuidado:
            flash("Debes aceptar el compromiso de cuidado y de revisiones.", "danger")
        elif not mascota.esta_esterilizado and not compromiso_esteril:
            flash("Debes comprometerte a esterilizar a la mascota.", "danger")
        else:
            adopcion = Adopcion(
                usuario_id=current_user.id,
                mascota_id=mascota.id,
                motivo=request.form["motivo"].strip(),
                compromiso_cuidado=True,
                compromiso_esterilizacion=compromiso_esteril,
            )
            mascota.estado = "En espera"
            db.session.add(adopcion)
            db.session.commit()
            flash("Solicitud enviada. Imprime tu compromiso y espera la respuesta.", "success")
            return redirect(url_for("adopciones.compromiso", id=adopcion.id))
    return render_template("adopciones/formulario.html", mascota=mascota)


@bp.route("/mis-solicitudes")
@login_required
def mis_solicitudes():
    adopciones = (
        Adopcion.query.filter_by(usuario_id=current_user.id)
        .order_by(Adopcion.id.desc())
        .all()
    )
    return render_template("adopciones/mis_solicitudes.html", adopciones=adopciones)


@bp.route("/<int:id>/compromiso")
@login_required
def compromiso(id):
    """Carta de compromiso lista para imprimir (Ctrl+P o botón Imprimir)."""
    adopcion = db.get_or_404(Adopcion, id)
    if not current_user.es_admin and adopcion.usuario_id != current_user.id:
        abort(403)
    return render_template("adopciones/compromiso.html", adopcion=adopcion, hoy=date.today())


@bp.route("/<int:id>/cancelar", methods=["POST"])
@login_required
def cancelar(id):
    adopcion = db.get_or_404(Adopcion, id)
    if adopcion.usuario_id != current_user.id and not current_user.es_admin:
        abort(403)
    if adopcion.estado == "En espera":
        adopcion.estado = "Cancelada"
        adopcion.mascota.estado = "Disponible"
        db.session.commit()
        flash("Solicitud cancelada. La mascota volvió al catálogo.", "success")
    return redirect(request.referrer or url_for("adopciones.mis_solicitudes"))


# ---------- Administrador ----------
@bp.route("/")
@admin_required
def lista_admin():
    estado = request.args.get("estado", "")
    fecha = request.args.get("fecha", "")
    consulta = Adopcion.query
    if estado:
        consulta = consulta.filter_by(estado=estado)
    if fecha:
        try:
            dia = date.fromisoformat(fecha)
            consulta = consulta.filter(
                Adopcion.fecha_solicitud >= dia,
                Adopcion.fecha_solicitud < dia + timedelta(days=1),
            )
        except ValueError:
            flash("Fecha no válida.", "warning")
    return render_template(
        "adopciones/admin_lista.html",
        adopciones=consulta.order_by(Adopcion.id.desc()).all(),
        estado=estado,
        fecha=fecha,
    )


@bp.route("/<int:id>/aprobar", methods=["POST"])
@admin_required
def aprobar(id):
    adopcion = db.get_or_404(Adopcion, id)
    if adopcion.estado == "En espera":
        adopcion.estado = "Aprobada"
        adopcion.mascota.estado = "En seguimiento"
        # Se crean los 3 controles mensuales vacíos
        for mes in (1, 2, 3):
            adopcion.seguimientos.append(
                Seguimiento(mes_numero=mes, fecha_programada=date.today() + timedelta(days=30 * mes))
            )
        db.session.commit()
        flash("Adopción aprobada. Se crearon los 3 controles mensuales.", "success")
    return redirect(request.referrer or url_for("adopciones.lista_admin"))


@bp.route("/<int:id>/rechazar", methods=["POST"])
@admin_required
def rechazar(id):
    adopcion = db.get_or_404(Adopcion, id)
    if adopcion.estado == "En espera":
        adopcion.estado = "Rechazada"
        adopcion.mascota.estado = "Disponible"
        db.session.commit()
        flash("Solicitud rechazada. La mascota volvió al catálogo.", "info")
    return redirect(request.referrer or url_for("adopciones.lista_admin"))
